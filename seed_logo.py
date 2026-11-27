# -*- coding: utf-8 -*-
import os
import io
import math
import base64
from PIL import Image, ImageDraw, ImageFont

LOGO_PATH = r"C:\odoo19_projet\assets\aya_services_logo.png"

def load_font(size, bold=False):
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\calibrib.ttf"]
        if bold else
        [r"C:\Windows\Fonts\segoeuil.ttf", r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def build_clean_logo():
    # Logo horizontal fin et moderne sur fond transparent
    W, H = 720, 140
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Symbole minimaliste : double arc / point d'ancrage technique fin
    cx, cy = 62, 70
    r_outer = 34
    draw.arc([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], start=35, end=315, fill=(15, 31, 68, 255), width=6)
    draw.arc([cx - 22, cy - 22, cx + 22, cy + 22], start=140, end=350, fill=(29, 78, 216, 255), width=5)
    # Point accent cyan
    draw.ellipse([cx + 14, cy - 18, cx + 26, cy - 6], fill=(14, 165, 233, 255))

    # Typographie sobre et aeree
    f_main = load_font(42, bold=True)
    f_light = load_font(42, bold=False)
    f_tag = load_font(14, bold=False)

    x_txt = 118
    draw.text((x_txt, 34), "aya", font=f_main, fill=(15, 31, 68, 255))
    w_aya = draw.textbbox((x_txt, 34), "aya", font=f_main)[2] - x_txt
    draw.text((x_txt + w_aya + 8, 34), "services", font=f_light, fill=(51, 65, 85, 255))

    # Fine ligne et signature discrete
    draw.line([(x_txt, 92), (x_txt + 235, 92)], fill=(203, 213, 225, 255), width=1)
    draw.text((x_txt, 99), "FACILITY & MAINTENANCE", font=f_tag, fill=(100, 116, 139, 255))

    img.save(LOGO_PATH, format="PNG", optimize=True)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

logo_b64 = build_clean_logo()

company = env.company
company.write({"logo": logo_b64})

website = env["website"].search([], limit=1)
if website and "logo" in website._fields:
    website.write({"logo": logo_b64})

View = env["ir.ui.view"].with_context(active_test=False)
updated_views = 0
for v in View.search([("arch_db", "ilike", "AYA SERVICES")]):
    new_arch = v.arch_db.replace("AYA SERVICES", "aya services")
    if new_arch != v.arch_db:
        try:
            v.write({"arch_db": new_arch})
            updated_views += 1
        except Exception:
            pass

env.cr.commit()
print(f"LOGO_MINIMAL_OK - {LOGO_PATH} | Vues mises a jour: {updated_views}")