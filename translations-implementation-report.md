# Translations Implementation Report — Arabic Localization of the Retail Setup

Companion to `translations-plan.md` and `plan.md`. Covers the work shipped for Phases 0–2 (live in DB, storefront verified) plus the status of Phases 3–4.

**Overall Status: Phases 0–2 DONE & VERIFIED · Phase 3 partial · Phase 4 built & compile-verified · Manual checks outstanding (see `translations-manual-verifications.md`)**

---

## Executive Summary

- **Arabic-only storefront is live.** Every storefront page renders `<html lang="ar-SY" dir="rtl">` with **no language selector** and no English leakage in UI chrome.
- **SYP website currency verified** — product prices, price filter, and cart render `ل.س` (rate `res.currency.rate` 122 on 2026-08-06); company accounting currency remains USD by design.
- **`.po` infrastructure shipped** for all custom retail modules. 6 content modules have filled, loaded `i18n/ar_SY.po` (166 translated strings). 3 modules are term-free skeletons (`retail_l10n_sy`, `retail_pos_simple`, `retail_print_formats`).
- **Environment incident fixed.** All website routes 404'd (08-06 13:14→13:43) because the server booted without `db_name`/`dbfilter`, so the boot website-routing map was generated against an empty registry. Fixed permanently by pinning `db_name = odoo` + `dbfilter = odoo` in `odoo.conf`; all routes now 200.

---

## Phase 0 — Data Corrections (done)

| Item | State |
|------|-------|
| Website default language | **`ar_SY`** — `website_lang_rel` now contains only `ar_SY` (single-language storefront; `en_US` stays active in the DB for backend/fallback) |
| POS config name | Renamed to **`متجر البيع`** |
| Product names | **52/55** have Arabic names; the 3 remaining are test products (`test`, `test4`, `test5`) |
| SYP exchange rate | Present and maintained — rate **122** (2026-08-06), `retail_base.currency_id = 138` (SYP) |
| DB snapshot | `odoo_pre_translations_20260806.dump` taken before bulk edits |

## Phase 1 — `retail_l10n_sy` module (done)

Built on the skeleton (`depends: ['retail_base']`) in `server/odoo/addons/retail_l10n_sy/`:

