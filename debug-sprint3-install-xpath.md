# Debug Session: sprint3-install-xpath
- **Status**: [OPEN]
- **Issue**: Sprint 3 modules fail to install because `retail_checkout_simple` cannot locate one or more inherited address-form XPath targets.
- **Debug Server**: Pending startup
- **Log File**: `.dbg/trae-debug-log-sprint3-install-xpath.ndjson`

## Reproduction Steps
1. Run Odoo module installation for Sprint 3 addons against database `odoo`.
2. Observe install failure while loading `retail_checkout_simple/views/website_sale_templates.xml`.
3. Confirm the traceback reports an unresolved XPath in the inherited address form view.

## Hypotheses & Verification
| ID | Hypothesis | Likelihood | Effort | Evidence |
|----|------------|------------|--------|----------|
| A | `retail_checkout_simple` inherits `website_sale.address_form_fields`, but some targets exist only in `portal.address_form_fields`, so the combined arch available to this inherit does not expose the expected nodes. | High | Low | Pending |
| B | One or more XPath expressions are too specific for the Odoo 19 template structure, especially the `div_zip` selectors split by `zip_before_city`. | High | Low | Pending |
| C | The failing view is being applied before another inherited layer that would normally inject or transform the target nodes. | Medium | Medium | Pending |
| D | The simplified field-hiding strategy should replace or target a higher-level wrapper instead of directly replacing `div_country` / `div_state`. | Medium | Low | Pending |
| E | A secondary Sprint 3 module depends on `retail_checkout_simple`, so the observed install failure is masking downstream issues that will appear only after this XPath problem is fixed. | Medium | Medium | Pending |

## Log Evidence
- Pending.

## Verification Conclusion
- Pending.
