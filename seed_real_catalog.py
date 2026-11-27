# -*- coding: utf-8 -*-
import os
import json
import base64
import urllib.request
import urllib.parse
from io import BytesIO
from PIL import Image

IMG_DIR = r"C:\odoo19_projet\product_images"
os.makedirs(IMG_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "AyaServicesOdooCatalog/1.0 (https://ayaservices.ma; contact@ayaservices.ma)",
    "Accept": "image/jpeg,image/png,*/*;q=0.5",
}

def to_valid_jpeg(raw_bytes):
    if not raw_bytes or len(raw_bytes) < 2000:
        return None
    try:
        img = Image.open(BytesIO(raw_bytes))
        img.load()
        if img.width < 150 or img.height < 150:
            return None
        img = img.convert("RGB")
        target_w, target_h = 800, 600
        src_w, src_h = img.size
        src_ratio = src_w / float(src_h)
        tgt_ratio = target_w / float(target_h)
        if src_ratio > tgt_ratio:
            new_w = int(src_h * tgt_ratio)
            left = (src_w - new_w) // 2
            img = img.crop((left, 0, left + new_w, src_h))
        else:
            new_h = int(src_w / tgt_ratio)
            top = (src_h - new_h) // 2
            img = img.crop((0, top, src_w, top + new_h))
        img = img.resize((target_w, target_h), Image.LANCZOS)
        out = BytesIO()
        img.save(out, format="JPEG", quality=88, optimize=True)
        return out.getvalue()
    except Exception:
        return None

def download_valid_jpeg(url, timeout=18):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "html" in ctype or "xml" in ctype or "text/" in ctype:
                return None
            return to_valid_jpeg(resp.read())
    except Exception:
        return None

def fetch_from_openverse(query):
    try:
        url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({
            "q": query,
            "page_size": 8,
        })
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=18) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for item in data.get("results", []):
            for candidate in (item.get("thumbnail"), item.get("url")):
                if not candidate:
                    continue
                jpg = download_valid_jpeg(candidate, timeout=15)
                if jpg:
                    return jpg
    except Exception:
        pass
    return None

def fetch_from_wikimedia(query):
    try:
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query",
            "generator": "search",
            "gsrsearch": f"filetype:bitmap {query}",
            "gsrnamespace": 6,
            "gsrlimit": 8,
            "prop": "imageinfo",
            "iiprop": "url|mime",
            "iiurlwidth": 1000,
            "format": "json",
        })
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=18) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        pages = data.get("query", {}).get("pages", {})
        for page in pages.values():
            infos = page.get("imageinfo") or []
            if not infos:
                continue
            info = infos[0]
            if info.get("mime") not in ("image/jpeg", "image/png"):
                continue
            img_url = info.get("thumburl") or info.get("url")
            if not img_url:
                continue
            jpg = download_valid_jpeg(img_url, timeout=15)
            if jpg:
                return jpg
    except Exception:
        pass
    return None

def get_real_photo_b64(sku, pexels_id=None, fallback_query="industrial maintenance"):
    cache_path = os.path.join(IMG_DIR, f"{sku}.jpg")

    # Verifier le cache existant (et supprimer s'il est corrompu)
    if os.path.exists(cache_path):
        with open(cache_path, "rb") as f:
            cached_raw = f.read()
        if to_valid_jpeg(cached_raw):
            return base64.b64encode(cached_raw).decode("ascii"), "cache"
        os.remove(cache_path)

    jpg = None
    source = None

    if pexels_id:
        pexels_url = f"https://images.pexels.com/photos/{pexels_id}/pexels-photo-{pexels_id}.jpeg?auto=compress&cs=tinysrgb&w=1000"
        jpg = download_valid_jpeg(pexels_url, timeout=15)
        if jpg:
            source = "Pexels"

    if not jpg:
        jpg = fetch_from_openverse(fallback_query)
        if jpg:
            source = "Openverse"

    if not jpg:
        jpg = fetch_from_wikimedia(fallback_query)
        if jpg:
            source = "Wikimedia"

    if not jpg:
        return None, "aucune"

    with open(cache_path, "wb") as f:
        f.write(jpg)
    return base64.b64encode(jpg).decode("ascii"), source

