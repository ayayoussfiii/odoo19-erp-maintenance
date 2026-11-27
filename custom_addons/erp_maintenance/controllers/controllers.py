# from odoo import http


# class ErpMaintenance(http.Controller):
#     @http.route('/erp_maintenance/erp_maintenance', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/erp_maintenance/erp_maintenance/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('erp_maintenance.listing', {
#             'root': '/erp_maintenance/erp_maintenance',
#             'objects': http.request.env['erp_maintenance.erp_maintenance'].search([]),
#         })

#     @http.route('/erp_maintenance/erp_maintenance/objects/<model("erp_maintenance.erp_maintenance"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('erp_maintenance.object', {
#             'object': obj
#         })

