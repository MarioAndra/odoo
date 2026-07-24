{
    'name': 'Retail Invoice Request',
    'summary': 'Invoice request option for retail website pickup orders',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': ['retail_cash_on_pickup', 'website_sale'],
    'data': [
        'views/website_sale_templates.xml',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'retail_invoice_request/static/src/**/*',
        ],
    },
    'installable': True,
    'application': False,
}
