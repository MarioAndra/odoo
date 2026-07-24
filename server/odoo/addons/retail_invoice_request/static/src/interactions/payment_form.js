import { patch } from '@web/core/utils/patch';
import { patchDynamicContent } from '@web/public/utils';
import { rpc } from '@web/core/network/rpc';

import { PaymentForm } from '@payment/interactions/payment_form';

patch(PaymentForm.prototype, {
    setup() {
        super.setup();
        patchDynamicContent(this.dynamicContent, {
            'input[name="retail_invoice_requested"]': {
                't-on-change': this.updateRetailInvoiceRequest.bind(this),
            },
        });
    },

    async updateRetailInvoiceRequest(ev) {
        await rpc('/shop/invoice_request/update', {
            requested: ev.target.checked,
        });
    },

    async submitForm(ev) {
        const invoiceCheckbox = this.el.querySelector('input[name="retail_invoice_requested"]');
        if (invoiceCheckbox) {
            await rpc('/shop/invoice_request/update', {
                requested: invoiceCheckbox.checked,
            });
        }
        return super.submitForm(ev);
    },
});