from odoo import fields, models


class Veterinario(models.Model):
    _name = 'equipo.veterinario'
    _description = 'Gestión de veterinarios'

    name = fields.Char(string='Nombre', required=True)
    especialidad = fields.Char(string='Especialidad')
    telefono = fields.Char(string='Teléfono')