CATALOG = [
    {
        "sku": "AYA-NET-001", "cat": "Nettoyage & Hygiène", "kind": "service",
        "name": "Contrat Nettoyage Bureaux & Open Space (Mensuel)",
        "price": 6500.0, "cost": 3200.0, "pexels": "4792771", "q": "office cleaning vacuum cleaner",
        "desc": "Entretien quotidien des bureaux, sols, postes de travail et espaces communs avec produits écolabellisés.",
    },
    {
        "sku": "AYA-NET-002", "cat": "Nettoyage & Hygiène", "kind": "service",
        "name": "Nettoyage Vitres & Baies Vitrées Pro",
        "price": 1800.0, "cost": 750.0, "pexels": "18885426", "q": "window cleaner squeegee glass",
        "desc": "Lavage sans traces des vitrines commerciales, cloisons vitrées et baies d'immeubles.",
    },
    {
        "sku": "AYA-NET-003", "cat": "Nettoyage & Hygiène", "kind": "service",
        "name": "Lavage Façades Vitrées en Hauteur (Cordistes)",
        "price": 4900.0, "cost": 2400.0, "pexels": "35081286", "q": "building window washing facade",
        "desc": "Intervention certifiée sur façades d'immeubles et sièges sociaux avec harnais et nacelle.",
    },
    {
        "sku": "AYA-NET-004", "cat": "Nettoyage & Hygiène", "kind": "service",
        "name": "Décapage & Nettoyage Haute Pression Industriel",
        "price": 2400.0, "cost": 950.0, "pexels": "32520873", "q": "pressure washer cleaning floor",
        "desc": "Nettoyage haute pression des parkings, entrepôts, sols béton et cours industrielles.",
    },
    {
        "sku": "AYA-EQP-001", "cat": "Nettoyage & Hygiène", "kind": "goods", "qty": 12,
        "name": "Chariot de Ménage Professionnel Complet",
        "price": 2950.0, "cost": 1850.0, "pexels": "34516664", "q": "janitor cleaning cart bucket mop",
        "desc": "Chariot multi-bacs avec presse essoreuse, support sac 120L et rangements accessoires.",
    },
    {
        "sku": "AYA-EQP-002", "cat": "Nettoyage & Hygiène", "kind": "goods", "qty": 35,
        "name": "Pack Désinfection & Consommables Bio (Lot Pro)",
        "price": 690.0, "cost": 360.0, "pexels": "28576636", "q": "cleaning spray bottle disinfectant",
        "desc": "Lot complet : désinfectants virucides EN14476, microfibres haute densité et gants nitrile.",
    },
    {
        "sku": "AYA-EQP-003", "cat": "Nettoyage & Hygiène", "kind": "goods", "qty": 8,
        "name": "Robot Aspirateur & Laveur Autonome Bureaux",
        "price": 5400.0, "cost": 3600.0, "pexels": "8566427", "q": "robotic vacuum cleaner",
        "desc": "Aspiration et lavage automatisés silencieux pour open spaces et salles de réunion.",
    },
    {
        "sku": "AYA-CVC-001", "cat": "Maintenance CVC & Électricité", "kind": "service",
        "name": "Maintenance Préventive Climatisation & VRV",
        "price": 2200.0, "cost": 900.0, "pexels": "32588555", "q": "hvac air conditioner unit technician",
        "desc": "Contrôle pression fluide, nettoyage échangeurs/filtres et test complet des unités CVC.",
    },
    {
        "sku": "AYA-CVC-002", "cat": "Maintenance CVC & Électricité", "kind": "service",
        "name": "Dépannage & Réparation Groupe Froid / Split",
        "price": 1450.0, "cost": 600.0, "pexels": "33671149", "q": "air conditioning compressor outdoor unit",
        "desc": "Diagnostic électronique, réparation carte inverter et remise en service rapide sous 24h.",
    },
    {
        "sku": "AYA-CVC-003", "cat": "Maintenance CVC & Électricité", "kind": "goods", "qty": 20,
        "name": "Thermostat Digital Programmable CVC",
        "price": 850.0, "cost": 480.0, "pexels": "32737485", "q": "digital wall thermostat hvac",
        "desc": "Boîtier de régulation murale précis avec programmation hebdomadaire et mode éco.",
    },
    {
        "sku": "AYA-ELE-001", "cat": "Maintenance CVC & Électricité", "kind": "service",
        "name": "Maintenance Armoire Électrique & TGBT",
        "price": 3100.0, "cost": 1400.0, "pexels": "27928762", "q": "electrical distribution board panel",
        "desc": "Serrage connexions, dépoussiérage TGBT, test différentiels et équilibrage des phases.",
    },
    {
        "sku": "AYA-ELE-002", "cat": "Maintenance CVC & Électricité", "kind": "service",
        "name": "Audit & Mise en Conformité Électrique Tertiaire",
        "price": 4200.0, "cost": 1900.0, "pexels": "34054475", "q": "circuit breaker electrical cabinet",
        "desc": "Inspection réglementaire complète avec rapport d'anomalies et schéma unifilaire.",
    },
    {
        "sku": "AYA-EQP-004", "cat": "Maintenance CVC & Électricité", "kind": "goods", "qty": 15,
        "name": "Multimètre Numérique Pro & Kit Diagnostic",
        "price": 1290.0, "cost": 740.0, "pexels": "38292956", "q": "digital multimeter",
        "desc": "Multimètre TRMS CAT III 600V avec cordons isolés et mallette d'intervention.",
    },
    {
        "sku": "AYA-PLB-001", "cat": "Plomberie & Aménagement", "kind": "service",
        "name": "Maintenance Plomberie & Sanitaires Collectifs",
        "price": 1350.0, "cost": 550.0, "pexels": "8486927", "q": "plumbing pipes valve industrial",
        "desc": "Recherche de fuites, remplacement robinetterie, détartrage et entretien réseaux EU/EP.",
    },
    {
        "sku": "AYA-EQP-005", "cat": "Plomberie & Aménagement", "kind": "goods", "qty": 18,
        "name": "Clé Serre-Tube Industrielle & Kit Plomberie",
        "price": 580.0, "cost": 310.0, "pexels": "8488058", "q": "pipe wrench tool",
        "desc": "Clé acier forgé haute résistance pour maintenance tuyauterie et raccords industriels.",
    },
    {
        "sku": "AYA-AMN-001", "cat": "Plomberie & Aménagement", "kind": "service",
        "name": "Peinture & Rafraîchissement Locaux Professionnels",
        "price": 3800.0, "cost": 1750.0, "pexels": "6764282", "q": "paint roller painting wall",
        "desc": "Préparation des murs, enduit et application 2 couches peinture acrylique lessivable.",
    },
    {
        "sku": "AYA-AMN-002", "cat": "Plomberie & Aménagement", "kind": "service",
        "name": "Aménagement Espace Accueil & Bureaux Clé en Main",
        "price": 18500.0, "cost": 11500.0, "pexels": "36631641", "q": "modern office interior lobby",
        "desc": "Conception, éclairage architectural, revêtements et mobilier sur mesure pour entreprises.",
    },
    {
        "sku": "AYA-AMN-003", "cat": "Plomberie & Aménagement", "kind": "service",
        "name": "Rénovation & Cloisonnement Plateaux Bureaux",
        "price": 24000.0, "cost": 15200.0, "pexels": "38797993", "q": "modern office workspace glass",
        "desc": "Cloisons vitrées acoustiques, faux plafonds modulaires et mise à niveau complète.",
    },
    {
        "sku": "AYA-SEC-001", "cat": "Équipements & Sécurité", "kind": "goods", "qty": 25,
        "name": "Extincteur Certifié 6 kg (Poudre ABC / CO2)",
        "price": 490.0, "cost": 260.0, "pexels": "19107333", "q": "fire extinguisher",
        "desc": "Extincteur conforme aux normes incendie avec support mural et vérification annuelle incluse.",
    },
    {
        "sku": "AYA-SEC-002", "cat": "Équipements & Sécurité", "kind": "goods", "qty": 40,
        "name": "Kit EPI Chantier — Casque Certifié & Masque Filtrant",
        "price": 340.0, "cost": 175.0, "pexels": "10739750", "q": "hard hat safety helmet construction",
        "desc": "Casque de chantier EN397 haute visibilité + masque respiratoire filtrant pour techniciens.",
    },
]

