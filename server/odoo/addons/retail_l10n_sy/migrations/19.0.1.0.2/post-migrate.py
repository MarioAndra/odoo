import odoo

from odoo.addons.retail_l10n_sy.hooks import _init_retail_defaults


def migrate(cr, version):
    env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
    _init_retail_defaults(env)
