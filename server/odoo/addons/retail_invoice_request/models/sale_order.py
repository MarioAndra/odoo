from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    retail_invoice_requested = fields.Boolean(
        string="Invoice Requested",
        copy=False,
        help="Indicates whether the customer asked for an invoice during website checkout.",
    )
    retail_invoice_request_manually_set = fields.Boolean(
        string="Retail Invoice Request Manually Set",
        copy=False,
    )

    def _retail_get_invoice_request_default(self):
        self.ensure_one()
        partner = self.partner_invoice_id.commercial_partner_id or self.partner_id.commercial_partner_id
        return bool(partner.retail_invoice_request_default)

    def _sync_retail_invoice_request_from_partner(self):
        for order in self:
            if order.retail_invoice_request_manually_set:
                continue
            requested = order._retail_get_invoice_request_default()
            if order.retail_invoice_requested != requested:
                order.write({'retail_invoice_requested': requested})

    def _set_retail_invoice_request(self, requested):
        requested = bool(requested)
        for order in self:
            order.write({
                'retail_invoice_requested': requested,
                'retail_invoice_request_manually_set': True,
            })
            partner = order.partner_invoice_id.commercial_partner_id or order.partner_id.commercial_partner_id
            if partner:
                partner.sudo().write({'retail_invoice_request_default': requested})
