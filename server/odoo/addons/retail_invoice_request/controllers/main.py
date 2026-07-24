from odoo.http import request, route

from odoo.addons.retail_pickup_only.controllers.main import RetailPickupOnlyWebsiteSale


class RetailInvoiceRequestWebsiteSale(RetailPickupOnlyWebsiteSale):
    @route('/shop/invoice_request/update', type='jsonrpc', auth='public', website=True, sitemap=False)
    def shop_invoice_request_update(self, requested=False):
        order_sudo = request.cart
        if not order_sudo:
            return {'success': False}

        order_sudo.sudo()._set_retail_invoice_request(requested)
        return {
            'success': True,
            'requested': bool(order_sudo.retail_invoice_requested),
        }

    def _get_shop_payment_values(self, order, **kwargs):
        order._sync_retail_invoice_request_from_partner()
        values = super()._get_shop_payment_values(order, **kwargs)
        values['retail_invoice_requested'] = order.retail_invoice_requested
        return values

    def _prepare_shop_payment_confirmation_values(self, order):
        order._sync_retail_invoice_request_from_partner()
        values = super()._prepare_shop_payment_confirmation_values(order)
        values['retail_invoice_requested'] = order.retail_invoice_requested
        return values
