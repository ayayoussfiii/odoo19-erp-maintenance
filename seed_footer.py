# -*- coding: utf-8 -*-

# 1. Mettre a jour la societe et le site (corrige "Copyright © Company name")
company = env['res.company'].search([], limit=1)
if company:
    ma = env['res.country'].search([('code', '=', 'MA')], limit=1)
    vals = {
        'name': 'Aya Services',
        'email': 'contact@ayaservices.ma',
        'phone': '+212 5 37 40 12 34',
        'street': "Avenue Mohammed VI, Centre d'Affaires",
        'city': 'Tamesna - Rabat',
        'website': 'https://ayaservices.ma',
    }
    if ma:
        vals['country_id'] = ma.id
    company.write(vals)

for w in env['website'].search([]):
    w.write({'name': 'Aya Services'})

# 2. Injecter le footer personnalise Aya Services
FOOTER_ARCH = r"""<data>
  <xpath expr="//div[@id='footer']" position="replace">
    <div id="footer" class="oe_structure oe_structure_solo" t-ignore="true" t-if="not no_footer">
      <style>
        footer#bottom, #bottom.o_footer {
          background-color: #090f1e !important;
          color: #cbd5e1 !important;
          border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
        }
        footer#bottom .o_footer_copyright {
          background-color: #060a14 !important;
          color: #94a3b8 !important;
          border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
          padding: 18px 0 !important;
          font-size: 13px !important;
        }
        footer#bottom .o_footer_copyright a {
          color: #38bdf8 !important;
          text-decoration: none !important;
        }
        footer#bottom .o_brand_promotion {
          display: none !important;
        }
        .aya-footer {
          font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          padding: 64px 0 48px;
          background: radial-gradient(circle at 90% 10%, rgba(37, 99, 235, 0.16), transparent 40%), #090f1e;
          color: #cbd5e1;
        }
        .aya-footer-container {
          max-width: 1180px;
          margin: 0 auto;
          padding: 0 24px;
        }
        .aya-footer-grid {
          display: grid;
          grid-template-columns: 1.5fr 1fr 1.1fr 1.3fr;
          gap: 40px;
        }
        .aya-footer-brand {
          display: inline-flex;
          align-items: center;
          gap: 10px;
          font-size: 20px;
          font-weight: 800;
          color: #ffffff;
          letter-spacing: -0.02em;
          margin-bottom: 16px;
        }
        .aya-footer-logo-dot {
          width: 12px;
          height: 12px;
          border-radius: 4px;
          background: linear-gradient(135deg, #38bdf8, #2563eb);
          display: inline-block;
        }
        .aya-footer-desc {
          font-size: 14px;
          line-height: 1.65;
          color: #94a3b8;
          margin: 0 0 20px;
          max-width: 320px;
        }
        .aya-footer-pill {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          font-size: 12px;
          font-weight: 600;
          color: #38bdf8;
          background: rgba(56, 189, 248, 0.1);
          border: 1px solid rgba(56, 189, 248, 0.22);
          padding: 6px 12px;
          border-radius: 999px;
        }
        .aya-footer-title {
          font-size: 13px;
          font-weight: 700;
          text-transform: uppercase;
          letter-spacing: 0.08em;
          color: #ffffff;
          margin: 0 0 18px;
        }
        .aya-footer-list {
          list-style: none;
          padding: 0;
          margin: 0;
        }
        .aya-footer-list li {
          margin-bottom: 11px;
          font-size: 14px;
          color: #94a3b8;
        }
        .aya-footer-list a {
          color: #cbd5e1 !important;
          text-decoration: none !important;
          transition: color 0.18s ease;
        }
        .aya-footer-list a:hover {
          color: #38bdf8 !important;
        }
        .aya-contact-row {
          display: flex;
          align-items: flex-start;
          gap: 10px;
          margin-bottom: 12px;
          font-size: 14px;
          color: #cbd5e1;
          line-height: 1.5;
        }
        .aya-contact-icon {
          color: #38bdf8;
          font-weight: 700;
          min-width: 16px;
        }
        .aya-footer-cta {
          display: inline-block;
          margin-top: 8px;
          background: linear-gradient(135deg, #2563eb, #0ea5e9);
          color: #ffffff !important;
          text-decoration: none !important;
          font-size: 13px;
          font-weight: 700;
          padding: 10px 18px;
          border-radius: 10px;
        }
        @media (max-width: 960px) {
          .aya-footer-grid {
            grid-template-columns: 1fr 1fr;
            gap: 30px;
          }
        }
        @media (max-width: 600px) {
          .aya-footer-grid {
            grid-template-columns: 1fr;
          }
        }
      </style>

      <div class="aya-footer">
        <div class="aya-footer-container">
          <div class="aya-footer-grid">
            <div>
              <div class="aya-footer-brand">
                <span class="aya-footer-logo-dot"/>
                <span>Aya Services</span>
              </div>
              <p class="aya-footer-desc">
                Partenaire Facility Management, nettoyage professionnel et maintenance technique multi-sites à Tamesna, Rabat, Témara et Skhirat.
              </p>
              <span class="aya-footer-pill">&#9679; Portail connecté ERP Odoo 19</span>
            </div>

            <div>
              <h5 class="aya-footer-title">Navigation</h5>
              <ul class="aya-footer-list">
                <li><a href="/">Accueil</a></li>
                <li><a href="/#services">Nos expertises</a></li>
                <li><a href="/contactus">Demander un devis</a></li>
                <li><a href="/web/login">Accès ERP / Portail</a></li>
              </ul>
            </div>

            <div>
              <h5 class="aya-footer-title">Nos Pôles</h5>
              <ul class="aya-footer-list">
                <li><a href="/contactus">Nettoyage Professionnel</a></li>
                <li><a href="/contactus">Maintenance CVC &amp; Technique</a></li>
                <li><a href="/contactus">Aménagement &amp; Projets</a></li>
                <li><a href="/contactus">Contrats SLA &amp; Astreinte 24/7</a></li>
              </ul>
            </div>

            <div>
              <h5 class="aya-footer-title">Contact</h5>
              <div class="aya-contact-row">
                <span class="aya-contact-icon">&#9673;</span>
                <span>Avenue Mohammed VI, Tamesna &amp; Rabat, Maroc</span>
              </div>
              <div class="aya-contact-row">
                <span class="aya-contact-icon">&#9993;</span>
                <a href="mailto:contact@ayaservices.ma" style="color:#cbd5e1;text-decoration:none;">contact@ayaservices.ma</a>
              </div>
              <div class="aya-contact-row">
                <span class="aya-contact-icon">&#9742;</span>
                <span>+212 5 37 40 12 34 (Astreinte 24/7)</span>
              </div>
              <a href="/contactus" class="aya-footer-cta">Obtenir un devis &#8594;</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </xpath>
</data>"""

layout = env.ref('website.layout')
View = env['ir.ui.view'].with_context(active_test=False)
view = View.search([('key', '=', 'aya_services.custom_footer')], limit=1)

if view:
    view.write({
        'name': 'Aya Services Custom Footer',
        'inherit_id': layout.id,
        'arch_db': FOOTER_ARCH,
        'priority': 999,
        'active': True,
    })
else:
    view = View.create({
        'name': 'Aya Services Custom Footer',
        'key': 'aya_services.custom_footer',
        'type': 'qweb',
        'mode': 'extension',
        'inherit_id': layout.id,
        'arch_db': FOOTER_ARCH,
        'priority': 999,
        'active': True,
    })

env.cr.commit()
print("FOOTER_OK - Vue ID:", view.id, "- Societe:", company.name if company else "N/A")