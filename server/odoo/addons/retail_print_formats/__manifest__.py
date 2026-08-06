{
    'name': 'Retail Print Formats',
    'summary': 'Arabic invoice and POS receipt print formats',
    'version': '19.0.1.0.1',
    'category': 'Sales',
    'author': 'OpenAI',
    'license': 'LGPL-3',
    'depends': ['retail_base', 'account', 'point_of_sale'],
    'data': [
        'report/retail_invoice_reports.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'retail_print_formats/static/src/pos/order_receipt_override.js',
            'retail_print_formats/static/src/pos/order_receipt_override.xml',
            'retail_print_formats/static/src/pos/pos_receipt_retail.scss',
        ],
    },
    'installable': True,
    'application': False,
}
