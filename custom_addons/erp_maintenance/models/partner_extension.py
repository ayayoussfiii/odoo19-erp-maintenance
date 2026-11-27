from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_maintenance_client = fields.Boolean(string="Client maintenance", default=False)
    maintenance_contract_level = fields.Selection([
        ('none', 'Aucun'),
        ('standard', 'Standard'),
        ('premium', 'Premium 24/7'),
    ], string="Contrat de maintenance", default='none')
    equipment_ids = fields.One2many('erp.equipment', 'partner_id', string="Équipements")
    equipment_count = fields.Integer(string="Équipements", compute='_compute_equipment_count')

    @api.depends('equipment_ids')
    def _compute_equipment_count(self):
        for partner in self:
            partner.equipment_count = len(partner.equipment_ids)

    def action_view_equipments(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f"Équipements - {self.name}",
            'res_model': 'erp.equipment',
            'view_mode': 'list,form',
            'domain': [('partner_id', '=', self.id)],
            'context': {'default_partner_id': self.id},
        }