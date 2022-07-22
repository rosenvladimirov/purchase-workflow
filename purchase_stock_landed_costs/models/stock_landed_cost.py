# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, tools, _
import logging

_logger = logging.getLogger(__name__)


class LandedCost(models.Model):
    _inherit = 'stock.landed.cost'

    cost_purchase_id = fields.Many2one('purchase.order', 'Cost purchase order')
    purchase_ids = fields.Many2many('purchase.order', string='Purchase orders')
    purchase_picking_ids = fields.Many2many('stock.picking',
                                            string='Purchase pickings',
                                            compute='_compute_purchase_picking_ids')

    @api.multi
    def _compute_purchase_picking_ids(self):
        for record in self:
            record.purchase_picking_ids = self.env['stock.picking']
            for purchase_id in record.purchase_ids:
                record.purchase_picking_ids |= purchase_id.mapped('picking_ids')

    @api.model
    def default_get(self, fields_list):
        res = super(LandedCost, self).default_get(fields_list)
        purchase_ids = False
        res['cost_lines'] = []
        product_ids = self.env['product.product']
        if self._context.get('purchase_ids'):
            purchase_ids = self.env['purchase.order'].browse(self._context['purchase_ids'])
        if not purchase_ids and self._context.get('active_model', False) == 'purchase.order':
            purchase_ids = self.env['purchase.order'].browse(self._context['active_ids'])
        # _logger.info("CONTEXT %s:%s" % (self._context, purchase_ids))
        if purchase_ids:
            purchase_picking_ids = self.env['stock.picking']
            for purchase_id in purchase_ids:
                for line in purchase_id.order_line:
                    if line.product_id.landed_cost_ok:
                        accounts = line.product_id.product_tmpl_id.get_product_accounts()
                        account_id = accounts['expense']
                        account_journal_id = accounts['stock_journal']
                        res['account_journal_id'] = account_journal_id and account_journal_id.id
                        res['cost_purchase_id'] = purchase_id.id
                        # _logger.info("LINE %s" % accounts)
                        res['cost_lines'].append((0, False, {
                            'product_id': line.product_id.id,
                            'name': line.product_id.name or '',
                            'price_unit': line.price_unit or 0.0,
                            'split_method': line.product_id.split_method or 'equal',
                            'account_id': account_id.id,
                        }))
                    else:
                        product_ids |= line.product_id
                for picking_id in purchase_id.picking_ids:
                    purchase_picking_ids |= picking_id
            if product_ids:
                res['purchase_ids'] = [(6, False, purchase_ids.ids)]
                res['purchase_picking_ids'] = [(6, False, purchase_picking_ids.ids)]
            res['date'] = purchase_ids[0].date_order
            res['description'] = '-'.join([x.name for x in purchase_ids])
        # _logger.info("RES %s" % res)
        return res

    @api.onchange('purchase_ids')
    def onchange_purchase_ids(self):
        self._compute_purchase_picking_ids()
        if self.purchase_picking_ids:
            return {'domain': {'picking_ids': [('state', '=', 'done'), ('id', 'in', self.purchase_picking_ids.ids)]}}
        else:
            return {'domain': {'picking_ids': [('state', '=', 'done'),
                                               '|', ('picking_type_code', '!=', 'internal'),
                                               ('location_id.usage', '=', 'production')]}}
