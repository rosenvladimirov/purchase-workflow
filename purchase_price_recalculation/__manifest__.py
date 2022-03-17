# Copyright 2022 Rosen Vladimirov, BioPrint Ltd.
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Price Recalculation',
    'summary': """
        Add buttons for recreate a descriptions and recalculalate unit price""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov, BioPrint Ltd.,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/purchase-workflow',
    'depends': [
        'purchase',
        'sale_purchase_orders_buttons',
    ],
    'data': [
        'views/purchase_views.xml',
    ],
    'demo': [
    ],
}
