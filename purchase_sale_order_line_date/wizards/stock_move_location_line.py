# Copyright (C) 2011 Julius Network Solutions SARL <contact@julius.fr>
# Copyright 2018 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl)

from odoo import _, api, fields, models
from odoo.addons import decimal_precision as dp
from odoo.exceptions import ValidationError, UserError
from odoo.tools import float_compare

import logging
_logger = logging.getLogger(__name__)


class SaleStockMoveLocationWizardLine(models.TransientModel):
    _inherit = "wiz.sale.stock.move.location.line"

    requested_date_ids = fields.Many2many(comodel_name="sale.order.line.dates", string="Requested dates plan")


class SaleLineWizardLine(models.TransientModel):
    _inherit = "wiz.sale.order.line"

    requested_date_ids = fields.Many2many(comodel_name="sale.order.line.dates", string="Requested dates plan")
