# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    landed_cost_ids = fields.One2many('stock.landed.cost', inverse_name='cost_purchase_id', string='Landed cost')
    has_landed_cost = fields.Boolean('Has landed cost', compute='_compute_has_landed_cost')

    @api.multi
    def _compute_has_landed_cost(self):
        for record in self:
            if record.order_line.filtered(lambda r: r.product_id.landed_cost_ok):
                record.has_landed_cost = True
            else:
                record.has_landed_cost = False

    @api.multi
    def action_landed_cost(self):
        purchase_ids = self.env['purchase.order']
        landed_cost_ids = self.env['stock.landed.cost']
        for record in self:
            for line in record.landed_cost_ids:
                landed_cost_ids |= line
            purchase_ids |= record
        if landed_cost_ids:
            action = self.env.ref('stock_landed_costs.action_stock_landed_cost').read()[0]
            action['domain'] = [('id', 'in', landed_cost_ids.ids)]
            return action
        else:
            landed_cost_id = self.env['stock.landed.cost'].with_context(dict(
                self._context,
                purchase_ids=purchase_ids.ids,)).create({})
            if landed_cost_id:
                # action = self.env.ref('stock_landed_costs.action_stock_landed_cost').read()[0]
                return {
                    'name': 'Landed Costs',
                    'type': 'ir.actions.act_window',
                    'res_id': landed_cost_id.id,
                    'view_id': self.env.ref('stock_landed_costs.view_stock_landed_cost_form').id,
                    'view_type': 'form',
                    'view_mode': 'form',
                    'res_model': 'stock.landed.cost',
                    'target': 'new',
                }
