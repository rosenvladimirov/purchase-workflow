# coding: utf-8
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api, _

import logging

_logger = logging.getLogger(__name__)


class PurchaseOrderVendorBill(models.TransientModel):
    _name = 'purchase.order.vendor.bill'
    _description = 'Create invoice from vendor info'

    line_ref_ids = fields.Many2many(comodel_name='purchase.order.supplier', string='Line reference')
    purchase_id = fields.Many2one(comodel_name='purchase.order', string='Purchase order')

    @api.multi
    def create_vendor_bill(self):
        line_ref_ids = self.env['purchase.order.supplier']
        for record in self:
            if record.line_ref_ids:
                line_ref_ids |= record.line_ref_ids
            if self._context['active_id']:
                purchase = self.env['purchase.order'].browse(self._context['active_id'])
            else:
                return {'type': 'ir.actions.act_window_close'}

            action_invoice = purchase.action_view_invoice()
            # view_form = self.env.ref('account.invoice_supplier_form')
            # action = {
            #     'name': action_invoice['name'],
            #     "type": "ir.actions.act_window",
            #     "res_model": "account.invoice",
            #     "views": [[False, "tree"], [view_form.id, "form"]],
            #     'context': dict(action_invoice['context'],
            #                     line_ref_ids=line_ref_ids.ids,
            #                     type='in_invoice',
            #                     journal_type='purchase',
            #                     default_type='in_invoice',
            #                     default_purchase_id=record.purchase_id.id),
            #     'domain': [('id', 'in', [])],  # always time create new invoice
            #     'view_mode': 'form',
            #     'view_type': 'form',
            #     'view_id': view_form.id,
            # }
            # _logger.info("CREATE INVOICE %s" % action)
            action_invoice.update({
                'context': dict(action_invoice['context'],
                                line_ref_ids=line_ref_ids.ids,
                                default_purchase_id=record.purchase_id.id),
                                # type='in_invoice',
                                # journal_type='purchase',
                                # default_type='in_invoice',
            })
            return action_invoice
        return {'type': 'ir.actions.act_window_close'}
