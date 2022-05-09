# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'
    
    @api.multi
    def _prepare_stock_moves(self, picking):
        vals = super(PurchaseOrderLine, self)._prepare_stock_moves(picking)
        for record in self:
            if record.name:
                for line in vals:
                    line.update({
                        'ref_description': record.name,
                    })
        return vals
