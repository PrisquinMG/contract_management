from odoo import models, fields, api
from datetime import date


class Contract(models.Model):
    _name = "contract.management"
    _description = "Contract Management"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Titre du contrat", required=True, tracking=True)
    partner_id = fields.Many2one(
        "res.partner", string="Client/Fournisseur", required=True, tracking=True
    )
    start_date = fields.Date(string="Date de début", required=True, tracking=True)
    end_date = fields.Date(string="Date de fin", required=True, tracking=True)
    service_type = fields.Selection(
        [
            ("service", "Service"),
            ("product", "Produit"),
            ("other", "Autre"),
        ],
        string="Type de prestation",
        required=True,
        tracking=True,
    )
    description = fields.Text(string="Descriptif", tracking=True)
    state = fields.Selection(
        [
            ("draft", "Brouillon"),
            ("active", "Actif"),
            ("expired", "Expiré"),
        ],
        string="Statut",
        default="draft",
        tracking=True,
    )

    alert = fields.Boolean(
        string="Proche de fin",
        compute="_compute_alert",
        store=True,
        tracking=True,
    )

    # -------------------------------------------------------------------------
    # COMPUTES & ONCHANGE
    # -------------------------------------------------------------------------

    @api.depends("end_date")
    def _compute_alert(self):
        """Détermine si le contrat est proche de sa fin (dans 7 jours)."""
        alert_days = 7
        today = date.today()
        for contract in self:
            if contract.end_date:
                delta = (contract.end_date - today).days
                contract.alert = 0 <= delta <= alert_days
            else:
                contract.alert = False

    @api.onchange("start_date", "end_date")
    def _onchange_dates(self):
        """Vérifie la cohérence des dates et met à jour le statut automatiquement."""
        today = date.today()

        for contract in self:
            if contract.start_date and contract.end_date:
                # Vérifie cohérence
                if contract.end_date < contract.start_date:
                    contract.end_date = contract.start_date
                    return {
                        "warning": {
                            "title": "Date invalide",
                            "message": (
                                "La date de fin ne peut pas être antérieure à la date de début. "
                                "Elle a été automatiquement ajustée."
                            ),
                        }
                    }

                # Met à jour le statut
                if contract.end_date < today:
                    contract.state = "expired"
                elif contract.start_date <= today <= contract.end_date:
                    contract.state = "active"
                else:
                    contract.state = "draft"

    # -------------------------------------------------------------------------
    # UTILITAIRE OPTIONNEL : méthode CRON ou check manuel
    # -------------------------------------------------------------------------

    @api.model
    def check_contracts_expiring(self):
        """Optionnel : méthode à planifier en cron pour notifier les contrats proches de la fin."""
        alert_days = 7
        today = date.today()
        soon = today.replace(day=today.day + alert_days)
        contracts = self.search([("end_date", "<=", soon), ("end_date", ">=", today)])
        for contract in contracts:
            contract.activity_schedule(
                "mail.mail_activity_data_todo",
                summary=f"Contrat '{contract.name}' proche de la fin",
                note="Ce contrat arrive à expiration sous peu.",
                user_id=contract.partner_id.user_id.id or self.env.user.id,
            )

    def action_set_active(self):
        self.write({"state": "active"})


    def action_set_expired(self):
        self.write({"state": "expired"})
