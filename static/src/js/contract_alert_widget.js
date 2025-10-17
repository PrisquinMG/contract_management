/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Field } from "@web/views/fields/field";
import { useState, onWillUpdateProps } from "@odoo/owl";

export class ContractAlertWidget extends Field {
    setup() {
        super.setup();

        // État local du widget
        this.state = useState({ days_left: null });

        // Calcul initial
        this._computeDaysLeft();

        // Recalcul automatique quand la valeur change
        onWillUpdateProps((nextProps) => {
            if (nextProps.value !== this.props.value) {
                this._computeDaysLeft(nextProps.value);
            }
        });
    }

    /**
     * Calcule le nombre de jours restants avant la date de fin du contrat.
     */
    _computeDaysLeft(value = this.props.value) {
        if (!value) {
            this.state.days_left = null;
            return;
        }

        const endDate = new Date(value);
        if (isNaN(endDate.getTime())) {
            this.state.days_left = null;
            return;
        }

        const today = new Date();
        const diffTime = endDate.setHours(0, 0, 0, 0) - today.setHours(0, 0, 0, 0);
        this.state.days_left = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    }
}

// Lien vers le template OWL
ContractAlertWidget.template = "contract_management.ContractAlertWidget";

// Enregistrement dans le registre des widgets de champs
registry.category("fields").add("contract_alert_widget", ContractAlertWidget);
