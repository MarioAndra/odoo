from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models


class RetailOwnerDashboard(models.TransientModel):
    _name = 'retail.owner.dashboard'
    _description = 'Retail Owner Dashboard'

    today_sales = fields.Monetary(
        compute='_compute_today_sales',
        currency_field='currency_id',
    )
    pos_sales_today = fields.Monetary(
        compute='_compute_pos_sales_today',
        currency_field='currency_id',
    )
    currency_id = fields.Many2one(
        'res.currency',
        compute='_compute_currency_id',
    )

    @api.depends_context('uid')
    def _compute_currency_id(self):
        for record in self:
            record.currency_id = self.env.company.currency_id

    orders_awaiting_pickup = fields.Integer(
        compute='_compute_orders_awaiting_pickup',
    )

    low_stock_products = fields.Integer(
        compute='_compute_low_stock_products',
    )

    expiring_lots = fields.Integer(
        compute='_compute_expiring_lots',
    )

    pending_accounting_actions = fields.Integer(
        compute='_compute_pending_accounting_actions',
    )

    top_selling_products = fields.Html(
        compute='_compute_top_selling_products',
        sanitize=False,
    )

    @api.depends_context('uid')
    def _compute_today_sales(self):
        today = fields.Datetime.to_datetime(fields.Date.today())
        tomorrow = today + timedelta(days=1)
        domain = [
            ('state', '=', 'sale'),
            ('date_order', '>=', today),
            ('date_order', '<', tomorrow),
        ]
        for record in self:
            result = self.env['sale.order'].read_group(
                domain, ['amount_total:sum'], []
            )
            record.today_sales = result[0]['amount_total'] if result else 0.0

    @api.depends_context('uid')
    def _compute_pos_sales_today(self):
        today = fields.Datetime.to_datetime(fields.Date.today())
        tomorrow = today + timedelta(days=1)
        domain = [
            ('state', 'in', ('paid', 'done')),
            ('date_order', '>=', today),
            ('date_order', '<', tomorrow),
        ]
        for record in self:
            result = self.env['pos.order'].read_group(
                domain, ['amount_total:sum'], []
            )
            record.pos_sales_today = result[0]['amount_total'] if result else 0.0

    @api.depends_context('uid')
    def _compute_orders_awaiting_pickup(self):
        domain = [
            ('retail_fulfillment_method', '=', 'pickup'),
            ('state', '=', 'sale'),
            '|',
                ('picking_ids', '=', False),
                ('picking_ids.state', 'not in', ('done', 'cancel')),
        ]
        for record in self:
            record.orders_awaiting_pickup = self.env['sale.order'].search_count(domain)

    @api.depends_context('uid')
    def _compute_low_stock_products(self):
        orderpoints = self.env['stock.warehouse.orderpoint'].search([])
        for record in self:
            count = 0
            for op in orderpoints:
                if op.qty_on_hand < op.product_min_qty:
                    count += 1
            record.low_stock_products = count

    @api.depends_context('uid')
    def _compute_expiring_lots(self):
        cutoff = fields.Datetime.to_datetime(
            fields.Date.today() + timedelta(days=30)
        )
        domain = [
            ('removal_date', '!=', False),
            ('removal_date', '<=', cutoff),
            ('product_qty', '>', 0),
        ]
        for record in self:
            record.expiring_lots = self.env['stock.lot'].search_count(domain)

    @api.depends_context('uid')
    def _compute_pending_accounting_actions(self):
        domain = [
            ('move_type', 'in', ('out_invoice', 'out_refund')),
            ('state', '=', 'draft'),
        ]
        for record in self:
            record.pending_accounting_actions = self.env['account.move'].search_count(domain)

    @api.depends_context('uid')
    def _compute_top_selling_products(self):
        period_start = fields.Datetime.to_datetime(
            fields.Date.today() - timedelta(days=30)
        )
        domain = [
            ('order_id.state', '=', 'sale'),
            ('order_id.date_order', '>=', period_start),
            ('product_id', '!=', False),
        ]
        for record in self:
            grouped = self.env['sale.order.line'].read_group(
                domain,
                ['product_id', 'product_uom_qty:sum'],
                ['product_id'],
                lazy=False,
            )
            grouped.sort(key=lambda g: g['product_uom_qty'], reverse=True)
            rows = []
            for g in grouped[:5]:
                name = g['product_id'][1] if isinstance(g['product_id'], (list, tuple)) else str(g['product_id'])
                qty = f"{g['product_uom_qty']:g}"
                rows.append(
                    Markup('<li><span class="retail_top_product_name">') + Markup.escape(name) +
                    Markup(f'</span><span class="retail_top_product_qty">{qty} units</span></li>')
                )
            record.top_selling_products = Markup(
                '<ul class="retail_top_products">' + ''.join(rows) + '</ul>'
            )
