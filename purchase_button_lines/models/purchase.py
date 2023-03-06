# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

import logging

from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.multi
    def view_purchase_lines(self):
        action = self.env.ref('purchase_button_lines.action_purchase_line_product_inside_tree').read()[0]
        action.update({
            'context': {'default_order_id': self[0].id},
            'domain': [('id', 'in', self[0].order_line.ids)]
        })
        return action
