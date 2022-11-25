# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

import logging
_logger = logging.getLogger(__name__)


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    def _prepare_invoice_line_from_po_line(self, line):
        data = super(AccountInvoice, self)._prepare_invoice_line_from_po_line(line)

        if self._context.get('line_ref_ids'):
            # _logger.info("COMPARE 1 %s" % self._context)
            compare = set(self._context['line_ref_ids']) & set(line.line_ref_ids.ids)
            # _logger.info("COMPARE %s" % compare)
            if not compare:
                return {'block_line': True}
        # _logger.info("PO RES %s" % data)
        return data
