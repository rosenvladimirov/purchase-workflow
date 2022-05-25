# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
import logging
_logger = logging.getLogger(__name__)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    partner_ref_code = fields.Char(related='partner_id.ref', string='Vendor Reference code')
    opposite_ref = fields.Char(related='partner_id.opposite_ref', string='Vendor Opposite code')


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    partner_ref_code = fields.Char(related='order_id.partner_id.ref', string='Vendor Reference code')
    partner_opposite_ref = fields.Char(related='order_id.partner_id.opposite_ref', string='Vendor Opposite code')
