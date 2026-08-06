import json

from odoo import _
from odoo.exceptions import ValidationError
from odoo.fields import Command
from odoo.http import request, route

from odoo.addons.retail_pickup_only.controllers.main import RetailPickupOnlyWebsiteSale
from odoo.addons.website_sale.controllers.payment import PaymentPortal


class RetailCashOnPickupPaymentPortal(PaymentPortal):
    def _is_cash_on_pickup_provider(self, provider):
        return bool(
            provider
            and provider.code == 'custom'
            and provider.custom_mode == 'cash_on_pickup'
        )

    def _is_cash_on_pickup_transaction(self, transaction):
        return bool(transaction and self._is_cash_on_pickup_provider(transaction.provider_id))

    def _get_cash_on_pickup_payment_option(self, sale_order):
        availability_report = {}
        providers_sudo = request.env['payment.provider'].sudo()._get_compatible_providers(
            sale_order.company_id.id,
            sale_order.partner_invoice_id.id,
            sale_order.amount_total,
            currency_id=sale_order.currency_id.id,
            sale_order_id=sale_order.id,
            website_id=request.website.id,
            report=availability_report,
        )
        payment_methods_sudo = request.env['payment.method'].sudo()._get_compatible_payment_methods(
            providers_sudo.ids,
            sale_order.partner_invoice_id.id,
            currency_id=sale_order.currency_id.id,
            report=availability_report,
        )

        cash_on_pickup_providers = providers_sudo.filtered(self._is_cash_on_pickup_provider)
        cash_on_pickup_methods = payment_methods_sudo.filtered(
            lambda method: method.code == 'cash_on_pickup'
        )
        if (
            len(providers_sudo) != 1
            or len(payment_methods_sudo) != 1
            or len(cash_on_pickup_providers) != 1
            or len(cash_on_pickup_methods) != 1
            or cash_on_pickup_methods.provider_ids != cash_on_pickup_providers
        ):
            return request.env['payment.provider'], request.env['payment.method']
        return cash_on_pickup_providers, cash_on_pickup_methods

    def _should_skip_cash_on_pickup_payment_page(self, sale_order):
        if not sale_order or sale_order.state != 'draft':
            return False
        provider_sudo, payment_method_sudo = self._get_cash_on_pickup_payment_option(sale_order)
        return bool(provider_sudo and payment_method_sudo)

    def _validate_transaction_for_order(self, transaction, sale_order):
        super()._validate_transaction_for_order(transaction, sale_order)

        provider = transaction.provider_id
        if self._is_cash_on_pickup_provider(provider) and sale_order.retail_fulfillment_method != 'pickup':
            raise ValidationError(_("Cash on pickup is only available for pickup orders."))


class RetailCashOnPickupWebsiteSale(RetailPickupOnlyWebsiteSale, RetailCashOnPickupPaymentPortal):
    _cash_on_pickup_redirect_route = '/shop/cash-on-pickup/confirm'

    @route(
        '/shop/address/submit',
        type='http',
        methods=['POST'],
        auth='public',
        website=True,
        sitemap=False,
    )
    def shop_address_submit(
        self,
        partner_id=None,
        address_type='billing',
        use_delivery_as_billing=None,
        callback=None,
        **form_data,
    ):
        response = super().shop_address_submit(
            partner_id=partner_id,
            address_type=address_type,
            use_delivery_as_billing=use_delivery_as_billing,
            callback=callback,
            **form_data,
        )
        order_sudo = request.cart
        if not order_sudo:
            return response

        if response.status_code in (301, 302, 303, 307, 308):
            return response

        payload = json.loads(response.get_data(as_text=True) or '{}')
        if (
            not payload.get('invalid_fields')
            and self._should_skip_cash_on_pickup_payment_page(order_sudo)
        ):
            payload['redirectUrl'] = self._cash_on_pickup_redirect_route
        return json.dumps(payload)

    @route('/shop/payment', type='http', auth='public', website=True, sitemap=False)
    def shop_payment(self, **post):
        order_sudo = request.cart
        if self._should_skip_cash_on_pickup_payment_page(order_sudo):
            return request.redirect(self._cash_on_pickup_redirect_route)
        return super().shop_payment(**post)

    @route(
        _cash_on_pickup_redirect_route,
        type='http',
        auth='public',
        website=True,
        sitemap=False,
    )
    def shop_cash_on_pickup_confirm(self, **post):
        order_sudo = request.cart
        if not order_sudo and request.session.get('sale_last_order_id'):
            return request.redirect('/shop/confirmation')

        if redirection := self._check_cart_and_addresses(order_sudo):
            return redirection

        if not self._should_skip_cash_on_pickup_payment_page(order_sudo):
            return request.redirect('/shop/payment')

        order_sudo._recompute_cart()
        request.session['sale_last_order_id'] = order_sudo.id

        tx_sudo = order_sudo.get_portal_last_transaction()
        if not self._is_cash_on_pickup_transaction(tx_sudo):
            provider_sudo, payment_method_sudo = self._get_cash_on_pickup_payment_option(order_sudo)
            tx_sudo = self._create_transaction(
                provider_id=provider_sudo.id,
                payment_method_id=payment_method_sudo.id,
                token_id=None,
                amount=order_sudo.amount_total,
                currency_id=order_sudo.currency_id.id,
                partner_id=order_sudo.partner_invoice_id.id,
                flow='redirect',
                tokenization_requested=False,
                landing_route='/shop/payment/validate',
                custom_create_values={'sale_order_ids': [Command.set([order_sudo.id])]},
            )
            self._validate_transaction_for_order(tx_sudo, order_sudo)

        if tx_sudo.state == 'draft':
            tx_sudo._set_pending(state_message=_("Awaiting cash on delivery."))
        if not tx_sudo.is_post_processed:
            tx_sudo._post_process()

        request.session['__website_sale_last_tx_id'] = tx_sudo.id
        request.website.sale_reset()
        return request.redirect('/shop/confirmation')
