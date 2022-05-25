# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Search in purchase order by vendor reference',
    'version': '11.0.1.0',
    'category': 'Purchases',
    'sequence': 61,
    'summary': 'Search purchase order with vendor referene number',
    'description': "",
    'depends': ['purchase', 'partner_opposite_code'],
    'data': [
        'views/purchase_views.xml',
    ],
    'test': [
    ],
    'demo': [
    ],
    'installable': True,
    'auto_install': False,
}
