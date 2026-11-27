# -*- coding: utf-8 -*-

Product = env["product.template"]
Categ = env["product.category"]

def get_or_create_categ(name, parent_id=False):
    c = Categ.search([("name", "=", name)], limit=1)
    if not c:
        vals = {"name": name}
        if parent_id:
            vals["parent_id"] = parent_id
        c = Categ.create(vals)
    return c

root_aya = get_or_create_categ("Aya Services")
cat_cvc = get_or_create_categ("Maintenance CVC & Énergie", root_aya.id)
cat_net = get_or_create_categ("Hygiène & Nettoyage", root_aya.id)
cat_sec = get_or_create_categ("Sécurité & Travaux", root_aya.id)
cat_srv = get_or_create_categ("Contrats & Prestations", root_aya.id)
cat_eqp = get_or_create_categ("Équipements & Fournitures", root_aya.id)

updated = 0
for p in Product.search([]):
    txt = f"{p.default_code or ''} {p.name or ''}".lower()
    if any(k in txt for k in ["clim", "cvc", "vrv", "onduleur", "énerg", "energ"]):
        target = cat_cvc
    elif any(k in txt for k in ["nettoy", "hygiène", "hygiene", "vitrerie", "désinfect", "desinfect"]):
        target = cat_net
    elif any(k in txt for k in ["extinct", "sécurité", "securite", "epi", "cloison", "électri", "electri"]):
        target = cat_sec
    elif "sv" in (p.default_code or "").lower() or "contrat" in txt or "audit" in txt:
        target = cat_srv
    else:
        target = cat_eqp

    if not p.categ_id or p.categ_id.name in ("All", "Tous", "Aucun"):
        p.write({"categ_id": target.id})
        updated += 1

env.cr.commit()
print(f"CATEGORIES_MAJ_OK - {updated} produit(s) rattache(s) a une categorie interne.")