# -*- coding: utf-8 -*-
import os
import io
import base64
from PIL import Image, ImageDraw, ImageFont

LOGO_PATH = r"C:\odoo19_projet\assets\aya_services_logo.png"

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

def build_logo_png():
    # Logo horizontal haute resolution (fond transparent) pour navbar Odoo & documents
    W, H = 680, 160
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Embleme carre arrondi bleu marine -> bleu electrique
    box_x0, box_y0, box_x1, box_y1 = 16, 16, 144, 144
    draw.rounded_rectangle([box_x0, box_y0, box_x1, box_y1], radius=32, fill=(15, 31, 68, 255))

    # Accent lumineux interne (chevron / engrenage / toit technique)
    cx, cy = (box_x0 + box_x1) // 2, (box_y0 + box_y1) // 2
    draw.polygon(
        [(cx, cy - 34), (cx + 32, cy + 4), (cx + 16, cy + 4), (cx, cy - 14), (cx - 16, cy + 4), (cx - 32, cy + 4)],
        fill=(56, 189, 248, 255),
    )
    draw.rounded_rectangle([cx - 26, cy + 12, cx + 26, cy + 28], radius=7, fill=(255, 255, 255, 255))

    # Texte principal : AYA SERVICES
    f_brand = load_font(44, bold=True)
    f_sub = load_font(17, bold=True)

    draw.text((168, 28), "AYA", font=f_brand, fill=(15, 31, 68, 255))
    aya_w = draw.textbbox((168, 28), "AYA", font=f_brand)[2] - 168
    draw.text((168 + aya_w + 12, 28), "SERVICES", font=f_brand, fill=(29, 78, 216, 255))

    # Sous-titre metier
    draw.text((170, 92), "FACILITY MANAGEMENT & MAINTENANCE", font=f_sub, fill=(100, 116, 139, 255))

    img.save(LOGO_PATH, format="PNG", optimize=True)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

logo_b64 = build_logo_png()

# 1. Mettre a jour le logo de la societe active
company = env.company
company.write({"logo": logo_b64})

# 2. Mettre a jour le champ logo du site web si present
website = env["website"].search([], limit=1)
if website and "logo" in website._fields:
    website.write({"logo": logo_b64})

# 3. Remplacer "Your Logo" dans les vues de header / navbar si present
View = env["ir.ui.view"].with_context(active_test=False)
updated_views = 0
for v in View.search([("arch_db", "ilike", "Your Logo")]):
    new_arch = v.arch_db.replace("Your Logo", "AYA SERVICES")
    if new_arch != v.arch_db:
        try:
            v.write({"arch_db": new_arch})
            updated_views += 1
        except Exception as e:
            print(f"[WARN] Vue #{v.id} ({v.key or v.name}) non modifiee: {e}")

env.cr.commit()
print(f"LOGO_AYA_OK - Fichier: {LOGO_PATH} | Societe: {company.name} | Vues mises a jour: {updated_views}")