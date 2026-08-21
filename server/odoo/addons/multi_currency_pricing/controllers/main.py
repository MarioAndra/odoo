from odoo import http
from odoo.http import request

SELECTED_CURRENCY_COOKIE = 'mc_selected_currency'


class MultiCurrencyController(http.Controller):

    @http.route(
        '/shop/change_currency/<string:currency_code>',
        type='http',
        auth='public',
        methods=['GET'],
        website=True,
        sitemap=False,
    )
    def change_currency(self, currency_code, **kwargs):
        """Set the selected currency in the session and reload the page.

        This is a lightweight alternative to pricelist-based currency switching.
        The currency choice is stored in the session and read by our price
        computation overrides.
        """
        currency = request.env['res.currency'].sudo().search(
            [('name', '=', currency_code), ('active', '=', True)],
            limit=1,
        )
        if currency:
            request.session[SELECTED_CURRENCY_COOKIE] = currency.name

        redirect_url = kwargs.get('redirect', '/shop')
        return request.redirect(redirect_url)