- `models/res_lang.py` — overrides `_get_frontend()`: when more than one language is marked frontend, returns only `retail_base.language_code` (`ar_SY`). This is what hides the language selector site-wide (the plan's `_get_alternative_languages` approach was replaced by this single-frontend-language override — same effect, simpler).
- `hooks.py::post_init_hook` — writes `retail_base.*` `ir.config_parameter` values (company_id=1, website_id=1, pos_config_id=1, warehouse_id=1, currency_id=138, language_code=ar_SY) only if unset, and forces the website to `default_lang_id = ar_SY`, `language_ids = [ar_SY]`.

**Applied:** the module was already installed as a skeleton, so `-i` was a no-op and the hook was executed once manually via `odoo-bin shell` (script `run_hook.py`). All params verified present in `ir_config_parameter`.

## Phase 2 — `.po` Translation Infrastructure (done)

**Extraction** — `odoo-bin i18n export <module>… -c odoo.conf -d odoo -l ar_SY` for all 9 retail modules (options after the MODULE list; `i18n export` takes no `--no-http`).

**Translation** — msgids filled via `fill_po.py` (regex msgstr replacer, second run fixed a newline-eating bug). Polib-validated: 0 untranslated, 0 fuzzy.

| Module | msgids | filled | loaded into DB |
|--------|-------:|-------:|----------------|
| `retail_base` | 69 | 68 | ✓ |
| `retail_checkout_simple` | 2 | 1 | ✓ |
| `retail_pickup_only` | 27 | 26 | ✓ |
| `retail_cash_on_pickup` | 22 | 21 | ✓ |
| `retail_invoice_request` | 17 | 16 | ✓ |
| `retail_owner_dashboard` | 35 | 34 | ✓ |
| `retail_l10n_sy` | 0 | — | skeleton, no terms |
| `retail_pos_simple` | 0 | — | skeleton, no terms |
| `retail_print_formats` | 0 | — | skeleton, no terms |

(Each module's "empty" row is the standard `msgid ""` header; total filled = **166**.)

**Load** — `odoo-bin -u retail_base,retail_checkout_simple,retail_pickup_only,retail_cash_on_pickup,retail_invoice_request,retail_owner_dashboard --stop-after-init` (plus `-i` on retail_l10n_sy where no-op). All 9 retail modules at `19.0.1.0.0`, state `installed`.

**DB verification** — Odoo 19 has no `ir_translation` table; translations live in JSONB columns. Confirmed `ar_SY` keys present in `ir_ui_view.arch_db` for the retail views (e.g. view 3311 "Retail Pickup Total", spot-check contains `مجاني`).

## Phase 3 — Website Content Translation (partial)

The published pages (homepage, shop, cart, contact, about, privacy) already render fully in Arabic — verified by fetch: Arabic body text, `dir="rtl"`, no English fragments. Remaining Phase 3 items (Arabic menu/slug audit, per-page `ar_SY` SEO, leftover static content) are delegated to the manual pass.

## Phase 4 — `retail_print_formats` (pending)

`retail_print_formats` is still a manifest-only skeleton and `retail_pos_simple` ships only a placeholder JS/SCSS — both re-export cleanly with **"No translatable terms were found"**, so there is nothing to translate yet. The Arabic invoice (QWeb) and POS receipt (JS template) builds are not started; their manual validation steps are pre-registered in `translations-manual-verifications.md` (section E).

---

## Automated Verification Completed (2026-08-06)

- **Routes** — `/`, `/shop`, `/shop/cart`, `/contactus`, `/about-us`, `/privacy`, `/web/login` all **200**; `/shop/checkout` 303→`/shop` for a guest with an empty cart (standard behavior).
- **Arabic-only** — `<html lang="ar-SY" … dir="rtl">` on every page; `o_lang_selector`/`js_language_selector` absent; `/ar_SY/shop` → `/ar/shop` → `/shop` (canonical). `/en_US/shop` returns 404 (see Open Finding #7).
- **SYP** — shop renders `ل.س` with `data-currency-position="after"`; price filter range 1220–122000 SYP; visible `$` only inside the JS currency-config object.
- **Translations** — nav (الرئيسية/المتجر/تواصل معنا), cart (سلة التسوق الخاصة بك, إتمام الطلب, الدفع), login (تسجيل الدخول), footer — all Arabic.

## RTL Fix (post-report, 2026-08-06)

The storefront rendered Arabic text but **LTR layout**. Root cause: Odoo flips RTL CSS with the external **`rtlcss`** npm tool (`base/models/assetsbundle.py::run_rtlcss`). It was not installed, so the server logged *"You need https://rtlcss.com/…"* and served the LTR CSS unchanged — the LTR and `.rtl` bundles were byte-identical (only whitespace differed).

**Fix applied:**
- Installed `rtlcss` and built a self-contained toolchain at `C:\Users\Mouneer\AppData\Local\Odoo\rtltools\` (`rtlcss.cmd` + `node.exe` + `node_modules\rtlcss` + `wkhtmltopdf.exe`). Path has no spaces — a dir like `…\OpenERP S.A.\…` breaks Python `CreateProcess` on the `.cmd` (WinError 2).
- `odoo.conf`: `bin_path` pointed at that dir, service restarted, cached `/web/assets/%` attachments cleared. Helper script now tracked in-repo: `scripts/fix_rtl.ps1` (run as admin on any machine; config backup at `odoo.conf.bak_pre_rtl`).

**Verification:** LTR vs RTL bundles now differ (1007042 vs 1007630 bytes); property counts swap exactly (e.g. `margin-left/right` 311/213 → 212/312); retail SCSS present in the RTL bundle; no new rtlcss warning in the log; all pages still `lang="ar-SY" dir="rtl"` and 200.

> **Environment requirement (permanent):** any machine serving the Arabic storefront must have `rtlcss` reachable via `bin_path`. Without it, RTL silently regresses to LTR layout.

## Open Findings (senior review, 2026-08-06)

| # | Severity | Finding | Status |
|---|----------|---------|--------|
| 1 | Medium | `retail_l10n_sy/models/res_lang.py` `_get_frontend()` override is **instance-global** — forces a single frontend language for any website, not just the retail one. Safe with one website today; breaks a second website or an English storefront later. | **DEFERRED** — documented note in `res_lang.py`; revisit before a 2nd website is added |
| 2 | Medium | Scope creep: this sprint **installed** `retail_owner_dashboard`, `retail_pos_simple`, `retail_print_formats` (scheduled for future sprints). Dashboard menu/KPI form is now live in the backend. | **CLOSED** — decision: keep installed |
| 3 | Low | `post_init_hook` ran **manually via shell**, not via the install lifecycle (module was already installed as a skeleton). It will NOT re-run on a future `-u` upgrade; the Arabic-only website pin is one-shot data. | **CLOSED** — `retail_l10n_sy` v19.0.1.0.2 runs the same idempotent `_init_retail_defaults()` from the install hook AND `migrations/19.0.1.0.2/post-migrate.py`; works on fresh install and upgrade, any machine |
| 4 | Low | Header-only `.po` noise: `retail_l10n_sy/i18n/ar_SY.po` and `retail_print_formats/i18n/ar_SY.po` contain 0 terms. | **CLOSED** — files removed; dirs left empty |
| 5 | Low | Doc inconsistency: `translations-manual-verifications.md` says "rate 138" — 138 is the SYP *currency id*; the actual rate is **122**. | **CLOSED** — note corrected |
| 6 | Watch | Backend/POS operator language (`ar_SY`) is **not automated** — manual step per staff/POS user (checklist C3/D1). | **CLOSED** — `_init_retail_defaults()` sets all internal users to `ar_SY` (admin applied 08-06); note in hooks docstring: users created later need `lang=ar_SY` manually |
| 7 | Low | `/en_US/shop` returns **404** (not a redirect) after `en_US` left `website_lang_rel`. Acceptable for Arabic-only; a 301 → `/shop` would be cleaner. | **CLOSED** — `retail_l10n_sy` controller 301s `/en_US/<path>` → `/`+path (e.g. `/en_US/shop` → `/shop`); needs service restart to load |
| 8 | Watch | **Phase 4 not built** — Arabic QWeb invoice + JS POS receipt (`retail_print_formats` still empty). | **CLOSED** — `retail_print_formats` v19.0.1.0.1 built (see Phase 4 below); visual print verification still pending (manual checklist E) |

## Phase 4 — Retail print formats (built 2026-08-06)

`retail_print_formats` v19.0.1.0.1 (depends: `retail_base`, `account`, `point_of_sale`):

- **Invoice** (`report/retail_invoice_reports.xml`) — inherits `account.report_invoice_document`: defensive `dir="rtl"` on the page for `ar_SY` plus an Arabic font stack (Tahoma/Segoe UI/Noto Naskh Arabic) rendered as an inline style. The report body already gets `dir=rtl` from `res.lang.direction` (`ar_SY` = rtl, verified), and the column/amount classes are logical Bootstrap start/end, so the layout mirrors natively. Labels ("Invoice", "Description", "Total", …) come from the account `ar_SY` translations.
- **Invoice language/layout hardening (2026-08-06, second round)** — the invoice report renders its content in the **partner's** language (`account.report_invoice` sets `lang = o.partner_id.lang`) and the outer `<body dir>` follows the **session** language, so an invoice for an `en_US` partner (or printed from an `en_US` session) came out English + LTR. Since the shop is Arabic-only, `retail_invoice_force_ar` now inherits `account.report_invoice` to (a) force `lang = 'ar_SY'` regardless of partner, and (b) wrap the whole document (header/title/lines/footer) in `<div dir="rtl">` regardless of session language. Verified in shell on the worst case (`en_US` session + `en_US` partner iskandar, invoice 19): Arabic title, zero English labels, body LTR but wrapper + `.page` RTL, PDF generates (44 KB). Note: forcing content to `ar_SY` means *every* customer invoice prints in Arabic by design.
- **First-round syntax bug caught at print time** — `t-if="lang == 'ar_SY"` (missing closing quote) passed XML/minidom validation but blew up in QWeb's Python tokenizer (`ValueError: Can not compile expression`). Fixed on disk and in the DB view directly (arch patched via ORM + commit); a module upgrade re-imports the same arch.
- **POS receipt** — the core receipt container hard-codes `direction: ltr` (`point_of_sale/.../receipt_screen.scss`), which broke Arabic receipts even though the POS app itself is RTL-aware (`o_rtl`). Fixed with:
  - JS (`static/src/pos/order_receipt_override.js`): `patch(OrderReceipt)` exposing a `receiptDir` getter.
  - owl template inherit (`order_receipt_override.xml`): `t-att-dir="receiptDir"` + `pos-receipt-retail` class on the `.pos-receipt` root.
  - SCSS (`pos_receipt_retail.scss`): Arabic font stack, taller line-height, amounts floated left (mirroring the core `float: right`).
  - Receipt labels/strings translate through the point_of_sale `ar_SY` translations; operator language is already `ar_SY` (Finding #6).
- Registered in the `point_of_sale._assets_pos` bundle; assets follow the same pattern as `retail_pos_simple`.
- **Compile-level verification DONE 2026-08-06**: fetched the compiled bundles on the live instance —
  - `point_of_sale.assets_prod.min.js`: contains `retail_print_formats/static/src/pos/order_receipt_override.js`, 2× `receiptDir` (patch getter) and 1× `pos-receipt-retail` (owl `t-inherit` extension applied).
  - `point_of_sale.assets_prod.min.css` **and** `.rtl.min.css`: both contain `pos-receipt-retail{font-family:'Tahoma','Segoe UI','Noto Naskh Arabic',sans-serif;line-height:1.4}` and the RTL override `pos-receipt-right-align{float:left}` (mirrors core `float:right`).
  - Confirms manifest `assets` compile from the repo's live addons path with no `ir.asset` records (POS bundles build lazily on first request).
- **Verification note**: real browser/POS print checks (manual checklist E) still required — PDF Arabic shaping, RTL totals, receipt print layout.

## Migratable deployment (decision 2026-08-06)

Goal: after pushing to GitHub, any machine can reproduce the same state cleanly.

- **Repo addons dir is the live addons path** — `addons_path` in `odoo.conf` includes `C:\Users\Mouneer\BonZuttnerProjects\odoo\server\odoo\addons`, so edits are picked up after a service restart + Apps UI upgrade. No file copying (AGENTS.md's "copy into installed addons" instruction is outdated for custom modules).
- **One-time data is now idempotent & versioned** in `retail_l10n_sy`: `post_init_hook` (fresh install) and `migrations/19.0.1.0.2/post-migrate.py` (upgrade) both call `_init_retail_defaults()` — config params (if unset), Arabic-only website pin, POS config rename to `متجر البيع`, staff users → `ar_SY`. Version was bumped to `19.0.1.0.2` so existing DBs run the migration on next upgrade.
- **Migration naming gotcha** — Odoo only executes migration files starting with `post-`/`pre-`/`end-` (hyphen), see `odoo/modules/migration.py::_get_migration_files`. A first attempt named `post_migrate.py` was silently ignored, so the version was bumped again to `19.0.1.0.2` (never edit a released migration dir).
- **Environment deps are documented + scripted**: `rtlcss` toolchain (see RTL Fix above) and `scripts/fix_rtl.ps1` for one-shot server setup (bin_path + cache clear). The 110 MB toolchain itself is *not* committed; each machine must run the script once.
- **New users still need `lang=ar_SY` manually** (POS operators created after setup).

## Pending / Deferred

1. **Manual verifications** — checkout flow end-to-end, POS session/receipt, print formats, RTL viewport audit (now expected to pass with rtlcss active), backend screens, translation-completeness grep. Tracked in `translations-manual-verifications.md`.
2. ~~Restart + upgrade this machine~~ **DONE 2026-08-06 15:46** — `retail_l10n_sy` at 19.0.1.0.2; `migrations/19.0.1.0.2/post-migrate.py` executed (admin lang flip to `ar_SY` verified); `/en_US/*` redirects live (301 → canonical).
3. ~~Phase 4 build~~ **DONE 2026-08-06** — `retail_print_formats` v19.0.1.0.1 (invoice RTL/font + POS receipt RTL); compiled bundles verified (JS patch + owl inherit + SCSS present in LTR/RTL POS assets); visual print verification remains manual checklist E.
4. **Deferred by plan** — external rate API, company currency migration to SYP, Syrian tax/legal localization, `retail_pos_simple`/`retail_owner_dashboard` full builds (their labels must ship Arabic via their own `i18n/`).

## Environment notes

- Server pinned to the `odoo` DB (`db_name`/`dbfilter`). This fixed the 08-06 website-routes-404 outage and must not be reverted casually.
- ~482 legacy session files remain in the session store (service-account owned, undeletable from a non-elevated shell). Harmless while the DB is pinned; if website routes 404 again after a restart, stop the service, clear `…\OpenERP S.A\Odoo\sessions\*`, and start it.
- Fresh-shell route check utility: `check_routes.py` (`env['ir.http'].routing_map()._rules` → 681 rules incl. all `/shop` routes).
