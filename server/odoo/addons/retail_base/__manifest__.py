{
    'name': 'Retail Base',
    'summary': 'Foundation and baseline utilities for the retail project',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': [
        'base_setup',
        'contacts',
        'sale_management',
        'stock',
        'website',
        'website_sale',
        'point_of_sale',
        'account',
        'purchase',
    ],
    'data': [
        'security/retail_base_groups.xml',
        'views/res_config_settings_views.xml',
        'views/retail_base_menus.xml',
        'views/retail_base_templates.xml',
        'views/retail_base_website_sale_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'retail_base/static/src/scss/retail_base_backend.scss',
        ],
        'web.assets_frontend': [
            'retail_base/static/src/scss/retail_base_frontend.scss',
            'retail_base/static/src/js/retail_base_frontend.js',
            'retail_base/static/src/js/retail_checkout_loading.js',
        ],
    },
    'installable': True,
    'application': True,
}
