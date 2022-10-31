# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _



class ProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.one
    def _product_qty(self):
        quants = self.quant_ids.filtered(lambda q: q.location_id.usage == 'subcontractor')
        if quants:
            self.product_qty = sum(quants.mapped('quantity'))
        else:
            super(ProductionLot, self)._product_qty()
