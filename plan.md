# Odoo 19 Retail Implementation Plan

This document consolidates the content of `original-plan.md` and `modifications-plan.md` into a single execution-oriented plan.

The project goal is to build a simplified Odoo 19 retail setup for Syria with:
- Website shop
- POS
- Shared product catalog
- Shared central inventory
- Pickup-only website orders
- Cash on pickup in phase 1
- Invoice only on request
- Arabic-first UI and SYP currency
- Owner dashboard

## Phase 1: Direct Implementation Tasks

These tasks are clear enough to start immediately and do not require additional strategy decisions before execution.

### Baseline Platform Setup
- Audit the current Odoo 19 instance, installed apps, and existing customizations.
- Verify current warehouse, stock routes, currency, language, and tax configuration.
- Confirm current behavior of website order confirmation, stock reservation, POS stock updates, and invoice flow in the existing instance.
- Install and configure the required apps:
  - `contacts`
  - `sale_management`
  - `website`
  - `website_sale`
  - `website_sale_stock`
  - `stock`
  - `point_of_sale`
  - `account`
  - `purchase`
  - `barcodes`
- Configure a baseline setup for one company, one branch, and one warehouse for phase 1.
- Enable Arabic and SYP defaults in the system configuration.

### Module And Codebase Restructuring
- Treat `medical_shop_checkout` as a prototype/reference only.
- Create a generic replacement module named `retail_checkout_simple`.
- Remove medical-specific naming from the new implementation.
- Keep all new development extension-based and avoid direct core edits unless no extension point exists.
- Separate concerns across new retail modules:
  - `retail_base`
  - `retail_checkout_simple`
  - `retail_pickup_only`
  - `retail_cash_on_pickup`
  - `retail_invoice_request`
  - `retail_pos_simple`
  - `retail_owner_dashboard`
  - `retail_l10n_sy`
  - `retail_print_formats`

### Product And Catalog Setup
- Create and configure products, categories, pricing, barcode values, and units of measure.
- Classify products as:
  - website + POS
  - POS-only
  - internal-only
- Restrict product creation, price changes, barcode edits, and website publication to authorized back-office staff.
- Publish website-eligible products to the shared storefront.
- Ensure website and POS use the same shared product catalog.

### Inventory And Stock Foundation
- Configure one shared warehouse/location model as the source of truth for stock.
- Ensure website and POS use the same stock pool.
- Configure stock locations and stock movement flow for the retail setup.
- Enable lots and expiry tracking only where operationally needed.
- Define and configure stock adjustment reasons/locations for damaged, expired, lost, and returned goods.
- Validate that website confirmation reserves stock immediately.
- Validate that pickup completion performs the stock validation later.
- Validate that POS sales deduct stock immediately on finalized sale.

### Website Sales Implementation
- Build the public storefront on top of standard Odoo website/eCommerce apps.
- Implement a minimal checkout that only uses:
  - `name`
  - `email`
  - `phone`
- Remove delivery/shipping options from the website checkout flow.
- Make the website checkout explicitly pickup-oriented.
- Keep the implementation compatible with core order confirmation and reservation logic.

### Pickup-Only Workflow
- Build `retail_pickup_only` to enforce pickup-only website ordering.
- Update website wording and labels to reflect pickup instead of shipping.
- Ensure confirmed website orders create stock reservations.
- Expose pending pickup orders in sales, inventory, and dashboard views.
- Create a clear staff-facing pickup completion flow.

### Cash On Pickup Implementation
- Build `retail_cash_on_pickup`.
- Add a simple manual/offline website payment method for cash on pickup.
- Exclude manual bank transfer from phase 1.
- Record and display clear order/payment states for staff follow-up.

### Invoice-On-Request Implementation
- Build `retail_invoice_request`.
- Add an `invoice_requested` behavior on website checkout and/or the sales order.
- Avoid invoice generation by default.
- Allow staff to enrich billing information only when the customer requests an invoice.
- Ensure invoice generation works without forcing full billing data for every customer.

### POS Simplification
- Build `retail_pos_simple`.
- Keep POS linked to the same products and warehouse logic as the website.
- Simplify POS settings, screens, and receipt output where possible without breaking stock integration.
- Validate barcode behavior in POS where applicable.
- Validate lot/expiry behavior in POS where applicable.

### Owner Dashboard
- Build `retail_owner_dashboard`.
- Simplify owner-facing menus and home actions.
- Add dashboard widgets/shortcuts for:
  - today sales
  - website orders awaiting pickup
  - POS sales today
  - low stock products
  - expiring products/lots
  - pending accounting actions
  - top-selling products
  - quick links to products, orders, inventory, POS, and invoices

