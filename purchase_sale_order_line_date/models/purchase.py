# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

import logging

from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class PurchaseOrderSupplier(models.Model):
    _name = "purchase.order.supplier"
    _description = "Purchase supplier info"
    _order = "date"

    date = fields.Date(required=True)
    note = fields.Text("Note", translate=True)
    name = fields.Char('Customer reference')
    requested_purchase_ids = fields.Many2many(comodel_name="purchase.order.line",
                                              relation='purchase_order_line_purchase_order_supplier_rel',
                                              column1='purchase_order_supplier_id',
                                              column2='purchase_order_line_id',
                                              string="Used id purchase order line")


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    hold_requested_date_ids = fields.Many2many('sale.order.line.dates', string='Hold between 2 saves')
    hold_ref_ids = fields.Many2many(comodel_name='purchase.order.supplier',
                                    relation='purchase_order_purchase_order_supplier_rel',
                                    column1='purchase_order_id',
                                    column2='purchase_order_supplier_id',
                                    string='Hold reference fo line')

    @api.model
    def create(self, vals):
        if vals.get('order_line'):
            for line in vals['order_line']:
                # _logger.info("LINE %s:::%s" % (line, vals))
                if line[2].get('requested_date_ids') and line[2]['requested_date_ids'][0][2]:
                    if vals.get('hold_requested_date_ids')[0][2]:
                        hold_requested_date_ids = [
                            (6, False, vals['hold_requested_date_ids'][0][2] + line[2]['requested_date_ids'][0][2])]
                    else:
                        hold_requested_date_ids = [(6, False, line[2]['requested_date_ids'][0][2])]
                    vals.update({
                        'hold_requested_date_ids': hold_requested_date_ids,
                    })
                if line[2].get('line_ref_ids') and line[2]['line_ref_ids'][0][2]:
                    if vals.get('hold_ref_ids')[0][2]:
                        hold_ref_ids = [(6, False, vals['hold_ref_ids'][0][2] + line[2]['line_ref_ids'][0][2])]
                    else:
                        hold_ref_ids = [(6, False, line[2]['line_ref_ids'][0][2])]
                    vals.update({
                        'hold_ref_ids': hold_ref_ids,
                    })
            # _logger.info("VALUES %s" % vals)
        return super(PurchaseOrder, self).create(vals)

    @api.multi
    def view_purchase_lines(self):
        action = self.env.ref('purchase_sale_order_line_date.action_purchase_line_product_inside_tree').read()[0]
        action.update({
            'context': {'default_order_id': self[0].id},
            'domain': [('id', 'in', self[0].order_line.ids)]
        })
        return action

    @api.multi
    def button_confirm(self):
        product_id = self.env['product.product']
        for record in self:
            for line in record.order_line:
                if line.product_id.own_mrp_component \
                        and (len(line.line_ref_ids) == 0 or len(line.requested_date_ids) == 0):
                    product_id |= line.product_id
        if product_id:
            raise UserError(_('In this purchase order '
                              'have product by subcontracted '
                              'customer.\n%s' % '\n'.join([x.display_name for x in product_id])))
        return super(PurchaseOrder, self).button_confirm()


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    requested_date_ids = fields.Many2many(comodel_name="sale.order.line.dates",
                                          relation='purchase_order_line_sale_order_line_dates_rel',
                                          column1='purchase_order_line_id',
                                          column2='sale_order_line_dates_id',
                                          string="Requested dates plan")
    has_customer_rdate = fields.Boolean(compute="_compute_has_customer_rdate")
    line_ref_ids = fields.Many2many(comodel_name='purchase.order.supplier',
                                    relation='purchase_order_line_purchase_order_supplier_rel',
                                    column1='purchase_order_line_id',
                                    column2='purchase_order_supplier_id',
                                    string='Line reference')

    @api.multi
    def _compute_has_customer_rdate(self):
        for record in self:
            record.has_customer_rdate = len([x.id for x in record.requested_date_ids]) > 0

    @api.multi
    def _prepare_stock_moves(self, picking):
        vals = super(PurchaseOrderLine, self)._prepare_stock_moves(picking)
        for record in self:
            if record.requested_date_ids and record.requested_date_ids.filtered(lambda r: r.separate):
                requested_date_ids = record.requested_date_ids.filtered(lambda r: r.separate)
                vals.update({
                    'date_planned': requested_date_ids[0].date_confirmed,
                    'requested_date_id': requested_date_ids[0].id,
                })
        return vals

    @api.model
    def default_get(self, fields_list):
        res = super(PurchaseOrderLine, self).default_get(fields_list)

        if self._context.get('order_id'):
            order_id = self.env['purchase.order'].browse([self._context['order_id']])
            if order_id.hold_requested_date_ids:
                res.update({
                    'requested_date_ids': [(6, False, order_id.hold_requested_date_ids.ids)]
                })
            if order_id.hold_ref_ids:
                res.update({
                    'line_ref_ids': [(6, False, order_id.hold_ref_ids.ids)],
                })
        # _logger.info("DEFAULT: %s:%s" % (self._context, res))
        return res

    @api.multi
    def write(self, values):
        res = super(PurchaseOrderLine, self).write(values)
        # _logger.info("VALUES %s" % values)
        for record in self:
            if values.get('requested_date_ids'):
                record.order_id.hold_requested_date_ids = record.requested_date_ids
            if values.get('line_ref_ids'):
                record.order_id.hold_ref_ids = record.line_ref_ids
        return res


class ProcurementRule(models.Model):
    _inherit = 'procurement.rule'

    @api.multi
    def _prepare_purchase_order_line(self, product_id, product_qty, product_uom, values, po, supplier):
        res = super(ProcurementRule, self).\
            _prepare_purchase_order_line(product_id, product_qty, product_uom, values, po, supplier)
        if values.get('requested_date_ids'):
            res.update({
                'requested_date_ids': values['requested_date_ids'],
            })
        if values.get('account_analytic_id'):
            res.update({
                'account_analytic_id': values['account_analytic_id'],
            })
        _logger.info("PURCHASE %s:%s" % (res, values))
        return res
