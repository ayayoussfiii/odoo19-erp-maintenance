# -*- coding: utf-8 -*-
website = env['website'].search([], limit=1)
if website:
    website.write({'name': 'Aya Services'})

page = env['website.page'].search([('url', '=', '/'), ('website_id', '=', website.id if website else False)], limit=1)
if not page:
    page = env['website.page'].search([('url', '=', '/')], limit=1)

view = page.view_id if page and page.view_id else env.ref('website.homepage', raise_if_not_found=False)
if not view:
    raise ValueError("Vue website.homepage introuvable.")

if website and not view.website_id:
    spec = env['ir.ui.view'].search([('key', '=', view.key), ('website_id', '=', website.id)], limit=1)
    if spec:
        view = spec

view_key = view.key or 'website.homepage'

part_css = """
<style>
.aya-home{font-family:'Inter',system-ui,sans-serif;color:#0f172a}
.aya-hero{background:radial-gradient(circle at 15% 20%,rgba(14,165,233,.32),transparent 45%),radial-gradient(circle at 85% 30%,rgba(99,102,241,.32),transparent 45%),linear-gradient(135deg,#090d1a 0%,#0f172a 55%,#1e1b4b 100%);color:#f8fafc;padding:96px 0 84px}
.aya-pill{display:inline-block;padding:6px 16px;border-radius:999px;background:rgba(56,189,248,.14);border:1px solid rgba(56,189,248,.38);color:#7dd3fc;font-size:.82rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase}
.aya-grad{background:linear-gradient(90deg,#38bdf8,#818cf8,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.aya-btn1{background:linear-gradient(90deg,#0284c7,#4f46e5);border:none;color:#fff!important;padding:14px 28px;border-radius:12px;font-weight:600;box-shadow:0 12px 28px rgba(79,70,229,.35);transition:transform .2s}
.aya-btn1:hover{transform:translateY(-2px)}
.aya-btn2{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.24);color:#f8fafc!important;padding:14px 26px;border-radius:12px;font-weight:600}
.aya-btn2:hover{background:rgba(255,255,255,.16)}
.aya-glass{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(12px);border-radius:20px;padding:28px}
.aya-kpi{background:rgba(15,23,42,.68);border:1px solid rgba(148,163,184,.2);border-radius:14px;padding:16px}
.aya-card{background:#fff;border:1px solid #e2e8f0;border-radius:20px;padding:30px 24px;height:100%;transition:transform .25s,box-shadow .25s,border-color .25s}
.aya-card:hover{transform:translateY(-6px);box-shadow:0 20px 40px rgba(15,23,42,.09);border-color:#38bdf8}
.aya-ico{width:52px;height:52px;border-radius:14px;display:inline-flex;align-items:center;justify-content:center;font-size:1.35rem;margin-bottom:16px}
.aya-cta{background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 60%,#0369a1 100%);border-radius:24px;color:#fff;padding:54px 36px}
</style>
"""

part_hero = """
<section class="aya-hero">
  <div class="container">
    <div class="row align-items-center g-5">
      <div class="col-lg-7">
        <span class="aya-pill mb-3">Tamesna &amp; Rabat • Maroc</span>
        <h1 class="display-4 fw-bold mt-2 mb-4" style="line-height:1.12">
          Maintenance Technique &amp; <span class="aya-grad">Pilotage ERP</span> Nouvelle Génération
        </h1>
        <p class="lead mb-4" style="color:#cbd5e1;max-width:580px">
          Aya Services accompagne les cliniques, plateformes logistiques et résidences professionnelles au Maroc : installation CVC, maintenance préventive 24/7 et suivi temps réel de vos équipements.
        </p>
        <div class="d-flex flex-wrap gap-3 mt-4">
          <a href="/contactus" class="btn aya-btn1">Demander un devis gratuit</a>
          <a href="#aya-services" class="btn aya-btn2">Découvrir nos services</a>
        </div>
      </div>
      <div class="col-lg-5">
        <div class="aya-glass shadow-lg">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <span class="fw-semibold text-white">Centre de Supervision Aya</span>
            <span class="badge rounded-pill" style="background:#10b981">En ligne 24/7</span>
          </div>
          <div class="row g-3">
            <div class="col-6"><div class="aya-kpi"><div class="h3 fw-bold mb-0" style="color:#38bdf8">99.8%</div><small style="color:#94a3b8">Disponibilité parc</small></div></div>
            <div class="col-6"><div class="aya-kpi"><div class="h3 fw-bold mb-0" style="color:#34d399">&lt; 2h</div><small style="color:#94a3b8">Délai d'intervention</small></div></div>
            <div class="col-6"><div class="aya-kpi"><div class="h3 fw-bold mb-0" style="color:#a78bfa">100%</div><small style="color:#94a3b8">Traçabilité Odoo ERP</small></div></div>
            <div class="col-6"><div class="aya-kpi"><div class="h3 fw-bold mb-0" style="color:#fbbf24">MAD</div><small style="color:#94a3b8">Contrats transparents</small></div></div>
          </div>
          <hr style="border-color:rgba(255,255,255,.12);margin:20px 0"/>
          <div class="small" style="color:#cbd5e1"><i class="fa fa-check-circle me-2" style="color:#34d399"/>Alertes stock &amp; interventions en temps réel</div>
        </div>
      </div>
    </div>
  </div>
</section>
"""

