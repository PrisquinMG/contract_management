# Contract Management Module - Odoo 18

## 🧾 Description

Le module **Contract Management** permet de gérer des contrats clients/fournisseurs avec :

- Suivi des dates de début et de fin
- Statut automatique (`draft`, `active`, `expired`)
- Alerte visuelle pour les contrats proches de leur date de fin
- Vue liste avec lignes rouges pour les alertes
- Filtre de recherche “Proche de fin”
- Chatter et suivi des modifications (tracking)
- Widget OWL optionnel affichant le nombre de jours restants avant expiration
- Contrôle d’accès minimal pour sécuriser les données

---

## ⚙️ Installation

1. Copier le dossier du module **`contract_management/`** dans le dossier `addons` d’Odoo 18.
2. Mettre à jour la liste des modules :
   - Ouvrir **Applications** → Menu ⚙️ → **Mettre à jour la liste des modules**
3. Installer le module :
   - Rechercher **Contract Management** dans la liste et cliquer sur **Installer**
4. Vérifier les droits d’accès :
   - Utilisateurs standards : lecture, création et modification
   - Administrateurs : lecture, création, modification et suppression

---

## 🧪 Test du module

### 1. Créer un contrat
- Menu : **Contrats → Gestion des contrats → Créer**
- Renseigner :
  - Titre
  - Client/Fournisseur
  - Type de prestation
  - Dates de début et de fin

### 2. Vérifier les alertes
- Si la date de fin est proche (moins de 7 jours), le champ `Proche de fin` devient **activé**
- La ligne du contrat est affichée **en rouge** dans la vue liste

### 3. Filtrer les contrats proches de fin
- Dans la vue liste → bouton **Filtres** → cocher **Proche de fin**

### 4. Vérifier le statut automatique
| Situation | Statut attendu |
|------------|----------------|
| Avant la date de début | `Brouillon` |
| Entre début et fin | `Actif` |
| Après la date de fin | `Expiré` |

### 5. Widget OWL (optionnel)
- Dans le formulaire, le champ **Date de fin** affiche automatiquement le nombre de jours restants avant expiration.

### 6. Chatter et tracking
- Toutes les modifications des champs suivis (`name`, `start_date`, `end_date`, `state`, etc.) sont enregistrées dans le chatter.

---

## 📂 Structure du module

# Contract Management Module - Odoo 18

## 🧾 Description

Le module **Contract Management** permet de gérer des contrats clients/fournisseurs avec :

- Suivi des dates de début et de fin
- Statut automatique (`draft`, `active`, `expired`)
- Alerte visuelle pour les contrats proches de leur date de fin
- Vue liste avec lignes rouges pour les alertes
- Filtre de recherche “Proche de fin”
- Chatter et suivi des modifications (tracking)
- Widget OWL optionnel affichant le nombre de jours restants avant expiration
- Contrôle d’accès minimal pour sécuriser les données

---

## ⚙️ Installation

1. Copier le dossier du module **`contract_management/`** dans le dossier `addons` d’Odoo 18.
2. Mettre à jour la liste des modules :
   - Ouvrir **Applications** → Menu ⚙️ → **Mettre à jour la liste des modules**
3. Installer le module :
   - Rechercher **Contract Management** dans la liste et cliquer sur **Installer**
4. Vérifier les droits d’accès :
   - Utilisateurs standards : lecture, création et modification
   - Administrateurs : lecture, création, modification et suppression

---

## 🧪 Test du module

### 1. Créer un contrat
- Menu : **Contrats → Gestion des contrats → Créer**
- Renseigner :
  - Titre
  - Client/Fournisseur
  - Type de prestation
  - Dates de début et de fin

### 2. Vérifier les alertes
- Si la date de fin est proche (moins de 7 jours), le champ `Proche de fin` devient **activé**
- La ligne du contrat est affichée **en rouge** dans la vue liste

### 3. Filtrer les contrats proches de fin
- Dans la vue liste → bouton **Filtres** → cocher **Proche de fin**

