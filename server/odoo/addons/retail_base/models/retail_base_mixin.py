from odoo import api, models


class RetailBaseMixin(models.AbstractModel):
    _name = "retail.base.mixin"
    _description = "Retail Base Mixin"

    @api.model
    def _retail_get_param(self, key, default=False):
        return self.env["ir.config_parameter"].sudo().get_param(key, default)

    @api.model
    def _retail_int_param(self, key):
        value = self._retail_get_param(key)
        return int(value) if value else False

    @api.model
    def _retail_get_foundation_config(self):
        return {
            "company_id": self._retail_int_param("retail_base.company_id"),
            "warehouse_id": self._retail_int_param("retail_base.warehouse_id"),
            "website_id": self._retail_int_param("retail_base.website_id"),
            "pos_config_id": self._retail_int_param("retail_base.pos_config_id"),
            "currency_id": self._retail_int_param("retail_base.currency_id"),
            "language_code": self._retail_get_param("retail_base.language_code", "ar_SY"),
        }
