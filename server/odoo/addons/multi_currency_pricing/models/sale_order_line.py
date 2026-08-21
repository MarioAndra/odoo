import logging

from odoo import _, models
from odoo.exceptions import UserError
from odoo.http import request

_logger = logging.getLogger(__name__)

SELECTED_CURRENCY_COOKIE = 'mc_selected_currency'


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    def _get_pricelist_price(self):
        """Override to use custom currency prices when available.

        If the product has a custom price defined for the order's currency,
        that price is used directly. NO currency conversion is performed.

        If no custom price exists, a UserError is raised to prevent adding
        a product without a price in the selected currency.
        """
        self.ensure_one()
        self.product_id.ensure_one()

        order_currency = self.currency_id

        if order_currency and self.order_id.website_id:
            custom_price = self.product_id.product_tmpl_id.get_price_for_currency(
                order_currency
            )
            if custom_price is not None:
                return custom_price
            raise UserError(_(
                "The product '%(product)s' does not have a price defined "
                "in %(currency)s. Please remove it from your cart.",
                product=self.product_id.name,
                currency=order_currency.name,
            ))

        return super()._get_pricelist_price()

    def _compute_discount(self):
        """Override to skip discount computation for custom currency prices.

        When using our custom prices, there is no discount to compute.
        The price is the manually entered price, not derived from a pricelist.
        """
        # Identify lines that use our custom prices (no discount needed)
        custom_lines = self.env['sale.order.line']
        if request and hasattr(request, 'session'):
            currency_code = request.session.get(SELECTED_CURRENCY_COOKIE)
            if currency_code:
                selected_currency = self.env['res.currency'].search(
                    [('name', '=', currency_code), ('active', '=', True)],
                    limit=1,
                )
                if selected_currency:
                    for line in self:
                        if (
                            line.order_id.website_id
                            and line.currency_id == selected_currency
                            and line.product_id.product_tmpl_id.get_price_for_currency(
                                selected_currency
                            ) is not None
                        ):
                            custom_lines |= line

        # Set discount to 0 for custom-price lines
        for line in custom_lines:
            line.discount = 0.0

        # Let the standard computation handle all other lines
        remaining = self - custom_lines
        if remaining:
            super(SaleOrderLine, remaining)._compute_discount()
