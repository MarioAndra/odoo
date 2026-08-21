{
    'name': 'Multi-Currency Product Pricing',
    'version': '19.0.1.0.0',
    'summary': 'Assign independent prices per currency to products.',
    'description': """
Multi-Currency Product Pricing
==============================
Allow admins to define independent prices per currency for each product.
Customers select their preferred currency on the website, and see prices
only in that currency. No currency conversion is performed on product prices.
Every price is manually entered by the admin.
    """,
    'category': 'Website',
    'author': 'Custom',
    'website': '',
    'license': 'LGPL-3',
    'depends': [
        'product',
        'sale',
        'website_sale',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'views/website_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
