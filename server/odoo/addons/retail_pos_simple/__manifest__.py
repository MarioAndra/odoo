{
    'name': 'Retail POS Simple',
    'summary': 'Skeleton for POS simplification extensions',
    'version': '19.0.1.0.0',
    'category': 'Point of Sale',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': ['retail_base', 'point_of_sale'],
    'assets': {
        'point_of_sale._assets_pos': [
            'retail_pos_simple/static/src/js/retail_pos_simple.js',
            'retail_pos_simple/static/src/scss/retail_pos_simple.scss',
        ],
    },
    'installable': True,
    'application': False,
}
