# -*- coding: utf-8 -*-
from datetime import timedelta
from odoo import fields

today = fields.Date.context_today(env.user)
now = fields.Datetime.now()

# 1. Societe Aya Services + Devise MAD
company = env.company
morocco = env['res.country'].search([('code', '=', 'MA')], limit=1)
mad = env['res.currency'].with_context(active_test=False).search([('name', '=', 'MAD')], limit=1)
if mad and not mad.active:
    mad.active = True

company.write({
    'name': 'Aya Services', 'street': 'Avenue Mohammed VI', 'city': 'Tamesna',
    'country_id': morocco.id if morocco else False,
    'phone': '+212 5 37 00 00 00', 'email': 'contact@ayaservices.ma', 'website': 'https://ayaservices.ma',
})
if mad and company.currency_id != mad:
    try:
        company.currency_id = mad.id
    except Exception as e:
        print("Note devise :", e)

# 2. Technicien : Karim Benali
tech = env['res.users'].search([('login', '=', 'karim@ayaservices.ma')], limit=1)
if not tech:
    tech = env['res.users'].create({
        'name': 'Karim Benali', 'login': 'karim@ayaservices.ma', 'email': 'karim@ayaservices.ma',
    })

# 3. Contacts (3 clients + 2 fournisseurs)
def get_or_create_partner(name, vals):
    partner = env['res.partner'].search([('name', '=', name)], limit=1)
    if not partner:
        vals['name'] = name
        partner = env['res.partner'].create(vals)
    else:
        partner.write(vals)
    return partner

c_clinique = get_or_create_partner('Clinique Al Amal Rabat', {
    'is_company': True, 'city': 'Rabat', 'country_id': morocco.id if morocco else False,
    'email': 'contact@clinique-alamal.ma', 'phone': '+212 5 37 11 22 33',
    'customer_rank': 1, 'is_maintenance_client': True, 'maintenance_contract_level': 'premium',
})
c_logistics = get_or_create_partner('Rabat Tech Logistics', {
    'is_company': True, 'city': 'Rabat', 'country_id': morocco.id if morocco else False,
    'email': 'it@rabattech.ma', 'phone': '+212 5 37 44 55 66',
    'customer_rank': 1, 'is_maintenance_client': True, 'maintenance_contract_level': 'standard',
})
c_residence = get_or_create_partner('Résidence Les Jardins Tamesna', {
    'is_company': True, 'city': 'Tamesna', 'country_id': morocco.id if morocco else False,
    'email': 'syndic@jardins-tamesna.ma', 'phone': '+212 5 37 77 88 99',
    'customer_rank': 1, 'is_maintenance_client': False, 'maintenance_contract_level': 'none',
})
f_maghreb = get_or_create_partner('Maghreb Équipements Pro', {
    'is_company': True, 'city': 'Casablanca', 'country_id': morocco.id if morocco else False,
    'email': 'ventes@maghreb-equip.ma', 'phone': '+212 5 22 10 20 30', 'supplier_rank': 1,
})
f_atlas = get_or_create_partner('Atlas Pièces & Composants', {
    'is_company': True, 'city': 'Tanger', 'country_id': morocco.id if morocco else False,
    'email': 'commandes@atlas-pieces.ma', 'phone': '+212 5 39 30 40 50', 'supplier_rank': 1,
})

# 4. Produits, Services & Stock initial
ProductTpl = env['product.template']
has_storable = 'is_storable' in ProductTpl._fields

def get_or_create_product(name, default_code, list_price, standard_price, storable=True):
    tmpl = ProductTpl.search([('name', '=', name)], limit=1)
    if not tmpl:
        vals = {
            'name': name, 'default_code': default_code,
            'list_price': list_price, 'standard_price': standard_price,
            'type': 'consu' if (storable and has_storable) else ('product' if storable else 'service'),
        }
        if storable and has_storable:
            vals['is_storable'] = True
        tmpl = ProductTpl.create(vals)
    return tmpl.product_variant_id

p_clim = get_or_create_product('Climatiseur Industriel Split 24K', 'AYA-EQ-001', 9500.0, 6800.0, True)
p_kit = get_or_create_product('Kit Maintenance Filtres & Capteurs', 'AYA-PC-002', 650.0, 380.0, True)
p_onduleur = get_or_create_product('Onduleur Rack 3000VA Pro', 'AYA-EQ-003', 4200.0, 2900.0, True)
p_contrat = get_or_create_product('Contrat Maintenance Préventive Annuel', 'AYA-SV-001', 3000.0, 0.0, False)
p_diag = get_or_create_product('Diagnostic & Audit Technique', 'AYA-SV-002', 1200.0, 0.0, False)

warehouse = env['stock.warehouse'].search([('company_id', '=', company.id)], limit=1)
if warehouse:
    stock_loc = warehouse.lot_stock_id
    for prod, qty in [(p_clim, 12.0), (p_onduleur, 8.0), (p_kit, 3.0)]:
        quant = env['stock.quant'].with_context(inventory_mode=True).create({
            'product_id': prod.id, 'location_id': stock_loc.id, 'inventory_quantity': qty,
        })
        quant.action_apply_inventory()

# 5. Equipements & 6. Interventions
def get_or_create_eq(name, partner, product):
    eq = env['erp.equipment'].search([('name', '=', name)], limit=1)
    if not eq:
        eq = env['erp.equipment'].create({
            'name': name, 'partner_id': partner.id, 'product_id': product.id,
            'install_date': today - timedelta(days=90),
        })
    return eq

