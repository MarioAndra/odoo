# Sprint 1 Report

This report documents the completed Sprint 1 work for the Odoo 19 retail project.

Sprint 1 scope only:
- audit the existing project
- review the `medical_shop_checkout` prototype
- create the full addon structure for future retail modules
- configure the baseline retail environment without adding new business behavior
- implement `retail_base` only
- prepare website and POS extension structures only

Excluded from Sprint 1:
- website checkout customization
- pickup workflow
- cash on pickup workflow
- invoice request workflow
- owner dashboard business logic
- POS business logic changes

## 1. Environment Audit

### Database Used
- Database: `odoo`

### Installed Applications And Core Functional Modules
Required retail-related apps confirmed installed after Sprint 1:
- `contacts`
- `sale_management`
- `website`
- `website_sale`
- `website_sale_stock`
- `stock`
- `point_of_sale`
- `account`
- `barcodes`
- `purchase`

Additional installed modules already present in the database include:
- delivery and payment related modules
- project and HR related modules
- spreadsheet dashboard modules
- several standard website_sale and POS supporting modules

### Existing Custom Addons Before Sprint 1
Before Sprint 1, the only custom addon in the active addons path was:
- `medical_shop_checkout`

### Warehouse Configuration
- Company count: `1`
- Warehouse count: `1`
- Warehouse:
  - `My Company` (`WH`)

### Website Configuration
- Website count: `1`
- Website:
  - `My Website`
- Website default language before Sprint 1 baseline:
  - `en_US`
- Website default language after Sprint 1 baseline:
  - `ar_SY`

### POS Configuration
- POS config count: `1`
- POS config:
  - `Medical Shop POS`

### Inventory Configuration
- Shared stock model already fits the phase-1 target:
  - one company
  - one warehouse
  - one shared inventory source
- No custom stock logic was added in Sprint 1.

### Languages
Active languages:
- `ar_SY`
- `en_US`

### Currency
Before Sprint 1:
- Active currency: `USD`

After Sprint 1:
- Active currencies:
  - `USD`
  - `SYP`

Important note:
- `SYP` was activated successfully.
- The company accounting currency remains `USD`.
- Odoo blocked changing the company currency to `SYP` because existing journal items already exist.
- This is a standard Odoo accounting safeguard, not a custom project limitation.

### Taxes
Detected active taxes include:
- `15%`
- `0% Exports`
- `0% Imports`

These were audited only.
No tax logic was changed in Sprint 1.

### Payment Providers
Existing providers were audited only.
Enabled providers currently include:
- `Wire Transfer`
- `Cash on Delivery`

All other standard providers remain disabled.
Sprint 1 did not add or change payment behavior.

### Delivery Methods
Existing delivery methods were audited only.
Active delivery method currently includes:
- `Standard delivery`

Sprint 1 did not change delivery behavior.

## 2. Prototype Review: `medical_shop_checkout`

### What Can Be Reused Later
- The controller override pattern is reusable:
  - override only the minimal required checkout field methods
- The XML inheritance approach is reusable:
  - view inheritance with targeted `xpath`
  - no direct copy of full Odoo checkout templates
- The principle of keeping checkout validation aligned with visible fields is reusable.

### What Should Be Discarded Later
- The medical-specific module name:
  - `medical_shop_checkout`
- The medical-specific record and class naming.
- The current implementation as the long-term module identity.

### What Will Later Migrate Into `retail_checkout_simple`
- The minimal-checkout concept:
  - `name`
  - `email`
  - `phone`
- The idea of limiting mandatory checkout validation to visible fields only.
- The template inheritance approach for hiding or removing checkout address fields.

### What Was Not Modified In Sprint 1
- The prototype addon was reviewed only.
- No code changes were made to `medical_shop_checkout`.

## 3. Addon Structure Created

The following addon skeletons were created:
- `retail_base`
- `retail_checkout_simple`
- `retail_pickup_only`
- `retail_cash_on_pickup`
- `retail_invoice_request`
- `retail_pos_simple`
- `retail_owner_dashboard`
- `retail_l10n_sy`
- `retail_print_formats`

### Installation State After Sprint 1
- Installed:
  - `retail_base`
- Created but intentionally left uninstalled as Sprint 1 skeletons only:
  - `retail_checkout_simple`
  - `retail_pickup_only`
  - `retail_cash_on_pickup`
  - `retail_invoice_request`
  - `retail_pos_simple`
  - `retail_owner_dashboard`
  - `retail_l10n_sy`
  - `retail_print_formats`

