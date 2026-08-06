def post_init_hook(env):
    """Bootstrap the Syria retail defaults on first install.

    Runs at install time on any fresh database. The same idempotent setup is
    also applied to already-installed databases through the 19.0.1.0.1
    migration, so pulling this repo onto a new machine reproduces the same
    state whether the module is installed or upgraded.
    """
    _init_retail_defaults(env)


def _init_retail_defaults(env):
    """Idempotent Syria retail one-time setup, shared by the install hook and
    the migrations.

    Safe to run on any database at any time (fresh install or existing, any
    machine): every step either fills a missing value or re-applies the same
    target value.

    - Records the retail foundation parameters that the rest of the stack
      relies on, only filling values that are not set yet.
    - Pins the website to Arabic-only: default language and only active
      frontend language is ar_SY.
    - Renames the default POS config to Arabic (only when it still has the
      stock name "Shop").
    - Sets staff/internal users to ar_SY so POS and backend chrome render
      Arabic/RTL; new users created later still need lang=ar_SY manually.
    """
    params = env['ir.config_parameter']
    ar_sy = env.ref('base.lang_ar_SY')

    company = env['res.company'].search([], limit=1)
    website = env['website'].search([], limit=1)
    pos_config = env['pos.config'].search([], limit=1)
    warehouse = env['stock.warehouse'].search([], limit=1)
    currency = env['res.currency'].search([('name', '=', 'SYP')], limit=1)

    defaults = {
        'retail_base.company_id': company.id,
        'retail_base.website_id': website.id,
        'retail_base.pos_config_id': pos_config.id,
        'retail_base.warehouse_id': warehouse.id,
        'retail_base.currency_id': currency.id or company.currency_id.id,
        'retail_base.language_code': 'ar_SY',
    }
    for key, value in defaults.items():
        if not params.get_param(key):
            params.set_param(key, str(value) if value else '')

    if website:
        website.write({
            'default_lang_id': ar_sy.id,
            'language_ids': [ar_sy.id],
        })

    if pos_config and pos_config.name == 'Shop':
        pos_config.name = 'متجر البيع'

    staff = env['res.users'].search([
        ('share', '=', False),
        ('active', '=', True),
    ])
    staff.write({'lang': 'ar_SY'})
