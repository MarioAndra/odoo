from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    retail_invoice_request_default = fields.Boolean(
        string="Request Invoice By Default",
        help="Enable this preference to preselect the invoice request option on future website pickup orders.",
    )
