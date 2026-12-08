from odoo import fields, models


class Mascota(models.Model):
    _name = 'equipo.mascota'
    _description = 'Gestión de mascotas'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de identificación', required=True)

    tipo_mascota = fields.Selection([
        ('gato', 'Gato'),
        ('perro', 'Perro'),
        ('conejo', 'Conejo'),
        ('otro', 'Otro'),
    ], string='Tipo de mascota', required=True)

    edad = fields.Integer(string='Edad')

    estado = fields.Selection([
        ('atendido', 'Atendido'),
        ('no_atendido', 'No atendido'),
    ], string='Estado', default='no_atendido')

    propietario_id = fields.Many2one(
        comodel_name='res.partner',
        string='Propietario',
        ondelete='restrict',
    )

    veterinario_id = fields.Many2one(
        comodel_name='equipo.veterinario',
        string='Veterinario',
        ondelete='restrict',
    )

    tratamiento_ids = fields.Many2many(
        comodel_name='equipo.tratamiento',
        relation='mascota_tratamiento_rel',
        column1='mascota_id',
        column2='tratamiento_id',
        string='Tratamientos',
    )

    vacuna_ids = fields.Many2many(
        comodel_name='equipo.vacuna',
        relation='mascota_vacuna_rel',
        column1='mascota_id',
        column2='vacuna_id',
        string='Vacunas',
    )
