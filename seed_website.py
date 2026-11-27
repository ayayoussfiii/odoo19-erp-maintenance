# -*- coding: utf-8 -*-

HTML_ARCH = r"""<t name="Home" t-name="website.homepage">
  <t t-call="website.layout">
    <t t-set="pageName" t-value="'homepage'"/>
    <div id="wrap" class="oe_structure oe_empty">
      <style>
        .aya-page {
          font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          color: #0f172a;
          background-color: #f8fafc;
          overflow-x: hidden;
        }
        .aya-container {
          max-width: 1180px;
          margin: 0 auto;
          padding: 0 24px;
        }
        .aya-hero {
          position: relative;
          background: radial-gradient(circle at 85% 20%, rgba(56, 189, 248, 0.22), transparent 42%),
                      radial-gradient(circle at 15% 80%, rgba(37, 99, 235, 0.28), transparent 45%),
                      linear-gradient(135deg, #090f1e 0%, #0f1f44 55%, #172d66 100%);
          color: #ffffff;
          padding: 88px 0 124px;
        }
        .aya-hero-grid {
          display: grid;
          grid-template-columns: 1.2fr 0.85fr;
          gap: 48px;
          align-items: center;
        }
        .aya-badge {
          display: inline-flex;
          align-items: center;
          gap: 10px;
          background: rgba(255, 255, 255, 0.08);
          border: 1px solid rgba(255, 255, 255, 0.16);
          color: #e0f2fe;
          padding: 8px 16px;
          border-radius: 999px;
          font-size: 13px;
          font-weight: 600;
          letter-spacing: 0.02em;
          margin-bottom: 24px;
        }
        .aya-dot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: #10b981;
          box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.25);
        }
        .aya-hero h1 {
          font-size: 48px;
          line-height: 1.12;
          font-weight: 800;
          letter-spacing: -0.03em;
          margin: 0 0 20px;
          color: #ffffff;
        }
        .aya-gradient-text {
          background: linear-gradient(90deg, #38bdf8, #818cf8);
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
        }
        .aya-hero-sub {
          font-size: 18px;
          line-height: 1.65;
          color: #cbd5e1;
          margin: 0 0 34px;
          max-width: 580px;
        }
        .aya-actions {
          display: flex;
          flex-wrap: wrap;
          gap: 14px;
          margin-bottom: 34px;
        }
        .aya-btn-primary {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          background: linear-gradient(135deg, #2563eb 0%, #0ea5e9 100%);
          color: #ffffff !important;
          text-decoration: none !important;
          font-weight: 700;
          font-size: 15px;
          padding: 15px 28px;
          border-radius: 12px;
          box-shadow: 0 12px 28px rgba(37, 99, 235, 0.38);
          transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .aya-btn-primary:hover {
          transform: translateY(-2px);
          box-shadow: 0 16px 34px rgba(14, 165, 233, 0.45);
        }
        .aya-btn-secondary {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          background: rgba(255, 255, 255, 0.08);
          border: 1px solid rgba(255, 255, 255, 0.22);
          color: #ffffff !important;
          text-decoration: none !important;
          font-weight: 600;
          font-size: 15px;
          padding: 15px 26px;
          border-radius: 12px;
          transition: background 0.2s ease;
        }
        .aya-btn-secondary:hover {
          background: rgba(255, 255, 255, 0.16);
        }
        .aya-trust-row {
          display: flex;
          flex-wrap: wrap;
          gap: 22px;
          font-size: 13px;
          color: #94a3b8;
        }
        .aya-trust-item {
          display: inline-flex;
          align-items: center;
          gap: 7px;
        }
        .aya-glass-card {
          background: rgba(255, 255, 255, 0.07);
          border: 1px solid rgba(255, 255, 255, 0.16);
          border-radius: 24px;
          padding: 28px;
          backdrop-filter: blur(14px);
          box-shadow: 0 24px 60px rgba(2, 6, 23, 0.45);
        }
        .aya-glass-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding-bottom: 18px;
          margin-bottom: 20px;
          border-bottom: 1px solid rgba(255, 255, 255, 0.12);
        }
        .aya-glass-title {
          font-size: 14px;
          font-weight: 700;
          color: #f8fafc;
        }
        .aya-live-pill {
          font-size: 11px;
          font-weight: 700;
          text-transform: uppercase;
          letter-spacing: 0.06em;
          color: #34d399;
          background: rgba(16, 185, 129, 0.15);
          padding: 4px 10px;
          border-radius: 999px;
        }
        .aya-kpi-row {
          margin-bottom: 18px;
        }
        .aya-kpi-label {
          display: flex;
          justify-content: space-between;
          font-size: 13px;
          color: #cbd5e1;
          margin-bottom: 8px;
        }
        .aya-kpi-val {
          font-weight: 700;
          color: #ffffff;
        }
        .aya-bar-bg {
          height: 8px;
          border-radius: 999px;
          background: rgba(255, 255, 255, 0.12);
          overflow: hidden;
        }
        .aya-bar-fill {
          height: 100%;
          border-radius: 999px;
          background: linear-gradient(90deg, #38bdf8, #3b82f6);
        }
        .aya-bar-green {
          background: linear-gradient(90deg, #10b981, #34d399);
        }
        .aya-mini-grid {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 12px;
          margin-top: 22px;
        }
        .aya-mini-box {
          background: rgba(15, 23, 42, 0.55);
          border: 1px solid rgba(255, 255, 255, 0.1);
          border-radius: 14px;
          padding: 14px;
        }
        .aya-mini-num {
          font-size: 22px;
          font-weight: 800;
          color: #ffffff;
        }
        .aya-mini-txt {
          font-size: 12px;
          color: #94a3b8;
          margin-top: 2px;
        }
        .aya-stats-wrap {
          margin-top: -54px;
          position: relative;
          z-index: 5;
        }
        .aya-stats-bar {
          background: #ffffff;
          border-radius: 20px;
          box-shadow: 0 20px 50px rgba(15, 23, 42, 0.08);
          border: 1px solid #e2e8f0;
          display: grid;
          grid-template-columns: repeat(4, 1fr);
          padding: 28px 16px;
          text-align: center;
        }
        .aya-stat-item {
          padding: 6px 14px;
          border-right: 1px solid #e2e8f0;
        }
        .aya-stat-item:last-child {
          border-right: none;
        }
        .aya-stat-num {
          font-size: 32px;
          font-weight: 800;
          color: #1d4ed8;
          letter-spacing: -0.02em;
        }
        .aya-stat-desc {
          font-size: 13px;
          font-weight: 600;
          color: #64748b;
          margin-top: 4px;
        }
        .aya-section {
          padding: 84px 0;
        }
        .aya-section-white {
          background: #ffffff;
        }
        .aya-sec-head {
          text-align: center;
          max-width: 680px;
          margin: 0 auto 54px;
        }
        .aya-eyebrow {
          display: inline-block;
          font-size: 12px;
          font-weight: 800;
          text-transform: uppercase;
          letter-spacing: 0.12em;
          color: #2563eb;
          background: #eff6ff;
          padding: 6px 14px;
          border-radius: 999px;
          margin-bottom: 14px;
        }
        .aya-sec-head h2 {
          font-size: 36px;
          font-weight: 800;
          letter-spacing: -0.025em;
          color: #0f172a;
          margin: 0 0 14px;
        }
        .aya-sec-head p {
          font-size: 16px;
          color: #64748b;
          line-height: 1.6;
          margin: 0;
        }
        .aya-cards-3 {
          display: grid;
          grid-template-columns: repeat(3, 1fr);
          gap: 28px;
        }
        .aya-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 22px;
          padding: 34px 28px;
          box-shadow: 0 10px 30px rgba(15, 23, 42, 0.04);
          transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
          display: flex;
          flex-direction: column;
        }
        .aya-card:hover {
          transform: translateY(-6px);
          box-shadow: 0 22px 44px rgba(15, 23, 42, 0.09);
          border-color: #93c5fd;
        }
        .aya-icon-box {
          width: 56px;
          height: 56px;
          border-radius: 16px;
          display: flex;
          align-items: center;
          justify-content: center;
          margin-bottom: 22px;
        }
        .aya-icon-blue { background: #eff6ff; color: #2563eb; }
        .aya-icon-cyan { background: #ecfeff; color: #0891b2; }
        .aya-icon-indigo { background: #eef2ff; color: #4f46e5; }
        .aya-card h3 {
          font-size: 21px;
          font-weight: 700;
          color: #0f172a;
          margin: 0 0 12px;
        }
        .aya-card p {
          font-size: 15px;
          line-height: 1.6;
          color: #475569;
          margin: 0 0 20px;
        }
        .aya-check-list {
          list-style: none;
          padding: 0;
          margin: 0 0 26px;
          flex-grow: 1;
        }
        .aya-check-list li {
          font-size: 14px;
          color: #334155;
          padding: 6px 0;
          display: flex;
          align-items: center;
          gap: 10px;
        }
        .aya-check-mark {
          color: #10b981;
          font-weight: 800;
        }
        .aya-card-link {
          font-size: 14px;
          font-weight: 700;
          color: #2563eb !important;
          text-decoration: none !important;
          display: inline-flex;
          align-items: center;
          gap: 6px;
        }
        .aya-card-link:hover {
          color: #1d4ed8 !important;
        }
        .aya-steps-4 {
          display: grid;
          grid-template-columns: repeat(4, 1fr);
          gap: 22px;
        }
        .aya-step-box {
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 26px 22px;
        }
        .aya-step-num {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          width: 36px;
          height: 36px;
          border-radius: 10px;
          background: #0f172a;
          color: #ffffff;
          font-weight: 800;
          font-size: 14px;
          margin-bottom: 16px;
        }
        .aya-step-box h4 {
          font-size: 17px;
          font-weight: 700;
          color: #0f172a;
          margin: 0 0 8px;
        }
        .aya-step-box p {
          font-size: 14px;
          line-height: 1.55;
          color: #64748b;
          margin: 0;
        }
        .aya-testi-grid {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 28px;
        }
        .aya-testi-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 20px;
          padding: 30px;
          box-shadow: 0 10px 26px rgba(15, 23, 42, 0.04);
        }
        .aya-stars {
          color: #f59e0b;
          font-size: 16px;
          letter-spacing: 2px;
          margin-bottom: 14px;
        }
        .aya-quote {
          font-size: 15px;
          line-height: 1.65;
          color: #334155;
          margin: 0 0 20px;
        }
        .aya-author {
          font-size: 14px;
          font-weight: 700;
          color: #0f172a;
        }
        .aya-role {
          font-size: 13px;
          color: #64748b;
        }
        .aya-cta-banner {
          background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
          border-radius: 28px;
          padding: 58px 48px;
          color: #ffffff;
          display: flex;
          justify-content: space-between;
          align-items: center;
          gap: 32px;
          box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22);
        }
        .aya-cta-banner h2 {
          font-size: 32px;
          font-weight: 800;
          margin: 0 0 12px;
          color: #ffffff;
        }
        .aya-cta-banner p {
          font-size: 16px;
          color: #cbd5e1;
          margin: 0;
          max-width: 580px;
        }
        @media (max-width: 960px) {
          .aya-hero-grid, .aya-cards-3, .aya-steps-4, .aya-testi-grid {
            grid-template-columns: 1fr;
          }
          .aya-stats-bar {
            grid-template-columns: 1fr 1fr;
            gap: 16px;
          }
          .aya-stat-item {
            border-right: none;
          }
          .aya-cta-banner {
            flex-direction: column;
            text-align: center;
            padding: 40px 26px;
          }
          .aya-hero h1 {
            font-size: 34px;
          }
        }
      </style>

      <div class="aya-page">
        <section class="aya-hero">
          <div class="aya-container">
            <div class="aya-hero-grid">
              <div>
                <div class="aya-badge">
                  <span class="aya-dot"/>
                  <span>Facility Management &amp; Maintenance · Tamesna &amp; Rabat</span>
                </div>
                <h1>Pilotez vos locaux avec une <span class="aya-gradient-text">exigence industrielle</span></h1>
                <p class="aya-hero-sub">
                  Aya Services accompagne les entreprises, hôtels, cliniques et bureaux au Maroc avec des contrats sur mesure en nettoyage professionnel, maintenance CVC &amp; technique, et aménagement clé en main.
                </p>
                <div class="aya-actions">
                  <a href="/contactus" class="aya-btn-primary">Demander un devis gratuit &#8594;</a>
                  <a href="#services" class="aya-btn-secondary">Découvrir nos pôles</a>
                </div>
                <div class="aya-trust-row">
                  <span class="aya-trust-item">&#10003; Réponse commerciale sous 24h</span>
                  <span class="aya-trust-item">&#10003; Astreinte urgente 24h/24</span>
                  <span class="aya-trust-item">&#10003; Suivi digitalisé via ERP Odoo</span>
                </div>
              </div>

              <div class="aya-glass-card">
                <div class="aya-glass-header">
                  <span class="aya-glass-title">Pilotage Opérationnel ERP</span>
                  <span class="aya-live-pill">SLA Actif</span>
                </div>
                <div class="aya-kpi-row">
                  <div class="aya-kpi-label">
                    <span>Respect des délais SLA</span>
                    <span class="aya-kpi-val">98,7%</span>
                  </div>
                  <div class="aya-bar-bg">
                    <div class="aya-bar-fill aya-bar-green" style="width: 98%;"/>
                  </div>
                </div>
                <div class="aya-kpi-row">
                  <div class="aya-kpi-label">
                    <span>Maintenance préventive planifiée</span>
                    <span class="aya-kpi-val">94,2%</span>
                  </div>
                  <div class="aya-bar-bg">
                    <div class="aya-bar-fill" style="width: 94%;"/>
                  </div>
                </div>
                <div class="aya-mini-grid">
                  <div class="aya-mini-box">
                    <div class="aya-mini-num">1h 45</div>
                    <div class="aya-mini-txt">Délai moyen urgence</div>
                  </div>
                  <div class="aya-mini-box">
                    <div class="aya-mini-num">100%</div>
                    <div class="aya-mini-txt">Traçabilité CRM &amp; Stock</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <div class="aya-container aya-stats-wrap">
          <div class="aya-stats-bar">
            <div class="aya-stat-item">
              <div class="aya-stat-num">120+</div>
              <div class="aya-stat-desc">Sites &amp; entreprises gérés</div>
            </div>
            <div class="aya-stat-item">
              <div class="aya-stat-num">24/7</div>
              <div class="aya-stat-desc">Astreinte technique continue</div>
            </div>
            <div class="aya-stat-item">
              <div class="aya-stat-num">98,7%</div>
              <div class="aya-stat-desc">Taux de satisfaction client</div>
            </div>
            <div class="aya-stat-item">
              <div class="aya-stat-num">ISO</div>
              <div class="aya-stat-desc">Standards qualité &amp; HSE</div>
            </div>
          </div>
        </div>

        <section id="services" class="aya-section">
          <div class="aya-container">
            <div class="aya-sec-head">
              <span class="aya-eyebrow">Nos Expertises</span>
              <h2>Trois pôles complémentaires, un seul interlocuteur</h2>
              <p>Des équipes qualifiées et un suivi rigoureux des contrats, des pièces de rechange et des interventions terrain.</p>
            </div>

            <div class="aya-cards-3">
              <div class="aya-card">
                <div class="aya-icon-box aya-icon-blue">
                  <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 2l2.4 7.4L22 12l-7.6 2.6L12 22l-2.4-7.4L2 12l7.6-2.6z"/>
                  </svg>
                </div>
                <h3>Nettoyage Professionnel</h3>
                <p>Entretien quotidien et remise en état de vos espaces tertiaires, médicaux et hôteliers selon des protocoles certifiés.</p>
                <ul class="aya-check-list">
                  <li><span class="aya-check-mark">&#10003;</span> Bureaux, sièges sociaux &amp; copropriétés</li>
                  <li><span class="aya-check-mark">&#10003;</span> Bio-nettoyage &amp; désinfection certifiée</li>
                  <li><span class="aya-check-mark">&#10003;</span> Produits écolabellisés &amp; contrôle qualité</li>
                </ul>
                <a href="/contactus" class="aya-card-link">Demander un devis &#8594;</a>
              </div>

              <div class="aya-card">
                <div class="aya-icon-box aya-icon-cyan">
                  <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>
                  </svg>
                </div>
                <h3>Maintenance Technique</h3>
                <p>Maintenance préventive et dépannage rapide de vos équipements techniques pour garantir la continuité d'activité.</p>
                <ul class="aya-check-list">
                  <li><span class="aya-check-mark">&#10003;</span> Climatisation, ventilation &amp; chauffage (CVC)</li>
                  <li><span class="aya-check-mark">&#10003;</span> Électricité industrielle, plomberie &amp; groupes</li>
                  <li><span class="aya-check-mark">&#10003;</span> Gestion de stock pièces &amp; contrats SLA</li>
                </ul>
                <a href="/contactus" class="aya-card-link">Planifier un audit &#8594;</a>
              </div>

              <div class="aya-card">
                <div class="aya-icon-box aya-icon-indigo">
                  <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="3" width="18" height="18" rx="2"/>
                    <path d="M3 9h18"/>
                    <path d="M9 21V9"/>
                  </svg>
                </div>
                <h3>Aménagement &amp; Projets</h3>
                <p>Transformation, rénovation et optimisation de vos espaces de travail avec pilotage budgétaire et délais maîtrisés.</p>
                <ul class="aya-check-list">
                  <li><span class="aya-check-mark">&#10003;</span> Cloisonnement, faux-plafonds &amp; éclairage LED</li>
                  <li><span class="aya-check-mark">&#10003;</span> Peinture technique, revêtements &amp; menuiserie</li>
                  <li><span class="aya-check-mark">&#10003;</span> Coordination chantier clé en main</li>
                </ul>
                <a href="/contactus" class="aya-card-link">Parler de votre projet &#8594;</a>
              </div>
            </div>
          </div>
        </section>

        <section class="aya-section aya-section-white">
          <div class="aya-container">
            <div class="aya-sec-head">
              <span class="aya-eyebrow">Workflow Digitalisé</span>
              <h2>De votre demande en ligne au suivi d'intervention</h2>
              <p>Notre portail web est directement connecté à notre ERP Odoo 19 pour une réactivité commerciale et technique sans friction.</p>
            </div>
            <div class="aya-steps-4">
              <div class="aya-step-box">
                <div class="aya-step-num">01</div>
                <h4>Demande en ligne</h4>
                <p>Vous détaillez votre besoin via notre formulaire sécurisé en moins de 2 minutes.</p>
              </div>
              <div class="aya-step-box">
                <div class="aya-step-num">02</div>
                <h4>Qualification CRM</h4>
                <p>Votre dossier est créé instantanément dans notre pipeline et pris en charge sous 24h.</p>
              </div>
              <div class="aya-step-box">
                <div class="aya-step-num">03</div>
                <h4>Devis &amp; Contrat SLA</h4>
                <p>Chiffrage transparent, planning préventif et engagement contractuel de délais.</p>
              </div>
              <div class="aya-step-box">
                <div class="aya-step-num">04</div>
                <h4>Suivi &amp; Reporting</h4>
                <p>Interventions tracées, pièces gérées en stock et facturation mensuelle automatisée.</p>
              </div>
            </div>
          </div>
        </section>

        <section class="aya-section">
          <div class="aya-container">
            <div class="aya-sec-head">
              <span class="aya-eyebrow">Ils nous font confiance</span>
              <h2>La satisfaction terrain au cœur de Rabat &amp; Tamesna</h2>
            </div>
            <div class="aya-testi-grid">
              <div class="aya-testi-card">
                <div class="aya-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
                <p class="aya-quote">« Depuis que nous avons confié la maintenance CVC et le nettoyage de notre siège à Aya Services, nos délais d'intervention ont été divisés par deux avec un reporting mensuel irréprochable. »</p>
                <div class="aya-author">Karim B.</div>
                <div class="aya-role">Directeur des Moyens Généraux · Groupe Tertiaire Rabat</div>
              </div>
              <div class="aya-testi-card">
                <div class="aya-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
                <p class="aya-quote">« Équipe réactive 24/7, techniciens qualifiés et transparence totale sur les devis et les pièces remplacées. Un vrai partenaire fiable pour l'exploitation de notre établissement. »</p>
                <div class="aya-author">Salma E.</div>
                <div class="aya-role">Responsable Exploitation · Résidence Hôtelière Tamesna</div>
              </div>
            </div>
          </div>
        </section>

        <section class="aya-section" style="padding-top: 10px;">
          <div class="aya-container">
            <div class="aya-cta-banner">
              <div>
                <h2>Besoin d'un contrat de maintenance ou d'un devis rapide ?</h2>
                <p>Nos équipes interviennent à Tamesna, Rabat, Témara et Skhirat. Recevez une proposition détaillée sous 24 heures ouvrées.</p>
              </div>
              <div>
                <a href="/contactus" class="aya-btn-primary">Obtenir mon devis gratuit &#8594;</a>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </t>
</t>"""

views = env['ir.ui.view'].search([('key', '=', 'website.homepage')])
if not views:
    raise ValueError("Vue website.homepage introuvable.")

for v in views:
    v.write({'arch_db': HTML_ARCH})

env.cr.commit()
print("DESIGN_V2_OK - Vues mises a jour:", views.ids)