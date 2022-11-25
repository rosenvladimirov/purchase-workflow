# Copyright 2022 Rosen Vladimirov, BioPrint Ltd.
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Sale Order Line Date',
    'summary': """
        Use sale order date in purchase""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov, BioPrint Ltd.,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/purchase-workflow',
    'depends': [
        'purchase',
        'sale_order_line_date',
        'account',
        'mrp_sale_stock_move_location',
    ],
    'data': [
        'security/ir.model.access.csv',
        'wizards/purchase_vendor_bill_create.xml',
        'wizards/stock_move_location.xml',
        'views/purchase_order_supplier.xml',
        'views/purchase_views.xml',
    ],
    'demo': [
    ],
}
