# Copyright 2023 Rosen Vladimirov
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Purchase Order Company Currencies',
    'summary': """
        Add company currencies in lines and order""",
    'version': '11.0.1.1.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/sale-workflow',
    'depends': [
        'purchase',
    ],
    'data': [
        'views/purchase_views.xml',
    ],
    'demo': [
    ],
}
