{   
    'name': 'Prueba modulo',
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'summary': 'Prueba modulo',
    'depends': ['base'],
    'application': True,
    'data': [
        'security/ir.access.csv',
        'views/tarea_views.xml',
        'views/etiqueta_view.xml',
        'views/menu_views.xml',
    ],
    
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}