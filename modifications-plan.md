# Odoo 19 Modifications Plan

## Objective
Implement a simplified retail Odoo 19 setup for Syria with:
- Website shop
- POS
- Shared catalog
- Shared central inventory
- Pickup-only web orders
- Cash on pickup only in phase 1
- Invoice only on request
- Arabic-first UI and SYP currency

## Working Rules
- Reuse standard Odoo behavior whenever possible.
- Avoid direct core edits unless no extension point exists.
- Build generic retail modules, not medical-specific modules.
- Keep phase 1 limited to one company, one branch, one warehouse.
- Preserve real-time stock consistency between website and POS.

## Existing Custom Code
- Current addon: `medical_shop_checkout`
- Action: treat it as a prototype only.
- Refactor its checkout simplification into a generic addon named `retail_checkout_simple`.

## Required Apps
Install and configure:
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
- lot/expiry related inventory features if available in current Odoo app set

## Custom Modules To Build
1. `retail_base`
Purpose: shared settings, menu cleanup, store config, common helpers.

2. `retail_checkout_simple`
Purpose: simplify website checkout to `name`, `email`, `phone`.
Tasks:
- Generalize code from `medical_shop_checkout`
- Remove medical-specific naming
- Keep extension-based implementation only

3. `retail_pickup_only`
Purpose: enforce pickup-only website flow.
Tasks:
- Remove delivery/shipping options from website flow
- Update wording to pickup language
- Ensure confirmed order creates stock reservation

4. `retail_cash_on_pickup`
Purpose: add simple offline/manual website payment method.
Tasks:
- Create payment option for cash on pickup
- Set clear order/payment states for staff follow-up

5. `retail_invoice_request`
Purpose: issue invoices only when requested.
Tasks:
- Add `invoice_requested` flag on website checkout and/or sales order
- Allow staff to enter extra billing fields only when needed
- Do not force full billing data for all customers

6. `retail_pos_simple`
Purpose: simplify POS UX while keeping shared stock/catalog.
Tasks:
- Keep POS linked to same products and warehouse logic
- Simplify receipt output and unnecessary options

7. `retail_owner_dashboard`
Purpose: simplify owner-facing backend views.
Tasks:
- Show today sales, low stock, pending pickups, expiring items, quick links

8. `retail_l10n_sy`
Purpose: Syria-oriented defaults.
Tasks:
- Arabic-first labels/settings
- SYP defaults
- local formatting adjustments as needed

9. `retail_print_formats`
Purpose: Arabic invoice and receipt templates.

## Product And Inventory Governance
- Restrict product creation, price updates, barcode edits, and website publication to authorized staff.
- Classify products as website + POS, POS-only, or internal-only.
- Define whether barcode is mandatory for POS items and prevent duplicate barcodes.
- Keep units of measure aligned across website, POS, and stock, including fractional quantity rules.
- Enable lots/expiry only for products that truly require tracking in phase 1.
- Define who can perform stock adjustments and how damaged, expired, lost, and returned goods are recorded.
- Define pickup reservation duration, no-show cancellation, and stock release rules.
- Define how refunds and returns affect stock: sellable return, inspection, or damaged flow.

## Execution Order
### Phase 0 - Audit
- Inspect installed apps and current Odoo config
- Verify warehouse, stock routes, currency, language, taxes
- Confirm how website order confirmation currently affects reservations

### Phase 1 - Baseline Setup
- Configure one company and one warehouse
- Enable Arabic and SYP
- Configure products, categories, barcode, lots, expiry where needed

### Phase 2 - Replace Current Checkout Module
- Create `retail_checkout_simple`
- Migrate logic from `medical_shop_checkout`
- Keep old addon disabled or archived after migration

### Phase 3 - Pickup Flow
- Implement pickup-only checkout
- Ensure confirmed website order reserves stock immediately
- Ensure pickup completion validates stock later

### Phase 4 - Cash On Pickup
- Add manual/offline payment choice for website
- Keep manual bank transfer out of phase 1

### Phase 5 - Invoice On Request
- Add invoice-request workflow
- Add back-office enrichment flow for billing details

### Phase 6 - POS Simplification
- Simplify POS without breaking shared stock logic
- Validate sale completion deducts stock immediately

### Phase 7 - Dashboard And Printouts
- Add owner dashboard
- Customize Arabic invoice and receipt templates

### Phase 8 - Testing
Test these scenarios end to end:
- website order reserves stock
- pickup completion validates stock move
- POS sale deducts same stock pool
- low stock behavior on website
- invoice requested vs not requested
- Arabic UI rendering
- SYP totals and print formatting
- barcode and expiry flows if enabled
- product visibility rules across website and POS
- duplicate barcode prevention and UoM consistency
- reservation expiration and return-to-stock behavior

## Acceptance Criteria
- Website and POS share one product catalog
- Website and POS share one inventory truth
- Website confirmation reserves stock immediately
- POS sale reduces stock immediately
- Checkout uses only `name`, `email`, `phone`
- Invoice is optional and only created on request
- Arabic and SYP work in UI and printouts

## Deliverables Expected From AI Assistant
- Updated module structure
- New generic retail addons
- Migration away from `medical_shop_checkout`
- Config notes for required Odoo apps
- Test checklist for stock, POS, website, invoicing, and Arabic printouts