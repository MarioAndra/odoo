from odoo import _, api, fields, models

from odoo.addons.payment import utils as payment_utils
from odoo.addons.retail_cash_on_pickup import const


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    custom_mode = fields.Selection(selection_add=[('cash_on_pickup', "Cash on Pickup")])

    def _get_default_payment_method_codes(self):
        self.ensure_one()
        if self.code != 'custom' or self.custom_mode != 'cash_on_pickup':
            return super()._get_default_payment_method_codes()
        return const.DEFAULT_PAYMENT_METHOD_CODES

    @api.model
    def _get_compatible_providers(
        self, company_id, *args, sale_order_id=None, website_id=None, report=None, **kwargs
    ):
        compatible_providers = super()._get_compatible_providers(
            company_id,
            *args,
            sale_order_id=sale_order_id,
            website_id=website_id,
            report=report,
            **kwargs,
        )
        order = self.env['sale.order'].browse(sale_order_id).exists()

        if order and order.retail_fulfillment_method == 'pickup':
            unfiltered_providers = compatible_providers
            compatible_providers = compatible_providers.filtered(
                lambda p: p.code == 'custom' and p.custom_mode == 'cash_on_pickup'
            )
            payment_utils.add_to_report(
                report,
                unfiltered_providers - compatible_providers,
                available=False,
                reason=_("pickup orders only allow cash on pickup"),
            )
            return compatible_providers

        unfiltered_providers = compatible_providers
        compatible_providers = compatible_providers.filtered(
            lambda p: p.code != 'custom' or p.custom_mode != 'cash_on_pickup'
        )
        payment_utils.add_to_report(
            report,
            unfiltered_providers - compatible_providers,
            available=False,
            reason=_("cash on pickup is reserved for pickup orders"),
        )
        return compatible_providers
