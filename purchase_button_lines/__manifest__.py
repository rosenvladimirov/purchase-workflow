# Copyright 2022 Rosen Vladimirov
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Button Lines',
    'summary': """
        Add button for lines in purchase""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/purchase-workflow',
    'conflicts': [
        'purchase_sale_order_line_date',
    ],
    'depends': [
        'purchase'
    ],
    'data': [
        'views/purchase_views.xml'
    ],
    'demo': [
    ],
}
