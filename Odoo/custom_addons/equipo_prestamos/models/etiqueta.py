from odoo import fields, models

class Marca(models.Model):
    _name = 'equipo.etiqueta'
    _description = 'Etiqueta'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código Etiqueta')
    descripcion = fields.Char(string='Descripción')
    