### Localization And Printouts
- Build `retail_l10n_sy` for Syria-oriented defaults.
- Configure Arabic-first labels and settings.
- Configure SYP as the primary currency.
- Apply local formatting adjustments where needed.
- Build `retail_print_formats`.
- Customize invoice and receipt templates for Arabic output.
- Validate Arabic text layout, totals, currency rendering, and print readability.

### Testing And Hardening
- Test website order creation and stock reservation.
- Test pickup completion and stock move validation.
- Test POS sale completion against the same stock pool.
- Test low-stock behavior on the website.
- Test invoice-requested versus not-requested scenarios.
- Test Arabic UI rendering.
- Test SYP totals and print formatting.
- Test barcode and expiry flows where enabled.
- Test product visibility rules across website and POS.
- Test duplicate barcode prevention.
- Test units-of-measure consistency.
- Test reservation expiration and return-to-stock behavior after implementation.

## Phase 2: Discussion-Required Tasks

These tasks should be discussed before implementation because they involve policy choices, multiple implementation paths, or unclear operational rules.

### Product Governance Decisions
- Decide whether barcode is mandatory for all products or only for POS items.
- Decide whether duplicate barcode prevention is enforced at the database level, application level, or operational policy level.
- Decide whether fractional quantities are allowed, and for which product types.
- Decide which products should be tracked by lot/expiry in phase 1 versus deferred to later phases.
- Decide the exact approval model for product creation, price edits, and website publication.

### Inventory And Reservation Policy Decisions
- Decide how long pickup reservations remain active before expiration.
- Decide what happens to no-show pickup orders.
- Decide how reserved stock is released when orders are canceled or expired.
- Decide how returns are classified:
  - back to sellable stock
  - inspection
  - damaged
- Decide how refunds should affect stock in website and POS scenarios.
- Decide whether a separate pickup staging location is needed or whether the main stock location is enough for phase 1.

### POS Strategy Decisions
- Decide how far POS simplification should go:
  - UI cleanup only
  - workflow changes
  - receipt changes only
- Decide whether POS should support offline usage in phase 1 or remain strictly online-first.
- Decide the POS operational policy for:
  - session opening/closing
  - cash control
  - refunds
  - cashier permissions
- Decide how much lot/expiry handling should be exposed inside POS for tracked items.

### Invoice And Accounting Policy Decisions
- Decide where the `invoice_requested` flag is captured:
  - website checkout only
  - sales order only
  - both website and POS
- Decide which additional billing fields staff must capture when invoice is requested.
- Decide whether invoice issuance is handled immediately at pickup/POS or later by accounting staff.
- Decide how cash-on-pickup payments should be represented in accounting for phase 1.
- Decide whether any Syrian legal/accounting requirements require custom localization beyond standard Odoo behavior.

### Dashboard Design Decisions
- Decide the exact KPI definitions for the owner dashboard.
- Decide which users can access the dashboard and whether data should differ by role.
- Decide whether dashboard data should be real-time, refreshed on load, or cached.
- Decide which quick actions are essential in phase 1 versus later phases.

### Localization Scope Decisions
- Decide whether the interface must be Arabic-only or Arabic-first with optional English access.
- Decide the depth of Syrian localization required for accounting and legal compliance.
- Decide whether print formats should include bilingual output or Arabic-only output.

### Architecture And Delivery Decisions
- Decide the final rollout sequence for the custom modules if dependencies require a different order than the current plan.
- Decide whether the existing `medical_shop_checkout` module will remain archived in the codebase or be fully removed after migration.
- Decide whether there will be a separate custom addons repository structure for deployment.
- Decide the deployment/operations model for environments outside the current local machine.

### Roles, Permissions, And Operations
- Decide the final user roles involved in the retail operation:
  - owner
  - cashier
  - inventory staff
  - accounting staff
  - website manager
- Decide the access rights for each role across products, pricing, inventory, POS, invoicing, and dashboard access.
- Decide who is responsible for stock adjustments, invoice completion, and pickup fulfillment in daily operations.

### Open Risks To Resolve
- Confirm how to handle minimal checkout when later legal/accounting data is required for invoicing.
- Confirm whether POS offline usage is acceptable given the requirement for accurate shared stock.
- Confirm whether Syrian localization gaps require custom accounting or reporting work in phase 1.
- Confirm whether lots/expiry in POS should be included immediately or delayed because of operational complexity.

## Suggested Next Step

Start Phase 1 with:
- environment audit
- required app verification
- baseline warehouse and localization setup
- migration from `medical_shop_checkout` to `retail_checkout_simple`

Before building the remaining modules, hold a short discussion to close the Phase 2 decisions around:
- reservation policy
- invoice policy
- POS operating model
- dashboard KPI definitions
- Syrian localization scope
