# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    partner_contact_id = fields.Many2one('res.partner', string='Vendor Contact', required=True, states={
                            'purchase': [('readonly', True)],
                            'done': [('readonly', True)],
                            'cancel': [('readonly', True)],
                            }, change_default=True, track_visibility='always')

    @api.onchange('partner_contact_id')
    def onchange_partner_contact_id(self):
        res = {'partner_id': [('supplier', '=', True)]}
        partner_ids = set([])
        partner_obj_ids = set([])
        if self.partner_contact_id:
            if self.partner_contact_id.contact_type == 'attached':
                partner_ids.update(self.partner_contact_id.parent_id.ids)
                partner_obj_ids.update(self.partner_contact_id.parent_id)
            elif self.partner_contact_id.contact_type == 'standalone':
                for partner in self.partner_contact_id.other_contact_ids:
                    if partner.parent_id:
                        partner_ids.update(partner.parent_id.ids)
                        partner_obj_ids.update(partner.parent_id)
            partner_ids = list(partner_ids)
            partner_obj_ids = list(partner_obj_ids)
            res.update({'partner_id': partner_ids and [('id', 'in', partner_ids)] or [('supplier', '=', True)]})
            if not self.partner_id and len(partner_ids) > 0 and partner_obj_ids[0].is_company:
                self.partner_id = partner_obj_ids[0]
                if self.partner_id.child_ids:
                    ids = set([])
                    partners = self.partner_id.mapped('child_ids')
                    for partner in partners:
                        if partner.contact_type == 'standalone' and not partner.contact_id:
                            ids.update(partner.ids)
                        elif partner.contact_type == 'attached':
                            ids.update(partner.contact_id.ids)
                    ids = list(ids)
                    res.update({'partner_contact_id': [('supplier', '=', True), ('id', 'in', ids)]})
        return {'domain': res}

    @api.onchange('partner_id', 'company_id')
    def onchange_partner_id(self):
        res = super(PurchaseOrder, self).onchange_partner_id()
        if self.partner_id:
            if not res:
                res = {}
            if self.partner_id.is_company:
                if self.partner_id.child_ids:
                    # ids = set([])
                    partners = self.partner_id.mapped('child_ids')
                    partner_ok = self.env['res.partner']
                    for partner in partners:
                        if partner.contact_type == 'standalone' and not partner.contact_id:
                            # ids.update(partner.ids)
                            partner_ok |= partner
                        elif partner.contact_type == 'attached':
                            # ids.update(partner.contact_id.ids)
                            partner_ok |= partner.contact_id
                    # ids = list(ids)
                    res.update({'domain': {'partner_contact_id': [('supplier', '=', True), ('id', 'in', partner_ok.ids)]}})
                    if len(partner_ok.ids) > 0:
                        self.partner_contact_id = partner_ok[0]
                else:
                    res.update({'domain': {'partner_contact_id': []}})
            else:
                res.update({'domain': {'partner_contact_id': []}})
        return res

    @api.model
    def create(self, vals):
        partner = self.env['res.partner'].browse(vals.get('partner_id'))
        if partner.parent_id:
            vals['partner_id'] = partner.parent_id.id
            vals['partner_contact_id'] = partner.id
        if not vals.get('partner_contact_id', False):
            partner = self.env['res.partner'].browse(vals.get('partner_id'))
            vals['partner_contact_id'] = partner.child_ids and partner.mapped('child_ids')[0].id or vals.get('partner_id')
        return super(PurchaseOrder, self).create(vals)
