from odoo import models
from odoo.http import request

SELECTED_CURRENCY_COOKIE = 'mc_selected_currency'


class Website(models.Model):
    _inherit = 'website'

    def get_selected_currency(self):
        """Return the currency selected by the website visitor.

        Reads from the mc_selected_currency cookie/session.
        Falls back to the company currency if no valid selection is found.
        """
        self.ensure_one()
        if not request or not hasattr(request, 'session'):
            return self.company_id.sudo().currency_id

        currency_code = request.session.get(SELECTED_CURRENCY_COOKIE)
        if currency_code:
            currency = self.env['res.currency'].search(
                [('name', '=', currency_code), ('active', '=', True)],
                limit=1,
            )
            if currency:
                return currency

        return self.company_id.sudo().currency_id

    def _compute_currency_id(self):
        """Override to use the customer's selected currency.

        The website's currency_id is used by monetary widgets in templates
        to determine the display currency. By returning the selected currency,
        all monetary widgets on the website will show prices in the correct
        currency with the correct symbol.
        """
        for website in self:
            website.currency_id = website.get_selected_currency()
