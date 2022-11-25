# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from odoo.exceptions import UserError
from itertools import groupby

import logging

_logger = logging.getLogger(__name__)


class SaleStockMoveLocationWizard(models.TransientModel):
    _inherit = "wiz.sale.stock.move.location"

    def sale_order_values(self, line):
        res = super(SaleStockMoveLocationWizard, self).sale_order_values(line)
        if line.requested_date_ids:
            res.update({
                'requested_date_ids': [(6, False, line.requested_date_ids.ids)]
            })
        # elif line.sale_order_line_id and line.sale_order_line_id.requested_date_ids:
        #     res.update({
        #         'requested_date_ids': [(6, False, line.sale_order_line_id.requested_date_ids.ids)]
        #     })
        return res

    def get_group_values(self, lines, sale_order_line_id=False):
        # _logger.info("PURCHASE %s" % sale_order_line_id)
        res = super(SaleStockMoveLocationWizard, self).get_group_values(lines, sale_order_line_id=sale_order_line_id)
        if len(lines) > 0 and lines[0]._name == 'wiz.sale.stock.move.location.line':
            requested_date_ids = self.env['sale.order.line.dates']
            for line in lines:
                requested_date_ids |= line.sale_order_line_id.mapped('requested_date_ids')
            if requested_date_ids:
                res.update({
                    'requested_date_ids': [(6, False, requested_date_ids.ids)]
                })
        return res

    def get_move_location_values(self, lines):
        res = super(SaleStockMoveLocationWizard, self).get_move_location_values(lines)
        requested_date_ids = self.env['sale.order.line.dates']
        for line in lines:
            if line.requested_date_ids:
                requested_date_ids |= line.requested_date_ids
            # elif line.sale_order_line_id and line.sale_order_line_id.requested_date_ids:
            #     requested_date_ids |= line.sale_order_line_id.requested_date_ids

        if requested_date_ids:
            res.update({
                'requested_date_ids': [(6, False, requested_date_ids.ids)]
            })
        # _logger.info("PURCHASE %s:::%s" % (res, lines))
        return res
