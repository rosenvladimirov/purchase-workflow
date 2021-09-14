# Copyright 2021 Rosen Vladimirov
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Sort Picking',
    'summary': """
        Sort stock move lines in picking like PO""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/purchase-workflow',
    'depends': [
        'purchase',
    ],
    'data': [
        'views/purchase_views.xml'
    ],
    'demo': [
    ],
}
