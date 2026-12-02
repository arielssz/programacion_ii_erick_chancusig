from odoo import fields, models


class Cargo(models.Model):
    _name = 'rrhh.cargo'
    _description = 'Cargo'
    _order = 'name'

    name = fields.Char(string='Nombre del cargo', required=True)
    descripcion = fields.Text(string='Descripción')
    salario_referencial = fields.Float(string='Salario referencial')
    empleado_ids = fields.One2many(
        'rrhh.empleado',
        'cargo_id',
        string='Empleados',
    )
    activo = fields.Boolean(string='Activo', default=True)
