# Copyright 2023 Rosen Vladimirov
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.one
    @api.depends('currency_id', 'company_id', 'date_order')
    def _compute_amount_company_currency(self):
        if self.currency_id and self.company_id and self.currency_id != self.company_id.currency_id:
            currency_id = self.currency_id.with_context(date=self.date_order)
            self.amount_total_company = currency_id.compute(self.amount_total, self.company_id.currency_id)
        else:
            self.amount_total_company = self.amount_total

    amount_total_company = fields.Monetary(string='Total in Company Currency',
                                           currency_field='company_currency_id',
                                           store=True,
                                           readonly=True, compute='_compute_amount_company_currency',
                                           help="Total amount in the currency of the company")
    company_currency_id = fields.Many2one('res.currency', related='company_id.currency_id',
                                          string="Company Currency", readonly=True)


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    @api.one
    @api.depends('currency_id', 'company_id', 'order_id.date_order')
    def _compute_amount_company_currency(self):
        if self.currency_id and self.order_id.company_id \
                and self.order_id.currency_id != self.order_id.company_id.currency_id:
            currency_id = self.order_id.currency_id. \
                with_context(date=self.order_id.date_order)
            self.price_total_company = currency_id.compute(self.price_total, self.order_id.company_id.currency_id)
        else:
            self.price_total_company = self.price_total

    price_total_company = fields.Monetary(string='Total in Company Currency',
                                          currency_field='company_currency_id',
                                          store=True,
                                          readonly=True, compute='_compute_amount_company_currency',
                                          help="Total amount in the currency of the company")
    company_currency_id = fields.Many2one('res.currency', related='order_id.company_id.currency_id',
                                          string="Company Currency", readonly=True)
