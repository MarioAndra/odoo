import logging

from odoo import models
from odoo.http import request

_logger = logging.getLogger(__name__)

SELECTED_CURRENCY_COOKIE = 'mc_selected_currency'


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _compute_currency_id(self):
        """Override to use the customer's selected currency for website orders.

        For website orders, the currency is determined by the customer's
        currency selection on the website (stored in session/cookie), NOT
        by the pricelist. This ensures the sale order is in the currency
        the customer chose.
        """
        super()._compute_currency_id()

        if not request or not hasattr(request, 'session'):
            return

        currency_code = request.session.get(SELECTED_CURRENCY_COOKIE)
        if not currency_code:
            return

        selected_currency = self.env['res.currency'].search(
            [('name', '=', currency_code), ('active', '=', True)],
            limit=1,
        )
        if not selected_currency:
            return

        for order in self:
            if order.website_id and order.state == 'draft':
                order.currency_id = selected_currency

    def _recompute_prices(self):
        """Override to also clear lines whose product has no price in the new currency.

        When the customer switches currency on the website, products without
        a price in the new currency should be removed from the cart.
        """
        selected_currency = None
        if request and hasattr(request, 'session'):
            currency_code = request.session.get(SELECTED_CURRENCY_COOKIE)
            if currency_code:
                selected_currency = self.env['res.currency'].search(
                    [('name', '=', currency_code), ('active', '=', True)],
                    limit=1,
                )

        if selected_currency:
            for order in self:
                if not order.website_id:
                    continue
                lines_to_remove = self.env['sale.order.line']
                for line in order.order_line:
                    if line.is_delivery or line.display_type:
                        continue
                    product = line.product_id.product_tmpl_id
                    if product.get_price_for_currency(selected_currency) is None:
                        lines_to_remove |= line
                if lines_to_remove:
                    lines_to_remove.unlink()

        super()._recompute_prices()


