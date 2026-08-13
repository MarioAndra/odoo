import { patch } from '@web/core/utils/patch';
import { CustomerAddress } from '@portal/interactions/address';

function _getOverlay() {
    return document.getElementById('retail_checkout_loading');
}

function showOverlay() {
    _getOverlay()?.classList.remove('d-none');
}

function hideOverlay() {
    _getOverlay()?.classList.add('d-none');
}

/**
 * Show a centered loading overlay while the checkout step is being processed.
 *
 * The website_sale/address.js interaction binds every `[name="website_sale_main_button"]`
 * click to `CustomerAddress.saveAddress`, which asynchronously posts the address form
 * and then redirects to the next step. This patch shows the overlay while the
 * submission is ongoing and hides it again when server-side validation fails
 * (i.e. when no redirect happens and the error messages are displayed).
 */
patch(CustomerAddress.prototype, {
    /**
     * @override method from @portal/interactions/address
     */
    async saveAddress(ev) {
        if (this.addressForm.reportValidity()) {
            showOverlay();
        }
        try {
            await super.saveAddress(ev);
        } catch (_error) {
            hideOverlay();
            throw _error;
        }
        if (
            this.addressForm.querySelectorAll('.is-invalid').length > 0
            || (this.errorsDiv && this.errorsDiv.childElementCount > 0)
        ) {
            hideOverlay();
        }
    },
});
