from odoo import models

from odoo.addons.base.models.res_lang import LangDataDict


class ResLang(models.Model):
    _inherit = 'res.lang'

    def _get_frontend(self):
        """Force a single frontend language for the Arabic-only retail storefront.

        The storefront must never offer a language switcher or serve English to
        visitors. This only affects frontend requests; backend language handling
        is untouched so staff keep their own language (en_US by default).

        NOTE (deferred, see translations-implementation-report.md finding #1):
        this override is instance-global — it constrains *every* website on the
        database, not just the retail one. Safe today because there is a single
        website; revisit before a second website or an English storefront is
        added. Scope it to the current website (e.g. via website_id) at that
        point.
        """
        frontend = super()._get_frontend()
        if not frontend:
            return frontend
        retail_lang = self.env['ir.config_parameter'].sudo().get_param(
            'retail_base.language_code', 'ar_SY'
        )
        if len(frontend) > 1 and retail_lang in frontend:
            return LangDataDict({retail_lang: frontend[retail_lang]})
        return frontend
