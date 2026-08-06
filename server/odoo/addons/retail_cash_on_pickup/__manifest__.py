{
    'name': 'Retail Cash On Pickup',
    'summary': 'Cash on pickup payment provider for retail website orders',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Payment Providers',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': ['retail_pickup_only', 'payment_custom', 'website_sale'],
    'data': [
        'data/payment_method_data.xml',
        'data/payment_provider_data.xml',
        'views/website_sale_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'retail_cash_on_pickup/static/src/**/*',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'installable': True,
    'application': False,
}
