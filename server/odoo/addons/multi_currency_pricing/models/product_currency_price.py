from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProductCurrencyPrice(models.Model):
    _name = 'product.currency.price'
    _description = 'Product Price per Currency'
    _rec_name = 'currency_id'

    product_tmpl_id = fields.Many2one(
        comodel_name='product.template',
        string='Product',
        required=True,
        ondelete='cascade',
        index=True,
    )
    currency_id = fields.Many2one(
        comodel_name='res.currency',
        string='Currency',
        required=True,
        ondelete='cascade',
    )
    price = fields.Float(
        string='Price',
        required=True,
        default=0.0,
    )

    _sql_constraints = [
        (
            'unique_product_currency',
            'UNIQUE(product_tmpl_id, currency_id)',
            'There can only be one price per currency for a product.',
        ),
    ]

    @api.constrains('price')
    def _check_price(self):
        for record in self:
            if record.price < 0:
                raise ValidationError(_('Price cannot be negative.'))
