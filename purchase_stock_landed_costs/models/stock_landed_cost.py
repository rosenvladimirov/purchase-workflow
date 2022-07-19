# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, tools, _


class LandedCost(models.Model):
    _inherit = 'stock.landed.cost'

    purchase_ids = fields.Many2many('purchase.order', string='Purchase orders')
    purchase_picking_ids = fields.Many2many('stock.picking',
                                            string='Purchase pickings',
                                            compute='_compute_purchase_picking_ids')

    @api.multi
    def _compute_purchase_picking_ids(self):
        for record in self:
            record.purchase_picking_ids = self.env['stock.picking']
            for purchase_id in record.purchase_ids:
                for picking_id in purchase_id.picking_ids:
                    record.purchase_picking_ids |= picking_id

    @api.model
    def default_get(self, fields_list):
        res = super(LandedCost, self).default_get(fields_list)
        purchase_ids = False
        product_ids = self.env['product.product']
        if self._context.get('product_ids'):
            product_ids = self.env['product.product'].browse(self._context['product_ids'])
        if res.get('purchase_ids'):
            purchase_ids = self.env['purchase.order'].browse(res['purchase_ids'])
        if not purchase_ids and self._context.get('active_model', False) == 'purchase.order':
            purchase_ids = self.env['purchase.order'].browse(self._context['active_ids'])
        if purchase_ids:
            purchase_picking_ids = self.env['stock.picking']
            for purchase_id in purchase_ids:
                if not product_ids:
                    for line in purchase_id.order_line.filtered(lambda r: r.product_id.landed_cost_ok):
                        product_ids |= line.product_id
                for picking_id in purchase_id.picking_ids:
                    purchase_picking_ids |= picking_id
            res['purchase_ids'] = [(6, False, purchase_ids.ids)]
            res['purchase_picking_ids'] = [(6, False, purchase_picking_ids.ids)]
            res['date'] = purchase_ids[0].date_order
            res['description'] = '-'.join([x.name for x in purchase_ids])
        if self._context.get('product_ids') or product_ids:
            if self._context.get('product_ids'):
                product_ids = self.env['product.product'].browse(self._context['product_ids'])
            if product_ids:
                res['cost_lines'] = []
                for product_id in product_ids:
                    account_id = product_id.property_account_expense_id.id or \
                                 product_id.categ_id.property_account_expense_categ_id.id
                    res['cost_lines'].append((0, False, {
                        'product_id': product_id.id,
                        'name': product_id.name or '',
                        'price_unit': product_id.standard_price or 0.0,
                        'split_method': product_id.split_method or 'equal',
                        'account_id': account_id,
                    }))
        return res

    @api.onchange('purchase_ids')
    @api.depends('purchase_picking_ids')
    def onchange_purchase_ids(self):
        if self.purchase_picking_ids:
            return {'domain': {'picking_ids': [('state', '=', 'done'), ('id', 'in', self.purchase_picking_ids.ids)]}}
        else:
            return {'domain': {'picking_ids': [('state', '=', 'done'),
                                               '|', ('picking_type_code', '!=', 'internal'),
                                               ('location_id.usage', '=', 'production')]}}
