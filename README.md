

# 🚀 Odoo 17 E-commerce Automation - Order-to-Cash Workflow

Ce projet présente une implémentation complète d'un flux de vente automatisé sous **Odoo 17**, déployé avec **Docker**. L'objectif est de démontrer une capacité à configurer un ERP pour répondre à des besoins métiers complexes : de la boutique en ligne à la génération automatique de factures et la gestion des stocks.

## 🌟 Points Forts du Projet

- **Flux Order-to-Cash intégré** : Un achat sur le site web déclenche instantanément la réservation du stock et la création de la pièce comptable.
- **Automatisation Totale** : Configuration de la facturation automatique et des règles de réapprovisionnement.
- **Développement Sur-mesure** : Module Python personnalisé pour l'ajout de logique métier.
- **Architecture Moderne** : Environnement conteneurisé sous Docker pour une isolation et une portabilité totales.

---

## 🛠 Environnement Technique

| Composant | Version |
| :--- | :--- |
| **ERP** | Odoo 17.0 Community Edition |
| **Infrastructure** | Docker / Docker-Compose |
| **Base de données** | PostgreSQL 15 |
| **Langages** | Python (Logique métier), XML (Vues), CSV (Sécurité) |

---

## 🚀 Installation et Lancement

### 1. Prérequis

- Docker et Docker Desktop installés
- Git
- VS Code (optionnel, pour les modifications)

### 2. Démarrage de l'infrastructure

Clonez ce dépôt, naviguez dans le dossier et lancez les conteneurs :

```bash
cd vente_automatisée
docker-compose up -d
```

### 3. Restauration de la base de données

Pour visualiser les configurations, produits et historiques pré-configurés, restaurez le fichier backup fourni :

1. Accédez au gestionnaire de base de données :
   ```
   http://localhost:8070/web/database/manager
   ```

2. Cliquez sur **Restaurer une base de données**

3. Utilisez le **Master Password** (voir section Identifiants ci-dessous)

4. Sélectionnez le fichier **`commerce_2026-05-21_19-30-45.zip`** présent dans ce dépôt

5. Nommez la base : **`Ecommerce`**

---

## 🔐 Identifiants de Test

| Paramètre | Valeur |
| :--- | :--- |
| **URL Backend** | `http://localhost:8070/web` |
| **URL Boutique** | `http://localhost:8070/shop` |
| **Utilisateur Admin** | `admin@gmail.com` |
| **Mot de passe Admin** | `admin` |
| **Master Password (Backup/Restore)** | `hdk8-timz-52j8` |

---

## 📈 Workflow Implémenté

### Étape 1️⃣ - Frontend : Catalogue & Publication
Publication d'un catalogue de produits (exemple : vêtements) avec variantes (Tailles/Couleurs) et gestion des prix dynamiques.

**Aperçu du Site Web :**
![Website](screenshoots/website.png)

### Étape 2️⃣ - Tunnel d'Achat : Checkout Client
Processus de commande complet avec méthode de paiement par virement bancaire activée et validation du panier.

### Étape 3️⃣ - Backend Sales : Confirmation Automatique
Confirmation instantanée des commandes et calcul automatique des taxes en arrière-plan.

### Étape 4️⃣ - Logistique : Bon de Livraison
Génération immédiate d'un bon de livraison (Stock Picking) dans le module Inventaire.

**Aperçu de l'Inventaire :**
![Inventaire](screenshoots/inventaire.png)

### Étape 5️⃣ - Comptabilité : Facture Automatique
Création automatique de factures en brouillon prêtes pour la validation.

**Aperçu de la Facture Client :**
![Facture Client](screenshoots/Facture_client.png)

### Étape 6️⃣ - Logique Custom : Notifications Intelligentes
Surcharge de la méthode `action_confirm` en Python pour injecter des notifications dans le Chatter selon le montant de la commande.

**Aperçu des Devis/Commandes :**
![Devis](screenshoots/devis.png)

---

## 📂 Structure du Dépôt

```
vente_automatisée/
├── addons/                              # Modules personnalisés
│   └── module_0/                        # Module custom pour logique métier
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       ├── views/
│       └── security/
├── screenshoots/                        # Preuves visuelles du projet
│   ├── website.png                      # Aperçu du site web
│   ├── inventaire.png                   # Gestion des stocks
│   ├── Facture_client.png              # Facture générée automatiquement
│   └── devis.png                        # Commandes et devis
├── docker-compose.yml                   # Configuration des services
├── commerce_2026-05-21_19-30-45.zip    # Sauvegarde complète (backup DB)
└── Readme.md                            # Ce fichier
```

---

## 🛠 Commandes Docker Essentielles

### Gestion Quotidienne

```bash
# Démarrer l'environnement
docker-compose up -d

# Arrêter les services (sans supprimer les données)
docker-compose stop

# Redémarrer Odoo (CRUCIAL après modif Python)
docker-compose restart odoo

# Consulter les logs en temps réel
docker-compose logs -f odoo
```

### Développement de Modules

```bash
# Lister les conteneurs actifs
docker ps

# Créer un nouveau module
docker compose exec odoo odoo scaffold mon_module /mnt/extra-addons

# Forcer la mise à jour d'un module (quand l'UI est bloquée)
docker exec -it vente_automatise-odoo-1 odoo -u module_0 -d Ecommerce --db_host=db --db_user=odoo --db_password=odoo --stop-after-init
```

---

## 💡 Points Importants pour le Dev Loop

1. **Modifier le code** (Python ou XML) dans VS Code
2. **Si modif Python** ➡️ `docker-compose restart odoo`
3. **Aller dans Odoo** ➡️ Applications
4. **Si nouveau fichier** ➡️ Mise à jour de la liste des modules
5. **Chercher le module** ➡️ Mettre à niveau (Upgrade)

---

## 🏗 Architecture des 3 Piliers d'un Module Odoo

1. **Le Modèle (Python)** : `models/models.py`
   - Définit la base de données (ORM)
   - C'est le "Cerveau" : logique métier et calculs
   - Action : Nécessite **restart** + **Upgrade du module**

2. **La Vue (XML)** : `views/views.xml`
   - Définit l'interface (Formulaires, Listes, Boutons, Menus)
   - C'est le "Corps" : placement des éléments
   - Action : Nécessite **Upgrade du module**

3. **La Sécurité (CSV)** : `security/ir.model.access.csv`
   - Définit les droits (lire/écrire/créer)
   - ⚠️ Si oublié : les menus seront invisibles

---

## 🎓 Concepts Consultant Odoo

- **Standard vs Custom** : Privilégier la configuration sans code avant de développer
- **Héritage (`_inherit`)** : Étendre les modèles existants plutôt que les recréer
- **Many2one** : Clé étrangère (FK) - Un seul lien
- **One2many / Many2many** : Relations multiples
- **Computed Fields** : Champs calculés dynamiquement

---

## 📞 Support & Ressources

- **Liens Rapides Odoo** :
  - Mode Debug : `http://localhost:8070/web?debug=1`
  - Gestionnaire de Base : `http://localhost:8070/web/database/manager`

- **Dépannage** :
  - Erreur `RPC_ERROR` : Consulter les logs avec `docker-compose logs -f odoo`
  - Erreur `KeyError` : Le module n'est pas installé, l'installer dans Applications

---

## 📝 Conclusion

Projet réalisé pour démontrer une compréhension complète du flux Order-to-Cash en Odoo 17, incluant configuration métier, développement custom, et déploiement containerisé.

