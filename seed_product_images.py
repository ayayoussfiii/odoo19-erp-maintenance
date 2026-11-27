# -*- coding: utf-8 -*-
import os
import io
import re
import base64
import textwrap
from PIL import Image, ImageDraw, ImageFont

IMG_DIR = r"C:\odoo19_projet\product_images"

def slugify(text):
    text = (text or "").lower().strip()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")

def load_font(size, bold=False):
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold else
        [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def pick_theme(name, categ_name, prod_type):
    txt = f"{name} {categ_name}".lower()
    if any(k in txt for k in ["nettoy", "hygien", "propre", "desinfect", "lavage", "vitre"]):
        return ((9, 25, 58), (2, 132, 199), (56, 189, 248), "NETTOYAGE & HYGIÈNE", "NH")
    if any(k in txt for k in ["maint", "cvc", "clim", "electr", "plomb", "depann", "audit", "techn", "sla"]):
        return ((15, 23, 42), (37, 99, 235), (96, 165, 250), "MAINTENANCE TECHNIQUE", "MT")
    if any(k in txt for k in ["amenag", "peint", "travaux", "cloison", "led", "renov", "chantier", "projet"]):
        return ((23, 21, 59), (79, 70, 229), (129, 140, 248), "AMÉNAGEMENT & PROJETS", "AP")
    if prod_type != "service" or any(k in txt for k in ["filtre", "piece", "kit", "produit", "stock", "materiel", "cable", "ampoule", "detergent"]):
        return ((6, 48, 43), (13, 148, 136), (45, 212, 191), "STOCK & FOURNITURES", "SF")
    return ((9, 15, 30), (29, 78, 216), (56, 189, 248), "AYA SERVICES B2B", "AS")

def make_gradient(w, h, c1, c2):
    img = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / float(h - 1)
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b, 255))
    return img

def generate_product_image(product):
    W, H = 800, 800
    name = product.name or "Produit Aya Services"
    categ = product.categ_id.name if product.categ_id else ""
    c1, c2, accent, label, monogram = pick_theme(name, categ, product.type)

    img = make_gradient(W, H, c1, c2)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # Cercles decoratifs translucides
    od.ellipse([500, -140, 960, 320], fill=(accent[0], accent[1], accent[2], 45))
    od.ellipse([-160, 480, 280, 920], fill=(255, 255, 255, 22))

    # Carte interne effet verre
    od.rounded_rectangle([48, 48, W - 48, H - 48], radius=36, fill=(255, 255, 255, 16), outline=(255, 255, 255, 48), width=2)

    # Pastille monogramme centrale
    cx, cy = W // 2, 265
    od.ellipse([cx - 82, cy - 82, cx + 82, cy + 82], fill=(accent[0], accent[1], accent[2], 45), outline=(accent[0], accent[1], accent[2], 180), width=3)
    od.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], fill=(15, 23, 42, 180))

    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    f_badge = load_font(22, bold=True)
    f_mono = load_font(46, bold=True)
    f_title = load_font(42, bold=True)
    f_meta = load_font(24, bold=False)
    f_price = load_font(30, bold=True)

    # Badge categorie en haut
    tb = draw.textbbox((0, 0), label, font=f_badge)
    bw = (tb[2] - tb[0]) + 44
    bh = (tb[3] - tb[1]) + 22
    bx = (W - bw) // 2
    by = 92
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=999, fill=(15, 23, 42, 170), outline=(accent[0], accent[1], accent[2], 220), width=2)
    draw.text((bx + 22, by + 9), label, font=f_badge, fill=(224, 242, 254, 255))

    # Monogramme
    mb = draw.textbbox((0, 0), monogram, font=f_mono)
    mw, mh = mb[2] - mb[0], mb[3] - mb[1]
    draw.text((cx - mw // 2, cy - mh // 2 - 4), monogram, font=f_mono, fill=(255, 255, 255, 255))

    # Nom du produit (multi-lignes centre)
    lines = textwrap.wrap(name, width=24)[:3]
    y_text = 395
    for line in lines:
        lb = draw.textbbox((0, 0), line, font=f_title)
        lw = lb[2] - lb[0]
        draw.text(((W - lw) // 2, y_text), line, font=f_title, fill=(255, 255, 255, 255))
        y_text += 56

    # Ligne separatrice
    draw.line([(120, 620), (W - 120, 620)], fill=(255, 255, 255, 55), width=2)

    # Pied de carte : marque + ref + prix
    ref = product.default_code or f"REF-{product.id:03d}"
    type_lbl = "Service" if product.type == "service" else "Produit"
    left_txt = f"AYA SERVICES  •  {ref}  •  {type_lbl}"
    draw.text((88, 665), left_txt, font=f_meta, fill=(203, 213, 225, 255))

    curr = product.currency_id.symbol or "MAD"
    price_txt = f"{product.list_price:,.2f} {curr}".replace(",", " ")
    pb = draw.textbbox((0, 0), price_txt, font=f_price)
    pw = pb[2] - pb[0]
    draw.text((W - 88 - pw, 660), price_txt, font=f_price, fill=(accent[0], accent[1], accent[2], 255))

    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

def find_local_image(product):
    if not os.path.isdir(IMG_DIR):
        return None
    candidates = []
    if product.default_code:
        candidates.append(slugify(product.default_code))
    candidates.append(slugify(product.name))
    candidates.append(str(product.id))
    for fname in os.listdir(IMG_DIR):
        stem, ext = os.path.splitext(fname)
        if ext.lower() in (".png", ".jpg", ".jpeg", ".webp") and slugify(stem) in candidates:
            with open(os.path.join(IMG_DIR, fname), "rb") as f:
                return base64.b64encode(f.read()).decode("ascii"), fname
    return None

products = env["product.template"].search([])
updated = 0
for p in products:
    local = find_local_image(p)
    if local:
        img_b64, src = local
        source = f"fichier local ({src})"
    else:
        img_b64 = generate_product_image(p)
        source = "visuel HD genere"
    p.write({"image_1920": img_b64})
    updated += 1
    print(f"[OK] #{p.id} | {p.name} -> {source}")

env.cr.commit()
print(f"IMAGES_PRODUITS_OK - {updated} produit(s) mis a jour.")