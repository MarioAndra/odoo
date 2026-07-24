from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    retail_company_id = fields.Many2one("res.company", string="Retail Company")
    retail_warehouse_id = fields.Many2one("stock.warehouse", string="Retail Warehouse")
    retail_website_id = fields.Many2one("website", string="Retail Website")
    retail_pos_config_id = fields.Many2one("pos.config", string="Retail POS")
    retail_currency_id = fields.Many2one("res.currency", string="Retail Currency")
    retail_language_code = fields.Selection(
        selection=[("ar_SY", "Arabic (Syria)"), ("en_US", "English (US)")],
        string="Retail Language",
    )

    @api.model
    def get_values(self):
        res = super().get_values()
        params = self.env["ir.config_parameter"].sudo()

        def _int_value(key):
            value = params.get_param(key)
            return int(value) if value else False

        res.update(
            retail_company_id=_int_value("retail_base.company_id"),
            retail_warehouse_id=_int_value("retail_base.warehouse_id"),
            retail_website_id=_int_value("retail_base.website_id"),
            retail_pos_config_id=_int_value("retail_base.pos_config_id"),
            retail_currency_id=_int_value("retail_base.currency_id"),
            retail_language_code=params.get_param("retail_base.language_code", "ar_SY"),
        )
        return res

    def set_values(self):
        super().set_values()
        params = self.env["ir.config_parameter"].sudo()
        for record in self:
            params.set_param("retail_base.company_id", record.retail_company_id.id or "")
            params.set_param("retail_base.warehouse_id", record.retail_warehouse_id.id or "")
            params.set_param("retail_base.website_id", record.retail_website_id.id or "")
            params.set_param("retail_base.pos_config_id", record.retail_pos_config_id.id or "")
            params.set_param("retail_base.currency_id", record.retail_currency_id.id or "")
            params.set_param("retail_base.language_code", record.retail_language_code or "ar_SY")
