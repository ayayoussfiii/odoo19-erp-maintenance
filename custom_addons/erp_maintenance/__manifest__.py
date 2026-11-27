{
    'name': 'ERP Maintenance & Tableau de Bord',
    'version': '19.0.1.0.0',
    'category': 'Operations/Maintenance',
    'summary': 'Gestion des équipements, interventions, extension Contacts et tableau de bord KPI',
    'description': 'Module métier complet développé pour le projet ERP Odoo 19 Community.',
    'author': 'ayayoussfiii',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'sale_management',
        'purchase',
        'stock',
        'crm',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/equipment_views.xml',
        'views/request_views.xml',
        'views/partner_views.xml',
        'views/menu_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'erp_maintenance/static/src/dashboard/dashboard.css',
            'erp_maintenance/static/src/dashboard/dashboard.js',
            'erp_maintenance/static/src/dashboard/dashboard.xml',
        ],
    },
    'application': True,
    'installable': True,
}