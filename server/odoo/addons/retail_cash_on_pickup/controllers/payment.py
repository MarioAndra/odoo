from odoo import _
from odoo.exceptions import ValidationError

from odoo.addons.website_sale.controllers.payment import PaymentPortal


class RetailCashOnPickupPaymentPortal(PaymentPortal):
    def _validate_transaction_for_order(self, transaction, sale_order):
        super()._validate_transaction_for_order(transaction, sale_order)

        provider = transaction.provider_id
        if (
            provider.code == 'custom'
            and provider.custom_mode == 'cash_on_pickup'
            and sale_order.retail_fulfillment_method != 'pickup'
        ):
            raise ValidationError(_("Cash on pickup is only available for pickup orders."))
