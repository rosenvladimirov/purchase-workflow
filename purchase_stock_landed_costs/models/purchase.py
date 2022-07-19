# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    landed_cost_id = fields.Many2one('stock.landed.cost', 'Landed cost')

    @api.multi
    def action_landed_cost(self):
        purchase_ids = self.env['purchase.order']
        product_ids = self.env['product.product']
        landed_cost_ids = self.env['stock.landed.cost']
        for record in self:
            landed_cost_ids |= record.landed_cost_id
            for line in record.order_line.filtered(lambda r: r.product_id.landed_cost_ok):
                product_ids |= line.product_id
            if len(record.picking_ids.ids) > 0:
                purchase_ids |= record
        if landed_cost_ids:
            action = self.env.ref('stock_landed_costs.stock_landed_cost_type_action').read()[0]
            action['domain'] = [('id', 'in', landed_cost_ids.ids)]
            return action
        else:
            landed_cost_id = self.env['stock.landed.cost'].with_context(dict(
                self._context,
                purchase_ids=purchase_ids.ids,
                product_ids=product_ids)).create({})
            if landed_cost_id:
                purchase_ids.write({
                    'landed_cost_id': landed_cost_id.id,
                })
                action = self.env.ref('stock_landed_costs.stock_landed_cost_type_action2').read()[0]
                action['res_id'] = landed_cost_id.id
                action['target'] = 'new'
                return action