### 4. Vérifier le statut automatique
| Situation | Statut attendu |
|------------|----------------|
| Avant la date de début | `Brouillon` |
| Entre début et fin | `Actif` |
| Après la date de fin | `Expiré` |

### 5. Widget OWL (optionnel)
- Dans le formulaire, le champ **Date de fin** affiche automatiquement le nombre de jours restants avant expiration.

### 6. Chatter et tracking
- Toutes les modifications des champs suivis (`name`, `start_date`, `end_date`, `state`, etc.) sont enregistrées dans le chatter.

---

## 📂 Structure du module

# Contract Management Module - Odoo 18

## 🧾 Description

Le module **Contract Management** permet de gérer des contrats clients/fournisseurs avec :

- Suivi des dates de début et de fin
- Statut automatique (`draft`, `active`, `expired`)
- Alerte visuelle pour les contrats proches de leur date de fin
- Vue liste avec lignes rouges pour les alertes
- Filtre de recherche “Proche de fin”
- Chatter et suivi des modifications (tracking)
- Widget OWL optionnel affichant le nombre de jours restants avant expiration
- Contrôle d’accès minimal pour sécuriser les données

---

## ⚙️ Installation

1. Copier le dossier du module **`contract_management/`** dans le dossier `addons` d’Odoo 18.
2. Mettre à jour la liste des modules :
   - Ouvrir **Applications** → Menu ⚙️ → **Mettre à jour la liste des modules**
3. Installer le module :
   - Rechercher **Contract Management** dans la liste et cliquer sur **Installer**
4. Vérifier les droits d’accès :
   - Utilisateurs standards : lecture, création et modification
   - Administrateurs : lecture, création, modification et suppression

---

## 🧪 Test du module

### 1. Créer un contrat
- Menu : **Contrats → Gestion des contrats → Créer**
- Renseigner :
  - Titre
  - Client/Fournisseur
  - Type de prestation
  - Dates de début et de fin

### 2. Vérifier les alertes
- Si la date de fin est proche (moins de 7 jours), le champ `Proche de fin` devient **activé**
- La ligne du contrat est affichée **en rouge** dans la vue liste

### 3. Filtrer les contrats proches de fin
- Dans la vue liste → bouton **Filtres** → cocher **Proche de fin**

### 4. Vérifier le statut automatique
| Situation | Statut attendu |
|------------|----------------|
| Avant la date de début | `Brouillon` |
| Entre début et fin | `Actif` |
| Après la date de fin | `Expiré` |

### 5. Widget OWL (optionnel)
- Dans le formulaire, le champ **Date de fin** affiche automatiquement le nombre de jours restants avant expiration.

### 6. Chatter et tracking
- Toutes les modifications des champs suivis (`name`, `start_date`, `end_date`, `state`, etc.) sont enregistrées dans le chatter.

---

## 📂 Structure du module

contract_management/
├── init.py
├── manifest.py
├── models/
│ ├── init.py
│ └── contract_management.py
├── security/
│ └── ir.model.access.csv
├── views/
│ ├── contract_views.xml
│ └── menu.xml
├── static/
│ └── src/
│ ├── js/
│ │ └── contract_alert_widget.js
│ └── xml/
│ └── contract_alert_widget.xml
└── README.md


---

## 🧩 Notes supplémentaires

- Compatible avec **Odoo 18** (et rétrocompatible 17/16)
- Les droits d’accès sont définis dans `security/ir.model.access.csv`
- Le widget OWL se trouve dans :
  - `static/src/js/contract_alert_widget.js`
  - `static/src/xml/contract_alert_widget.xml`
- Les assets OWL sont déclarés dans `__manifest__.py` pour être chargés automatiquement

---

## 🏁 Auteur
**Prisquin Georgelin**  
📧 prisquin.mg@gmail.com  
🌐 [https://www.linkedin.com/in/prisquin-georgelin-fanomezanjanahary-7a8b98240/]