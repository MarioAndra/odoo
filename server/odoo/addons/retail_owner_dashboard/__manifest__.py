{
    'name': 'Retail Owner Dashboard',
    'summary': 'Owner dashboard with KPIs, quick links, and simplified menus',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': ['retail_base', 'sale_management', 'retail_pickup_only', 'product_expiry'],
    'data': [
        'security/ir.model.access.csv',
        'views/retail_dashboard_views.xml',
    ],
    'installable': True,
    'application': False,
}
