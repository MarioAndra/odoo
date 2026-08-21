import logging

from odoo import _, fields, models
from odoo.http import request

_logger = logging.getLogger(__name__)

SELECTED_CURRENCY_COOKIE = 'mc_selected_currency'


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    currency_prices = fields.One2many(
        comodel_name='product.currency.price',
        inverse_name='product_tmpl_id',
        string='Currency Prices',
    )

    def get_price_for_currency(self, currency):
        """Return the price for the given currency, or None if not defined.

        This method performs NO currency conversion. It returns the manually
        entered price for the specified currency, or None if the admin has
        not defined a price in that currency.
        """
        self.ensure_one()
        if not currency:
            return None
        for cp in self.currency_prices:
            if cp.currency_id == currency:
                return cp.price
        return None

    def get_selected_currency(self):
        """Return the currency record selected by the website customer.

        Reads from cookie. Falls back to the company currency.
        """
        if not request or not hasattr(request, 'session'):
            return self.env.company.currency_id
        currency_code = request.session.get(SELECTED_CURRENCY_COOKIE)
        if currency_code:
            currency = self.env['res.currency'].search(
                [('name', '=', currency_code)], limit=1
            )
            if currency and currency.active:
                return currency
        return self.env.company.currency_id

    def _get_sales_prices(self, website):
        """Override to use our custom currency prices instead of pricelist prices.

        For each template:
        - If a custom price exists in the selected currency, use it.
        - If no custom price exists, mark the product as unavailable in this currency.
        """
        if not self:
            return {}

        selected_currency = website.get_selected_currency()
        fiscal_position_sudo = request.fiscal_position

        res = {}
        for template in self:
            custom_price = template.get_price_for_currency(selected_currency)

            if custom_price is not None:
                product_taxes = template.sudo().taxes_id._filter_taxes_by_company(
                    self.env.company
                )
                taxes = fiscal_position_sudo.map_tax(product_taxes)

                price_reduce = self._apply_taxes_to_price(
                    custom_price,
                    selected_currency,
                    product_taxes,
                    taxes,
                    template,
                    website=website,
                )

                res[template.id] = {
                    'price_reduce': price_reduce,
                    'no_price_in_currency': False,
                }
            else:
                res[template.id] = {
                    'price_reduce': 0.0,
                    'no_price_in_currency': True,
                }

        return res

    def _get_combination_info(self, combination=False, product_id=False,
                              add_qty=1.0, uom_id=False, only_template=False):
        """Override to use custom currency prices on the product detail page."""
        combination_info = super()._get_combination_info(
            combination=combination,
            product_id=product_id,
            add_qty=add_qty,
            uom_id=uom_id,
            only_template=only_template,
        )

        if not request or not hasattr(request, 'website'):
            return combination_info

        website = request.website.with_context(self.env.context)
        selected_currency = website.get_selected_currency()

        custom_price = self.get_price_for_currency(selected_currency)

        if custom_price is not None:
            fiscal_position_sudo = request.fiscal_position
            product_taxes = self.sudo().taxes_id._filter_taxes_by_company(
                self.env.company
            )
            taxes = fiscal_position_sudo.map_tax(product_taxes)

            price_with_taxes = self._apply_taxes_to_price(
                custom_price,
                selected_currency,
                product_taxes,
                taxes,
                self,
                website=website,
            )

            combination_info['price'] = price_with_taxes
            combination_info['list_price'] = price_with_taxes
            combination_info['has_discounted_price'] = False
            combination_info['compare_list_price'] = 0
            combination_info['currency'] = selected_currency
            combination_info['prevent_zero_price_sale'] = False
            combination_info['no_price_in_currency'] = False
        else:
            combination_info['price'] = 0.0
            combination_info['list_price'] = 0.0
            combination_info['has_discounted_price'] = False
            combination_info['compare_list_price'] = 0
            combination_info['prevent_zero_price_sale'] = True
            combination_info['no_price_in_currency'] = True

        return combination_info
