import { patch } from "@web/core/utils/patch";
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";

/**
 * Arabic retail receipt: the standard POS receipt content is wrapped in a
 * container hard-coded to direction:ltr (receipt_screen.scss), so Arabic
 * receipts render left-to-right. We force the receipt direction to RTL.
 *
 * The rest of the receipt strings are already translatable through the
 * point_of_sale ar_SY translations, and the POS operator language is set to
 * ar_SY by retail_l10n_sy, so labels, dates and amounts appear in Arabic.
 */
patch(OrderReceipt.prototype, {
    get receiptDir() {
        return "rtl";
    },
});
