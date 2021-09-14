# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, SUPERUSER_ID, _


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.multi
    def sort_pickings(self):
        for record in self:
            for picking in record.picking_ids:
                for stock_move in picking.move_lines:
                    stock_move.sequence = stock_move.purchase_line_id.id
