# Copyright 2022 Rosen Vladimirov, BiopPrint Ltd.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Stock Landed Costs',
    'summary': """
        Add direct transfer of data from purchase order""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov, BiopPrint Ltd.,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/purchase-workflow',
    'depends': [
        'purchase',
        'stock_landed_costs',
    ],
    'data': [
        'views/stock_landed_cost_views.xml',
        'views/purchase_views.xml',
    ],
    'demo': [
    ],
}
