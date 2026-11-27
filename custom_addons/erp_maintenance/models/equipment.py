from odoo import api, fields, models


class ErpEquipment(models.Model):
    _name = 'erp.equipment'
    _description = 'Équipement client'
    _order = 'id desc'

    name = fields.Char(string="Nom de l'équipement", required=True)
    reference = fields.Char(string="Référence", required=True, copy=False, default='Nouveau')
    partner_id = fields.Many2one('res.partner', string="Client propriétaire", required=True)
    product_id = fields.Many2one('product.product', string="Produit lié")
    install_date = fields.Date(string="Date d'installation", default=fields.Date.context_today)
    state = fields.Selection([
        ('active', 'En service'),
        ('maintenance', 'En maintenance'),
        ('retired', 'Hors service'),
    ], string="État", default='active', required=True)
    notes = fields.Text(string="Notes techniques")
    request_ids = fields.One2many('erp.maintenance.request', 'equipment_id', string="Demandes")
    request_count = fields.Integer(string="Nb demandes", compute='_compute_request_count')

    @api.depends('request_ids')
    def _compute_request_count(self):
        for rec in self:
            rec.request_count = len(rec.request_ids)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('reference', 'Nouveau') == 'Nouveau':
                vals['reference'] = self.env['ir.sequence'].next_by_code('erp.equipment') or 'EQ/0001'
        return super().create(vals_list)

    def action_view_requests(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f"Interventions - {self.name}",
            'res_model': 'erp.maintenance.request',
            'view_mode': 'list,form',
            'domain': [('equipment_id', '=', self.id)],
            'context': {'default_equipment_id': self.id},
        }