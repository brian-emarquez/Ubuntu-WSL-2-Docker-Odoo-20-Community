{
    'name': 'Productos No Aptos para Venta - Demo',
    'version': '20.0.1.0.0',
    'summary': 'Registro y aprobación de productos para reparar, merma o destrucción',
    'author': 'Brian Marquez',
    'category': 'Inventory',
    'depends': ['mail', 'product'],
    'data': [
        'security/ir.access.csv',
        'data/secuencia.xml',
        'views/producto_no_apto_views.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}