PT = env["product.template"]
has_storable = "is_storable" in PT._fields
has_shop = "website_published" in PT._fields
has_pub_cat = "public_categ_ids" in PT._fields and "product.public.category" in env

cat_map = {}
if has_pub_cat:
    CatModel = env["product.public.category"]
    for idx, cat_name in enumerate([
        "Nettoyage & Hygiène",
        "Maintenance CVC & Électricité",
        "Plomberie & Aménagement",
        "Équipements & Sécurité",
    ], start=1):
        rec = CatModel.search([("name", "=", cat_name)], limit=1)
        if not rec:
            rec = CatModel.create({"name": cat_name, "sequence": idx * 10})
        cat_map[cat_name] = rec.id

stock_loc = None
if "stock.warehouse" in env:
    wh = env["stock.warehouse"].search([("company_id", "=", env.company.id)], limit=1)
    if wh:
        stock_loc = wh.lot_stock_id

created_count = 0
updated_count = 0
handled_ids = set()

for item in CATALOG:
    img_b64, src = get_real_photo_b64(item["sku"], item.get("pexels"), item.get("q"))
    print(f"[{src}] {item['sku']} - {item['name']}")

    vals = {
        "name": item["name"],
        "default_code": item["sku"],
        "list_price": item["price"],
        "standard_price": item["cost"],
        "description_sale": item["desc"],
        "sale_ok": True,
        "purchase_ok": item["kind"] == "goods",
    }

    if item["kind"] == "service":
        vals["type"] = "service"
    else:
        vals["type"] = "consu"
        if has_storable:
            vals["is_storable"] = True

    if img_b64:
        vals["image_1920"] = img_b64
    if has_shop:
        vals["website_published"] = True
    if has_pub_cat and item["cat"] in cat_map:
        vals["public_categ_ids"] = [(6, 0, [cat_map[item["cat"]]])]

    existing = PT.search([("default_code", "=", item["sku"])], limit=1)
    if not existing:
        existing = PT.search([("name", "=", item["name"])], limit=1)

    if existing:
        existing.write(vals)
        prod = existing
        updated_count += 1
    else:
        prod = PT.create(vals)
        created_count += 1

    handled_ids.add(prod.id)

    if item["kind"] == "goods" and stock_loc and "stock.quant" in env and item.get("qty"):
        variant = prod.product_variant_id
        if variant:
            cur_qty = env["stock.quant"]._get_available_quantity(variant, stock_loc)
            if cur_qty < item["qty"]:
                env["stock.quant"]._update_available_quantity(variant, stock_loc, item["qty"] - cur_qty)

old_products = PT.search([("id", "not in", list(handled_ids)), ("sale_ok", "=", True)])
for op in old_products:
    n = (op.name or "").lower()
    if any(k in n for k in ["clim", "cvc", "froid"]):
        q = "air conditioner unit"
    elif any(k in n for k in ["elec", "armoire", "cabl", "led"]):
        q = "electrical panel"
    elif any(k in n for k in ["nettoy", "menage", "vitre", "hygi"]):
        q = "office cleaning"
    elif any(k in n for k in ["plomb", "eau", "sanit"]):
        q = "plumbing pipe"
    else:
        q = "maintenance tools technician"

    img_b64, src = get_real_photo_b64(f"OLD_{op.id}", None, q)
    print(f"[{src}] OLD #{op.id} - {op.name}")
    up_vals = {}
    if img_b64:
        up_vals["image_1920"] = img_b64
    if has_shop:
        up_vals["website_published"] = True
    if up_vals:
        op.write(up_vals)

env.cr.commit()
print(f"CATALOG_OK : {created_count} crees, {updated_count} mis a jour, {len(old_products)} anciens actualises.")