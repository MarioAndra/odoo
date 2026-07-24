from odoo.addons.website_sale.controllers.main import WebsiteSale


class RetailCheckoutSimpleWebsiteSale(WebsiteSale):
    def _retail_required_checkout_fields(self):
        return {'name', 'email', 'phone'}

    def _get_mandatory_billing_address_fields(self, country_sudo):
        return self._retail_required_checkout_fields()

    def _get_mandatory_delivery_address_fields(self, country_sudo):
        return self._retail_required_checkout_fields()
