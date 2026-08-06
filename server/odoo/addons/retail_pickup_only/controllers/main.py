import json

from odoo import _
from odoo.http import request, route
from odoo.tools import str2bool
from odoo.tools.translate import LazyTranslate

from odoo.addons.website_sale.controllers.main import WebsiteSale

_lt = LazyTranslate(__name__)


class RetailPickupOnlyWebsiteSale(WebsiteSale):
    def _is_retail_pickup_order(self, order):
        return bool(order and getattr(order, 'retail_fulfillment_method', False) == 'pickup')

    def _check_cart_and_addresses(self, order_sudo):
        if redirection := self._check_cart(order_sudo):
            return redirection
        if self._is_retail_pickup_order(order_sudo):
            if order_sudo._is_anonymous_cart():
                return request.redirect('/shop/address')
            invoice_partner_sudo = order_sudo.partner_invoice_id
            if (
                not self._check_billing_address(invoice_partner_sudo)
                and invoice_partner_sudo._can_be_edited_by_current_customer(order_sudo=order_sudo)
            ):
                return request.redirect(
                    f'/shop/address?partner_id={invoice_partner_sudo.id}&address_type=billing'
                )
            return None
        return super()._check_cart_and_addresses(order_sudo)

    def _retail_get_store_contact(self):
        warehouse_param = request.env['ir.config_parameter'].sudo().get_param(
            'retail_base.warehouse_id'
        )
        if warehouse_param and warehouse_param.isdigit():
            warehouse = request.env['stock.warehouse'].sudo().browse(int(warehouse_param)).exists()
            if warehouse and warehouse.partner_id:
                return warehouse.partner_id
        return request.website.company_id.partner_id.sudo()

    def _retail_get_pickup_instructions(self):
        return _(
            "Bring your order number to the store and pay during pickup. We will prepare your items"
            " using the standard Odoo sales order flow."
        )

    def _prepare_checkout_page_values(self, order_sudo, **kwargs):
        values = super()._prepare_checkout_page_values(order_sudo, **kwargs)
        if self._is_retail_pickup_order(order_sudo):
            values.update({
                'retail_store_contact': self._retail_get_store_contact(),
                'retail_pickup_instructions': self._retail_get_pickup_instructions(),
            })
        return values

    @route(
        '/shop/checkout',
        type='http',
        methods=['GET'],
        auth='public',
        website=True,
        sitemap=False,
        list_as_website_content=_lt("Shop Checkout"),
    )
    def shop_checkout(self, try_skip_step=None, **query_params):
        try_skip_step = str2bool(try_skip_step or 'false')
        order_sudo = request.cart

        if redirection := self._check_cart_and_addresses(order_sudo):
            return redirection

        request.session['sale_last_order_id'] = order_sudo.id

        checkout_page_values = self._prepare_checkout_page_values(order_sudo, **query_params)
        is_pickup_order = self._is_retail_pickup_order(order_sudo)
        can_skip_delivery = is_pickup_order or not order_sudo._has_deliverable_products()

        if order_sudo._has_deliverable_products() and not is_pickup_order:
            available_dms = order_sudo._get_delivery_methods()
            checkout_page_values['delivery_methods'] = available_dms
            if delivery_method := order_sudo._get_preferred_delivery_method(available_dms):
                rate = delivery_method.rate_shipment(order_sudo)
                if (
                    not order_sudo.carrier_id
                    or not rate.get('success')
                    or order_sudo.amount_delivery != rate['price']
                ):
                    order_sudo._set_delivery_method(delivery_method, rate=rate)

        checkout_page_values.update(request.website._get_checkout_step_values())
        if try_skip_step and can_skip_delivery:
            return request.redirect(checkout_page_values['next_website_checkout_step_href'])

        return request.render('website_sale.checkout', checkout_page_values)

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
        order_sudo = request.cart
        if self._is_retail_pickup_order(order_sudo):
            callback = callback or '/shop/checkout?try_skip_step=true'

        response = super().shop_address_submit(
            partner_id=partner_id,
            address_type=address_type,
            use_delivery_as_billing=use_delivery_as_billing,
            callback=callback,
            **form_data,
        )

        order_sudo = request.cart
        if not self._is_retail_pickup_order(order_sudo):
            return response

        if response.status_code in (301, 302, 303, 307, 308):
            return response

        payload = json.loads(response.get_data(as_text=True) or '{}')
        if not payload.get('invalid_fields') and order_sudo.partner_invoice_id:
            order_sudo._update_address(order_sudo.partner_invoice_id.id, ['partner_shipping_id'])
            order_sudo.write({
                'carrier_id': False,
                'pickup_location_data': {},
            })

        return json.dumps(payload)

    def _get_shop_payment_values(self, order, **kwargs):
        values = super()._get_shop_payment_values(order, **kwargs)
        if self._is_retail_pickup_order(order):
            values.update({
                'retail_store_contact': self._retail_get_store_contact(),
                'retail_pickup_instructions': self._retail_get_pickup_instructions(),
                'submit_button_label': _("Place pickup order"),
            })
        return values

    def _get_shop_payment_errors(self, order):
        if self._is_retail_pickup_order(order):
            return []
        return super()._get_shop_payment_errors(order)

    def _prepare_shop_payment_confirmation_values(self, order):
        values = super()._prepare_shop_payment_confirmation_values(order)
        if self._is_retail_pickup_order(order):
            values.update({
                'retail_store_contact': self._retail_get_store_contact(),
                'retail_pickup_instructions': self._retail_get_pickup_instructions(),
            })
        return values
