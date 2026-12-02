from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Empleado(models.Model):
    _name = 'rrhh.empleado'
    _description = 'Empleado'
    _order = 'apellidos, nombres'

    name = fields.Char(
        string='Nombre completo',
        compute='_compute_name',
        store=True,
    )
    cedula = fields.Char(string='Cédula', required=True, copy=False)
    nombres = fields.Char(string='Nombres', required=True)
    apellidos = fields.Char(string='Apellidos', required=True)
    email = fields.Char(string='Correo electrónico')
    telefono = fields.Char(string='Teléfono')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    fecha_contratacion = fields.Date(string='Fecha de contratación')
    estado = fields.Selection(
        [
            ('activo', 'Activo'),
            ('inactivo', 'Inactivo'),
            ('vacaciones', 'Vacaciones'),
        ],
        string='Estado',
        default='activo',
        required=True,
    )
    departamento_id = fields.Many2one(
        'rrhh.departamento',
        string='Departamento',
        ondelete='restrict',
    )
    cargo_id = fields.Many2one(
        'rrhh.cargo',
        string='Cargo',
        ondelete='restrict',
    )
    capacitacion_ids = fields.Many2many(
        'rrhh.capacitacion',
        'rrhh_empleado_capacitacion_rel',
        'empleado_id',
        'capacitacion_id',
        string='Capacitaciones',
    )
    activo = fields.Boolean(string='Registro activo', default=True)

    _cedula_unique = models.Constraint(
        'UNIQUE(cedula)',
        'La cédula debe ser única.',
    )

    @api.depends('nombres', 'apellidos')
    def _compute_name(self):
        for record in self:
            record.name = ' '.join(
                part for part in [record.nombres, record.apellidos] if part
            )

    @api.constrains('fecha_nacimiento', 'fecha_contratacion')
    def _check_dates(self):
        for record in self:
            if (
                record.fecha_nacimiento
                and record.fecha_contratacion
                and record.fecha_contratacion < record.fecha_nacimiento
            ):
                raise ValidationError(
                    'La fecha de contratación no puede ser anterior a la fecha de nacimiento.'
                )