## 4. `retail_base` Implementation

### Implemented In Sprint 1
- shared foundation module manifest and dependencies
- common helper mixin for reading baseline retail configuration
- `res.config.settings` extension for retail foundation settings
- curated retail backend menu tree
- website template inheritance hook
- frontend and backend placeholder asset files

### Included Settings Fields
`retail_base` now prepares baseline configuration storage for:
- retail company
- retail warehouse
- retail website
- retail POS config
- retail currency
- retail language

### Menu Organization Implemented
The new `Retail` top-level menu provides curated navigation for:
- Catalog
- Sales
- Inventory
- Warehouses
- Website
- POS
- Purchases
- Accounting
- Settings

Important note:
- Sprint 1 focused on safe reorganization through curated navigation.
- No risky global removal of standard Odoo menus was applied.
- This preserves standard Odoo behavior while simplifying access for the retail project.

## 5. Website Theme Structure Prepared

Prepared in Sprint 1:
- frontend asset placeholders
- frontend SCSS placeholder
- frontend JS placeholder
- template inheritance hook on `website.layout`

What was not done:
- no redesign
- no checkout customization
- no business logic

## 6. POS Extension Structure Prepared

Prepared in Sprint 1:
- `retail_pos_simple` addon skeleton
- POS asset bundle placeholder
- POS JS placeholder
- POS SCSS placeholder

What was not done:
- no POS workflow changes
- no POS screen behavior changes
- no pricing or stock logic changes

## 7. Baseline Configuration Applied

Completed baseline work:
- verified one company setup
- verified one warehouse setup
- verified one website setup
- verified one POS setup
- activated `SYP`
- kept `ar_SY` active
- changed website default language to `ar_SY`
- installed `purchase`
- installed `retail_base`
- stored retail foundation settings in config parameters

Partially blocked by standard Odoo safeguard:
- changing company currency from `USD` to `SYP`
- reason:
  - existing journal items already exist in the database

## 8. Completed Task Checklist

Completed:
- audited installed applications
- audited existing custom addons
- audited warehouse configuration
- audited website configuration
- audited POS configuration
- audited inventory baseline
- audited languages
- audited currency setup
- audited taxes
- audited payment providers
- audited delivery methods
- reviewed `medical_shop_checkout`
- documented reuse/discard/migration guidance
- created all planned addon skeletons
- implemented `retail_base`
- added curated retail navigation
- prepared website theme structure
- prepared POS extension structure
- applied safe Sprint 1 baseline configuration

Not implemented by design:
- checkout simplification logic in new modules
- pickup logic
- cash on pickup behavior
- invoice-request behavior
- owner dashboard behavior
- POS business logic changes

## 9. Files Of Primary Interest

### Project Docs
- `plan.md`
- `original-plan.md`
- `modifications-plan.md`
- `sprint1-report.md`

### Prototype Reviewed
- `server/odoo/addons/medical_shop_checkout/__manifest__.py`
- `server/odoo/addons/medical_shop_checkout/controllers/main.py`
- `server/odoo/addons/medical_shop_checkout/views/website_sale_templates.xml`

### Sprint 1 Foundation
- `server/odoo/addons/retail_base/__manifest__.py`
- `server/odoo/addons/retail_base/models/retail_base_mixin.py`
- `server/odoo/addons/retail_base/models/res_config_settings.py`
- `server/odoo/addons/retail_base/views/res_config_settings_views.xml`
- `server/odoo/addons/retail_base/views/retail_base_menus.xml`
- `server/odoo/addons/retail_base/views/retail_base_templates.xml`

### Sprint 1 Placeholders
- `server/odoo/addons/retail_pos_simple/__manifest__.py`
- `server/odoo/addons/retail_pos_simple/static/src/js/retail_pos_simple.js`
- `server/odoo/addons/retail_pos_simple/static/src/scss/retail_pos_simple.scss`

## 10. Sprint 1 Outcome

Sprint 1 is complete as a foundation sprint:
- the project was audited
- the prototype was reviewed
- the retail addon structure now exists
- `retail_base` is installed
- the backend now has curated retail navigation
- website and POS extension points are prepared
- future sprint modules remain empty shells without business logic

This keeps the implementation aligned with the project rules:
- no core Odoo edits
- no Sprint 2+ logic introduced
- standard Odoo behavior preserved wherever possible
