from odoo import _, fields, models
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    retail_fulfillment_method = fields.Selection(
        selection=[('pickup', "Pickup")],
        string="Retail Fulfillment Method",
        copy=False,
    )

    def _is_retail_pickup_order(self):
        self.ensure_one()
        return self.website_id and self.retail_fulfillment_method == 'pickup'

    def _check_cart_is_ready_to_be_paid(self):
        for order in self:
            if order._is_retail_pickup_order():
                if not order._is_cart_ready():
                    raise ValidationError(_(
                        "Your cart is not ready to be placed, please verify previous steps."
                    ))
                continue
            super(SaleOrder, order)._check_cart_is_ready_to_be_paid()
