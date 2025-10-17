# -*- coding: utf-8 -*-
{
    "name": "Contract Management",
    "summary": "Gestion des contrats clients/fournisseurs avec alertes automatiques avant expiration",
    "description": """
Module de gestion des contrats clients et fournisseurs.
Permet de suivre les dates de début et de fin, le type de prestation,
et d'être alerté avant la date d'expiration.
""",
    "author": "Prisquin Georgelin",
    "website": "https://www.linkedin.com/in/prisquin-georgelin-fanomezanjanahary-7a8b98240/",
    "category": "Operations/Contracts",
    "version": "1.0.0",
    "depends": ["base", "mail", "web"],

    "data": [
        "security/ir.model.access.csv",
        "views/contract_views.xml",
        "views/menus.xml",
    ],

    "assets": {
        "web.assets_backend": [
            "contract_management/static/src/js/contract_alert_widget.js",
            "contract_management/static/src/xml/contract_alert_widget.xml",
        ],
    },

    "installable": True,
    "application": True,
    "license": "LGPL-3",
}