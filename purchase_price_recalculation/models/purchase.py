# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    @api.multi
    def recalculate_prices(self):
        for line in self.mapped('order_line'):
            dict = line._convert_to_write(line.read()[0])
            if 'product_tmpl_id' in line._fields:
                dict['product_tmpl_id'] = line.product_tmpl_id
            line2 = self.env['purchase.order.line'].new(dict)
            # we make this to isolate changed values:
            line2._onchange_quantity()
            line.write({
                'price_unit': line2.price_unit,
            })
        return True

    @api.multi
    def recalculate_names(self):
        for line in self.mapped('order_line').filtered('product_id'):
            # we make this to isolate changed values:
            line2 = self.env['purchase.order.line'].new({
                'product_id': line.product_id,
                'partner_id': self.partner_id.id,
            })
            line2.onchange_product_id()
            line.name = line2.name
            if len(line.invoice_lines.ids) > 0:
                for inv_line in line.invoice_lines:
                    inv_line.name = line.order_id.name + ': ' + line.name,
        return True
