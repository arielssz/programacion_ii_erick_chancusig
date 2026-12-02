from odoo import fields, models


class Capacitacion(models.Model):
    _name = 'rrhh.capacitacion'
    _description = 'Capacitación'
    _order = 'fecha_inicio desc, name'

    name = fields.Char(string='Nombre de la capacitación', required=True)
    descripcion = fields.Text(string='Descripción')
    fecha_inicio = fields.Date(string='Fecha de inicio')
    fecha_fin = fields.Date(string='Fecha de finalización')
    empleado_ids = fields.Many2many(
        'rrhh.empleado',
        'rrhh_empleado_capacitacion_rel',
        'capacitacion_id',
        'empleado_id',
        string='Empleados participantes',
    )
    activo = fields.Boolean(string='Activa', default=True)