part_body = """
<section id="aya-services" class="py-5" style="background:#f8fafc">
  <div class="container py-4">
    <div class="text-center mb-5">
      <span class="badge rounded-pill px-3 py-2 mb-2" style="background:#e0f2fe;color:#0369a1">NOS EXPERTISES</span>
      <h2 class="fw-bold display-6">Des solutions clés en main pour vos infrastructures</h2>
      <p class="text-muted mx-auto" style="max-width:620px">De l'installation initiale à la maintenance préventive, chaque intervention est suivie et documentée dans notre ERP Odoo 19.</p>
    </div>
    <div class="row g-4">
      <div class="col-md-4"><div class="aya-card">
        <div class="aya-ico" style="background:#e0f2fe;color:#0284c7"><i class="fa fa-shield"/></div>
        <h4 class="fw-bold mb-2">Maintenance Préventive</h4>
        <p class="text-muted mb-3">Contrats Standard et Premium 24/7 avec visites planifiées pour éliminer les arrêts imprévus de vos systèmes CVC et électriques.</p>
        <span class="fw-semibold" style="color:#0284c7">Contrats dès 3 000 MAD / an</span>
      </div></div>
      <div class="col-md-4"><div class="aya-card">
        <div class="aya-ico" style="background:#ede9fe;color:#6d28d9"><i class="fa fa-wrench"/></div>
        <h4 class="fw-bold mb-2">Dépannage &amp; Interventions</h4>
        <p class="text-muted mb-3">Techniciens certifiés, gestion des priorités urgentes, suivi des échéances et rapport technique complet à chaque clôture.</p>
        <span class="fw-semibold" style="color:#6d28d9">Suivi ticket en temps réel</span>
      </div></div>
      <div class="col-md-4"><div class="aya-card">
        <div class="aya-ico" style="background:#d1fae5;color:#059669"><i class="fa fa-cubes"/></div>
        <h4 class="fw-bold mb-2">Équipements &amp; Pièces</h4>
        <p class="text-muted mb-3">Fourniture de climatiseurs industriels, onduleurs Rack et kits de maintenance certifiés avec gestion intelligente des stocks.</p>
        <span class="fw-semibold" style="color:#059669">Stock surveillé &amp; réactif</span>
      </div></div>
    </div>
  </div>
</section>

<section class="py-5 bg-white">
  <div class="container py-3">
    <div class="text-center mb-4">
      <h3 class="fw-bold">Ils font confiance à Aya Services</h3>
      <p class="text-muted">Secteur médical, logistique IT et gestion immobilière dans la région Rabat-Salé-Kénitra</p>
    </div>
    <div class="row g-3 text-center">
      <div class="col-md-4"><div class="p-4 rounded-4 border" style="background:#f8fafc"><div class="fw-bold fs-5">Clinique Al Amal Rabat</div><small class="text-muted">Contrat Premium 24/7 • CVC Bloc Opératoire</small></div></div>
      <div class="col-md-4"><div class="p-4 rounded-4 border" style="background:#f8fafc"><div class="fw-bold fs-5">Rabat Tech Logistics</div><small class="text-muted">Contrat Standard • Serveurs &amp; Onduleurs</small></div></div>
      <div class="col-md-4"><div class="p-4 rounded-4 border" style="background:#f8fafc"><div class="fw-bold fs-5">Résidence Les Jardins Tamesna</div><small class="text-muted">Audit Technique &amp; Équipements Collectifs</small></div></div>
    </div>
  </div>
</section>

<section class="py-5" style="background:#f8fafc">
  <div class="container pb-4">
    <div class="aya-cta text-center shadow-lg">
      <h2 class="fw-bold display-6 mb-3">Besoin d'un contrat de maintenance ou d'une intervention ?</h2>
      <p class="mb-4 mx-auto" style="color:#dbeafe;max-width:600px">Contactez l'équipe Aya Services à Tamesna / Rabat. Réponse rapide et diagnostic personnalisé pour votre parc technique.</p>
      <a href="/contactus" class="btn btn-light btn-lg fw-bold px-4 py-3 rounded-3" style="color:#0f172a">Contactez Aya Services</a>
    </div>
  </div>
</section>
"""

html_arch = f"""<t name="Accueil" t-name="{view_key}">
  <t t-call="website.layout">
    <div id="wrap" class="oe_structure aya-home">
      {part_css}
      {part_hero}
      {part_body}
    </div>
  </t>
</t>"""

views = env['ir.ui.view'].search([('key', '=', view_key), ('type', '=', 'qweb')])
for v in views:
    v.write({'arch_db': html_arch})
    for child in v.inherit_children_ids.filtered(lambda c: c.active and 'theme' in (c.key or '').lower()):
        child.active = False

env.cr.commit()
print("=== SUCCES : Design WOW Aya Services injecte dans", len(views), "vue(s) ! ===")
