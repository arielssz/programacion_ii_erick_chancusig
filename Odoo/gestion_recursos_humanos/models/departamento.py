from odoo import fields, models


class Departamento(models.Model):
    _name = 'rrhh.departamento'
    _description = 'Departamento'
    _order = 'name'

    name = fields.Char(string='Nombre del departamento', required=True)
    descripcion = fields.Text(string='Descripción')
    responsable_id = fields.Many2one(
        'rrhh.empleado',
        string='Responsable',
        ondelete='set null',
    )
    empleado_ids = fields.One2many(
        'rrhh.empleado',
        'departamento_id',
        string='Empleados',
    )
    activo = fields.Boolean(string='Activo', default=True)
