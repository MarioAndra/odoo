from odoo import models


class Website(models.Model):
    _inherit = 'website'

    def _prepare_sale_order_values(self, partner_sudo):
        values = super()._prepare_sale_order_values(partner_sudo)
        values['retail_invoice_requested'] = bool(
            partner_sudo.commercial_partner_id.retail_invoice_request_default
        )
        return values
