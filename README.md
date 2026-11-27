# Aya Services — Projet ERP Odoo 19 (Maroc / MAD)

## Présentation du projet
Déploiement et personnalisation d'une instance **Odoo 19 Community** pour **Aya Services** au Maroc (devise **MAD / DH**), exécutée sous Windows avec PostgreSQL et versionnée sur GitHub (`ayayoussfiii/odoo19-erp-maintenance`).

## Architecture & Environnement
- **Système :** Windows
- **Odoo 19 Community :** `C:\Program Files\Odoo 19.0.20261007`
- **Répertoire projet :** `C:\odoo19_projet`
- **Base de données PostgreSQL :** `erp_projet_db` (port `5432`)
- **Port applicatif Odoo :** `8070`
- **Module métier principal :** `erp_maintenance` + intégration `website_crm`

## Modules, Données & Fonctionnalités
1. **Identité & Configuration Société :** Profil **Aya Services**, contacts clients B2B marocains (cliniques, résidences, acteurs logistiques et tech) et tarification en **DH**.
2. **CRM & Pipeline Commercial (`seed_crm_pipeline.py`) :** Alimentation du pipeline avec des opportunités chiffrées en DH (*Opportunité de Clinique Al Amal Rabat*, *Audit Énergétique & Onduleurs - Rabat Tech*, *Extension Parc Climatisation - Clinique Al Amal*, *Contrat Maintenance Annuel - Résidence Les Jardins*, etc.).
3. **Catalogue Produits & Services (`seed_real_catalog.py`, `fix_product_categories.py`) :** Catalogue de 20 articles et prestations (`[AYA-EQ-001]`, `[AYA-SV-001]`, etc.) avec récupération d'images HD (Pexels, Openverse, Wikimedia), cache local, validation JPEG via Pillow et rattachement aux catégories internes.
4. **Site Web B2B & Boutique (`seed_website.py`, `seed_footer.py`, `publish_shop.py`, `seed_logo.py`) :** Page d'accueil QWeb sur mesure, pied de page corporate, publication du catalogue boutique et logo minimaliste Aya Services.
5. **Facturation PDF (`seed_invoice_style.py`, `fix_invoice_views.py`) :** Template QWeb PDF modernisé aux couleurs bleu/marine Aya Services avec blocs récapitulatifs clairs et montants en **DH**.
6. **Tableaux de Bord & Pilotage :** Suivi des meilleures ventes par chiffre d'affaires, produits vendus, catégories internes, ventes, facturation et métriques d'entrepôt.

## Scripts principaux
- `seed_real_catalog.py` : création et enrichissement visuel du catalogue de 20 offres.
- `fix_product_categories.py` : rattachement automatique des produits aux catégories internes.
- `seed_crm_pipeline.py` : injection et mise à jour des opportunités dans le pipeline CRM.
- `seed_website.py` / `seed_footer.py` / `publish_shop.py` / `seed_logo.py` : vitrine web, boutique et identité visuelle.
- `seed_invoice_style.py` / `fix_invoice_views.py` : mise en forme des factures PDF en MAD.