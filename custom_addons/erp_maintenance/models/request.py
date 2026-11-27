from datetime import date, timedelta
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ErpMaintenanceRequest(models.Model):
    _name = 'erp.maintenance.request'
    _description = "Demande d'intervention"
    _order = 'priority desc, date_request desc, id desc'

    name = fields.Char(string="Référence", required=True, copy=False, default='Nouveau')
    title = fields.Char(string="Objet de l'intervention", required=True)
    equipment_id = fields.Many2one('erp.equipment', string="Équipement", required=True)
    partner_id = fields.Many2one(
        'res.partner',
        string="Client / Demandeur",
        related='equipment_id.partner_id',
        store=True,
        readonly=False,
    )
    technician_id = fields.Many2one('res.users', string="Technicien affecté")
    priority = fields.Selection([
        ('0', 'Basse'),
        ('1', 'Normale'),
        ('2', 'Haute'),
        ('3', 'Urgente'),
    ], string="Priorité", default='1', required=True)
    date_request = fields.Date(string="Date de demande", required=True, default=fields.Date.context_today)
    date_deadline = fields.Date(string="Échéance prévue")
    date_end = fields.Date(string="Date de clôture")
    description = fields.Text(string="Description du problème")
    resolution_notes = fields.Text(string="Rapport d'intervention")
    estimated_cost = fields.Float(string="Coût estimé (MAD)")
    duration_days = fields.Integer(string="Délai (jours)", compute='_compute_duration_days', store=True)
    state = fields.Selection([
        ('draft', 'Nouvelle'),
        ('in_progress', 'En cours'),
        ('done', 'Clôturée'),
        ('cancel', 'Annulée'),
    ], string="État", default='draft', required=True)

    @api.depends('date_request', 'date_end')
    def _compute_duration_days(self):
        for rec in self:
            if rec.date_request and rec.date_end and rec.date_end >= rec.date_request:
                rec.duration_days = (rec.date_end - rec.date_request).days
            else:
                rec.duration_days = 0

    @api.constrains('date_request', 'date_end')
    def _check_dates(self):
        for rec in self:
            if rec.date_request and rec.date_end and rec.date_end < rec.date_request:
                raise ValidationError("Règle métier : la date de clôture ne peut pas être antérieure à la date de demande.")

    @api.constrains('state', 'technician_id', 'resolution_notes')
    def _check_closure_rules(self):
        for rec in self:
            if rec.state == 'done':
                if not rec.technician_id:
                    raise ValidationError("Clôture impossible : veuillez affecter un technicien avant de clôturer.")
                if not rec.resolution_notes:
                    raise ValidationError("Clôture impossible : veuillez renseigner le rapport d'intervention.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('erp.maintenance.request') or 'INT/0001'
        return super().create(vals_list)

    def action_start(self):
        for rec in self:
            rec.state = 'in_progress'
            if rec.equipment_id:
                rec.equipment_id.state = 'maintenance'

    def action_done(self):
        for rec in self:
            if not rec.date_end:
                rec.date_end = fields.Date.context_today(self)
            rec.state = 'done'
            if rec.equipment_id:
                rec.equipment_id.state = 'active'

    def action_cancel(self):
        for rec in self:
            rec.state = 'cancel'

    def action_reset_draft(self):
        for rec in self:
            rec.state = 'draft'

    @api.model
    def get_dashboard_data(self, period='all'):
        today = fields.Date.context_today(self)
        start_date = None
        if period == 'month':
            start_date = today.replace(day=1)
        elif period == 'quarter':
            start_date = today - timedelta(days=90)
        elif period == 'year':
            start_date = today.replace(month=1, day=1)

        date_dt_str = f"{start_date} 00:00:00" if start_date else False
        currency = self.env.company.currency_id.symbol or 'MAD'

        # 1. Ventes confirmées (HT / TTC)
        sale_domain = [('state', 'in', ['sale', 'done'])]
        if date_dt_str:
            sale_domain.append(('date_order', '>=', date_dt_str))
        sales = self.env['sale.order'].search(sale_domain)
        sales_total = sum(sales.mapped('amount_untaxed'))
        sales_total_ttc = sum(sales.mapped('amount_total'))
        orders_count = len(sales)
        avg_basket = round(sales_total / orders_count, 2) if orders_count else 0.0

        # Ventes par mois (graphique 1)
        monthly_map = {}
        for s in sales:
            if s.date_order:
                key = s.date_order.strftime('%Y-%m')
                monthly_map[key] = monthly_map.get(key, 0.0) + s.amount_untaxed
        sorted_months = sorted(monthly_map.items())[-6:]
        max_month = max([v for _, v in sorted_months], default=1.0) or 1.0
        sales_by_month = [
            {'label': m, 'amount': round(v, 2), 'pct': int((v / max_month) * 100)}
            for m, v in sorted_months
        ]

        # Top produits vendus
        line_domain = [('order_id.state', 'in', ['sale', 'done']), ('product_id', '!=', False)]
        if date_dt_str:
            line_domain.append(('order_id.date_order', '>=', date_dt_str))
        sale_lines = self.env['sale.order.line'].search(line_domain)
        prod_map = {}
        for line in sale_lines:
            p = line.product_id
            if p.id not in prod_map:
                prod_map[p.id] = {'name': p.display_name, 'qty': 0.0, 'amount': 0.0}
            prod_map[p.id]['qty'] += line.product_uom_qty
            prod_map[p.id]['amount'] += line.price_subtotal
        top_products = sorted(prod_map.values(), key=lambda x: x['qty'], reverse=True)[:5]
        for tp in top_products:
            tp['qty'] = round(tp['qty'], 2)
            tp['amount'] = round(tp['amount'], 2)

        # 2. Achats confirmés
        po_domain = [('state', 'in', ['purchase', 'done'])]
        if date_dt_str:
            po_domain.append(('date_order', '>=', date_dt_str))
        purchases = self.env['purchase.order'].search(po_domain)
        purchases_total = sum(purchases.mapped('amount_untaxed'))
        purchases_count = len(purchases)

        supp_map = {}
        for po in purchases:
            partner = po.partner_id
            if partner.id not in supp_map:
                supp_map[partner.id] = {'name': partner.name, 'amount': 0.0, 'count': 0}
            supp_map[partner.id]['amount'] += po.amount_untaxed
            supp_map[partner.id]['count'] += 1
        top_suppliers = sorted(supp_map.values(), key=lambda x: x['amount'], reverse=True)[:5]
        for ts in top_suppliers:
            ts['amount'] = round(ts['amount'], 2)

        # 3. Clients & CRM
        clients_count = self.env['res.partner'].search_count([
            '|', ('customer_rank', '>', 0), ('is_maintenance_client', '=', True)
        ])
        open_opps = self.env['crm.lead'].search_count([
            ('type', '=', 'opportunity'),
            ('stage_id.is_won', '=', False),
        ])

        # 4. Maintenance (graphique 2 + KPI)
        req_domain = []
        if start_date:
            req_domain.append(('date_request', '>=', start_date))
        requests = self.search(req_domain)
        open_requests = requests.filtered(lambda r: r.state in ('draft', 'in_progress'))
        overdue_requests = open_requests.filtered(lambda r: r.date_deadline and r.date_deadline < today)
        done_requests = requests.filtered(lambda r: r.state == 'done' and r.date_end and r.date_request)
        avg_delay = round(
            sum(done_requests.mapped('duration_days')) / len(done_requests), 1
        ) if done_requests else 0.0

        state_labels = [
            ('draft', 'Nouvelles', '#6c757d'),
            ('in_progress', 'En cours', '#f59e0b'),
            ('done', 'Clôturées', '#10b981'),
            ('cancel', 'Annulées', '#ef4444'),
        ]
        total_req = len(requests) or 1
        requests_by_state = []
        for code, label, color in state_labels:
            cnt = len(requests.filtered(lambda r: r.state == code))
            requests_by_state.append({
                'code': code,
                'label': label,
                'count': cnt,
                'pct': int((cnt / total_req) * 100),
                'color': color,
            })

        # 5. Alertes Stock / Réceptions / Retards
        Product = self.env['product.product']
        stock_domain = [('qty_available', '<=', 5)]
        if 'is_storable' in Product._fields:
            stock_domain.append(('is_storable', '=', True))
        low_stock_products = Product.search(stock_domain, limit=5)
        low_stock_list = [
            {'id': p.id, 'name': p.display_name, 'qty': round(p.qty_available, 2)}
            for p in low_stock_products
        ]

        pending_receptions = self.env['stock.picking'].search_count([
            ('picking_type_code', '=', 'incoming'),
            ('state', 'in', ['assigned', 'confirmed', 'waiting']),
        ])

        return {
            'currency': currency,
            'period': period,
            'sales_total': round(sales_total, 2),
            'sales_total_ttc': round(sales_total_ttc, 2),
            'orders_count': orders_count,
            'avg_basket': avg_basket,
            'purchases_total': round(purchases_total, 2),
            'purchases_count': purchases_count,
            'clients_count': clients_count,
            'open_opps': open_opps,
            'open_requests': len(open_requests),
            'overdue_requests': len(overdue_requests),
            'avg_delay': avg_delay,
            'equipments_count': self.env['erp.equipment'].search_count([]),
            'sales_by_month': sales_by_month,
            'requests_by_state': requests_by_state,
            'top_products': top_products,
            'top_suppliers': top_suppliers,
            'low_stock_list': low_stock_list,
            'low_stock_count': len(low_stock_list),
            'pending_receptions': pending_receptions,
        }