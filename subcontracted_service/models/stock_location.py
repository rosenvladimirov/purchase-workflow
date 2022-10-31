# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class Location(models.Model):
    _inherit = "stock.location"

    usage = fields.Selection(selection_add=[
        ('subcontractor', 'Subcontractor'),
    ])

    def _should_be_valued(self):
        self.ensure_one()
        if self.usage == 'subcontractor':
            return True
        return super(Location, self)._should_be_valued()
