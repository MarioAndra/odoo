from odoo import models


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _post_process(self):
        cash_on_pickup_pending_txs = self.filtered(
            lambda tx: tx.provider_id.custom_mode == 'cash_on_pickup' and tx.state == 'pending'
        )
        cash_on_pickup_pending_txs.sale_order_ids.filtered(
            lambda so: so.state == 'draft'
        ).with_context(send_email=True).action_confirm()
        super()._post_process()
