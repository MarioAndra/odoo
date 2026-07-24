import { patch } from '@web/core/utils/patch';

import { PaymentForm } from '@payment/interactions/payment_form';

patch(PaymentForm.prototype, {
    _isPayLaterPaymentMethod(paymentMethodCode) {
        return paymentMethodCode === 'cash_on_pickup'
            || super._isPayLaterPaymentMethod(...arguments);
    },
});
