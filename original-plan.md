# Odoo 19 Original Plan

## Goal
Build a simplified Odoo 19 retail setup that supports:
- Website sales
- POS sales
- Shared product catalog
- Central real-time inventory
- Pickup-only website orders
- Cash on pickup for phase 1
- Invoice generation only when explicitly requested
- Arabic-first UX for Syria with SYP and customized print formats

## Core Business Decisions
- Use one Odoo database, one company, and preferably one branch/warehouse in phase 1.
- Website and POS share the same products and stock.
- Website orders reserve stock immediately when confirmed.
- Pickup orders are fulfilled later through stock validation at collection time.
- POS sales reduce stock immediately on sale completion.
- Checkout remains minimal: name, email, phone.
- Legal invoicing is supported only for customers who request an invoice.

## Required Odoo Apps
- Contacts
- Sales
- Website
- eCommerce (`website_sale`)
- Inventory
- POS
- Accounting / Invoicing
- Purchase
- Barcode
- Product Expiry / Lots
- `website_sale_stock`

## Custom Module Strategy
- `retail_base`: common settings, simplified menus, shared configuration.
- `retail_checkout_simple`: generic version of the current checkout simplification.
- `retail_pickup_only`: pickup-only website flow and order wording.
- `retail_cash_on_pickup`: manual offline payment method for website orders.
- `retail_invoice_request`: optional invoice request flow and extra billing capture.
- `retail_pos_simple`: simplified POS behavior and configuration helpers.
- `retail_owner_dashboard`: owner dashboard and quick actions.
- `retail_l10n_sy`: Syrian defaults, Arabic labels, SYP defaults, local formatting.
- `retail_print_formats`: Arabic invoice and receipt layouts.

## What To Do With Current Module
Current module: `medical_shop_checkout`
- Keep it only as a prototype/reference.
- Do not continue with medical-specific naming.
- Extract its logic into a generic retail module.
- Separate concerns: checkout simplification, pickup workflow, localization.

## Functional Design
### Website
- Public storefront with shared catalog.
- Minimal checkout form: name, email, phone.
- No delivery shipping in phase 1.
- Payment option: cash on pickup only.
- Optional flag: customer requests invoice.
- Order confirmation reserves stock immediately.

### POS
- Shared product catalog with website.
- Shared central stock.
- Simplified POS configuration and receipt output.
- Stock deducted on finalized sale.
- Prefer online-first operation to preserve stock accuracy.

### Inventory
- Single source of truth for stock.
- Website confirmation creates reservation.
- Pickup completion validates stock move.
- POS consumes from the same warehouse/location model.
- Enable barcode, lots, and expiry only where operationally needed.

### Accounting
- No invoice by default.
- Invoice created only on request.
- Billing details may be enriched by staff before invoice posting.
- Cash on pickup recorded with simple operational flow first.

### Localization
- Arabic interface only for phase 1.
- SYP as primary currency.
- Arabic invoice and receipt formatting.
- Review Odoo localization gaps for Syrian legal/accounting needs.

## Product And Inventory Governance
- Product creation, pricing, barcode changes, and website publication must be restricted to authorized back-office staff.
- Products should be explicitly classified as website + POS, POS-only, or internal-only.
- Barcode policy must prevent duplicates and define whether barcode is mandatory for POS items in phase 1.
- Units of measure must be consistent across website, POS, and inventory, including whether fractional quantities are allowed.
- Lots and expiry should be enabled only for products that operationally require tracking.
- Stock adjustments must define who can record damaged, expired, lost, or returned goods and which locations/reasons are used.
- Pickup reservations must define how long stock stays reserved, when no-show orders are canceled, and how stock is released.
- Returns and refunds must define whether goods go back to sellable stock or to an inspection/damaged flow.

## Dashboard Scope
Owner dashboard should focus on:
- Today sales
- Website orders awaiting pickup
- POS sales today
- Low stock products
- Expiring products/lots
- Pending accounting actions
- Top-selling products
- Quick links to products, orders, inventory, POS, invoices

## Implementation Phases
### Phase 0 - Audit
- Review installed apps, warehouse config, currency config, languages, and current customizations.
- Verify how Odoo 19 currently handles stock reservation, POS stock updates, and invoice flow.
- Confirm whether Syrian localization exists out of the box or needs custom support.

### Phase 1 - Baseline Configuration
- Install required apps.
- Configure one company, one warehouse, and stock locations.
- Enable Arabic and SYP defaults.
- Configure products, categories, units, barcode, lots, and expiry settings.

### Phase 2 - Generic Checkout Module
- Replace `medical_shop_checkout` with `retail_checkout_simple`.
- Keep only name/email/phone in checkout.
- Make the checkout explicitly pickup-oriented.
- Avoid hidden behavior that breaks core order confirmation.

### Phase 3 - Pickup Reservation Flow
- Ensure confirmed website orders reserve stock immediately.
- Create a clear pickup operation flow for store staff.
- Expose pending pickups in sales/inventory/dashboard.

### Phase 4 - Cash On Pickup
- Add the website payment method for offline/manual collection.
- Define clear order states and store-owner actions.
- Keep manual bank transfer for a later phase.

### Phase 5 - Invoice On Request
- Add `invoice requested` behavior on website/POS where needed.
- Let staff capture additional billing fields only when required.
- Ensure invoice generation works without forcing complex checkout for everyone.

### Phase 6 - POS Simplification
- Simplify POS settings, screens, and receipt output.
- Keep integration with shared stock and shared products.
- Validate behavior for barcode and lot/expiry where applicable.

### Phase 7 - Dashboard Simplification
- Simplify owner-facing menus and home actions.
- Add KPIs and operational shortcuts.

### Phase 8 - Arabic Print Formats
- Customize invoice and receipt templates.
- Validate Arabic text layout, totals, currency rendering, and print readability.

### Phase 9 - Hardening And Testing
- Test stock reservations across website and POS.
- Test pickup completion flow.
- Test invoice-request flow.
- Test Arabic UI and print outputs.
- Test barcode, lots, and expiry scenarios.

## Main Risks
- Minimal checkout may conflict with legal/accounting expectations if invoice data is needed later.
- POS offline usage can weaken real-time stock accuracy.
- Syrian localization may need custom work beyond default Odoo setup.
- Lots/expiry in POS increase operational complexity.

## Acceptance Criteria
- Website and POS use one shared catalog.
- Inventory remains accurate across both channels.
- Website order confirmation reserves stock immediately.
- Pickup orders can be completed later without losing reservation integrity.
- Customers can buy with minimal checkout fields.
- Invoices are generated only when requested.
- Arabic/SYP experience works correctly in UI and printouts.

## Recommended First Build Order
1. Audit current Odoo setup.
2. Finalize app installation/configuration baseline.
3. Generalize the current checkout module.
4. Implement pickup reservation flow.
5. Add cash on pickup.
6. Add invoice-on-request workflow.
7. Simplify POS.
8. Build owner dashboard.
9. Finalize Arabic print formats and testing.