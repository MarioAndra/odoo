from odoo.addons.website_sale.controllers.main import WebsiteSale


class MedicalShopWebsiteSale(WebsiteSale):
    def _medical_shop_required_checkout_fields(self):
        """Keep checkout requirements limited to the visible fields."""
        return {'name', 'email', 'phone'}

    def _get_mandatory_address_fields(self, country_sudo):
        """Do not force hidden address lines when checkout only exposes identity fields."""
        return set()

    def _get_mandatory_billing_address_fields(self, country_sudo):
        return self._medical_shop_required_checkout_fields()

    def _get_mandatory_delivery_address_fields(self, country_sudo):
        return self._medical_shop_required_checkout_fields()