eq_cvc = get_or_create_eq('Système CVC Bloc Opératoire', c_clinique, p_clim)
eq_srv = get_or_create_eq('Serveur Stockage Entrepôt', c_logistics, p_onduleur)

if not env['erp.maintenance.request'].search([('title', '=', 'Révision annuelle CVC')], limit=1):
    r1 = env['erp.maintenance.request'].create({
        'title': 'Révision annuelle CVC', 'equipment_id': eq_cvc.id, 'technician_id': tech.id,
        'priority': '2', 'date_request': today - timedelta(days=3), 'date_deadline': today,
        'estimated_cost': 2500.0,
        'description': 'Contrôle pression gaz, nettoyage filtres et vérification compresseur.',
        'resolution_notes': 'Filtres remplacés, pression nominale vérifiée, système opérationnel.',
    })
    r1.action_start()
    r1.date_end = today
    r1.action_done()

if not env['erp.maintenance.request'].search([('title', '=', 'Surchauffe ventilateur serveur')], limit=1):
    r2 = env['erp.maintenance.request'].create({
        'title': 'Surchauffe ventilateur serveur', 'equipment_id': eq_srv.id, 'technician_id': tech.id,
        'priority': '3', 'date_request': today - timedelta(days=4), 'date_deadline': today - timedelta(days=1),
        'estimated_cost': 1200.0, 'description': 'Alerte température baie serveur entrepôt.',
    })
    r2.action_start()

if not env['erp.maintenance.request'].search([('title', '=', 'Contrôle électrique préventif')], limit=1):
    env['erp.maintenance.request'].create({
        'title': 'Contrôle électrique préventif', 'equipment_id': eq_cvc.id,
        'priority': '3', 'date_request': today, 'date_deadline': today + timedelta(days=5),
        'estimated_cost': 900.0, 'description': 'Inspection tableau électrique avant saison hivernale.',
    })

# 7. Opportunites CRM
for opp_name, partner_id, revenue, deadline in [
    ('Contrat Maintenance Annuel - Résidence Les Jardins', c_residence.id, 18000.0, today + timedelta(days=10)),
    ('Extension Parc Climatisation - Clinique Al Amal', c_clinique.id, 35000.0, today + timedelta(days=15)),
    ('Audit Énergétique & Onduleurs - Rabat Tech', c_logistics.id, 14500.0, today + timedelta(days=7)),
]:
    if not env['crm.lead'].search([('name', '=', opp_name)], limit=1):
        env['crm.lead'].create({
            'name': opp_name, 'partner_id': partner_id, 'type': 'opportunity',
            'expected_revenue': revenue, 'date_deadline': deadline,
        })

# 8. Ventes confirmees
if not env['sale.order'].search([('client_order_ref', '=', 'AYA-SO-001')], limit=1):
    so1 = env['sale.order'].create({
        'partner_id': c_clinique.id, 'client_order_ref': 'AYA-SO-001',
        'order_line': [
            (0, 0, {'product_id': p_clim.id, 'product_uom_qty': 2, 'price_unit': 9500.0}),
            (0, 0, {'product_id': p_contrat.id, 'product_uom_qty': 1, 'price_unit': 3000.0}),
        ],
    })
    so1.action_confirm()
    so1.write({'date_order': now - timedelta(days=32)})
    for pick in so1.picking_ids:
        if pick.state not in ('done', 'cancel'):
            for mv in pick.move_ids:
                mv.quantity = mv.product_uom_qty
            try:
                pick.button_validate()
            except Exception as e:
                print("Note livraison SO1 :", e)

if not env['sale.order'].search([('client_order_ref', '=', 'AYA-SO-002')], limit=1):
    so2 = env['sale.order'].create({
        'partner_id': c_logistics.id, 'client_order_ref': 'AYA-SO-002',
        'order_line': [
            (0, 0, {'product_id': p_clim.id, 'product_uom_qty': 1, 'price_unit': 9500.0}),
            (0, 0, {'product_id': p_contrat.id, 'product_uom_qty': 2, 'price_unit': 3000.0}),
            (0, 0, {'product_id': p_diag.id, 'product_uom_qty': 1, 'price_unit': 1200.0}),
        ],
    })
    so2.action_confirm()

# 9. Achats confirmes
if not env['purchase.order'].search([('partner_ref', '=', 'AYA-PO-001')], limit=1):
    po1 = env['purchase.order'].create({
        'partner_id': f_maghreb.id, 'partner_ref': 'AYA-PO-001',
        'order_line': [(0, 0, {
            'product_id': p_clim.id, 'name': p_clim.display_name,
            'product_qty': 3, 'price_unit': 6800.0, 'date_planned': now,
        })],
    })
    po1.button_confirm()
    for pick in po1.picking_ids:
        if pick.state not in ('done', 'cancel'):
            for mv in pick.move_ids:
                mv.quantity = mv.product_uom_qty
            try:
                pick.button_validate()
            except Exception as e:
                print("Note reception PO1 :", e)

if not env['purchase.order'].search([('partner_ref', '=', 'AYA-PO-002')], limit=1):
    po2 = env['purchase.order'].create({
        'partner_id': f_atlas.id, 'partner_ref': 'AYA-PO-002',
        'order_line': [(0, 0, {
            'product_id': p_kit.id, 'name': p_kit.display_name,
            'product_qty': 10, 'price_unit': 380.0, 'date_planned': now + timedelta(days=2),
        })],
    })
    po2.button_confirm()

env.cr.commit()
print("=== SUCCES : Toutes les donnees Aya Services ont ete injectees ! ===")
