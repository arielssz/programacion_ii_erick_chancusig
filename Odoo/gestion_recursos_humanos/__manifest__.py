{
    'name': 'Gestión de Recursos Humanos',
    'version': '20.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Gestión básica de empleados, departamentos, cargos y capacitaciones',
    'description': '''
        Módulo académico para administrar información básica de Recursos Humanos.
        Incluye empleados, departamentos, cargos y capacitaciones.
    ''',
    'author': 'Erick Chancusig',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/departamento_views.xml',
        'views/cargo_views.xml',
        'views/capacitacion_views.xml',
        'views/empleado_views.xml',
    ],
    'installable': True,
    'application': True,
}
