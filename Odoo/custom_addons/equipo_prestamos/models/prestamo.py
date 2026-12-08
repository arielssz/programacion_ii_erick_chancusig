from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Prestamo(models.Model):
    _name = 'equipo.prestamos.prestamo'
    _description = 'Préstamo de equipo'
    _order = 'fecha_prestamo desc, id desc'

    equipo_id = fields.Many2one(
        comodel_name='equipo.prestamos.equipo',
        string='Equipo',
        required=True,
        ondelete='restrict',
        index=True,
    )

    solicitante_id = fields.Many2one(
        comodel_name='res.partner',
        string='Solicitante',
        required=True,
        ondelete='restrict',
        index=True,
    )

    fecha_prestamo = fields.Date(
        string='Fecha de préstamo',
        default=fields.Date.context_today,
        required=True,
    )

    fecha_devolucion_esperada = fields.Date(
        string='Devolución esperada'
    )

    fecha_devolucion_real = fields.Date(
        string='Devolución real'
    )

    estado = fields.Selection(
        [
            ('activo', 'Activo'),
            ('devuelto', 'Devuelto'),
            ('atrasado', 'Atrasado'),
        ],
        string='Estado',
        default='activo',
        required=True,
    )

    etiqueta_ids = fields.Many2many(
        comodel_name='equipo.etiqueta',
        relation='equipo_prestamos_prestamo_etiqueta_rel',
        column1='prestamo_id',
        column2='etiqueta_id',
        string='Etiquetas',
    )

    # Validar fechas del préstamo
    @api.constrains(
        'fecha_prestamo',
        'fecha_devolucion_esperada',
        'fecha_devolucion_real',
    )
    def _check_fechas(self):
        for record in self:
            if (
                record.fecha_devolucion_esperada
                and record.fecha_devolucion_esperada < record.fecha_prestamo
            ):
                raise ValidationError(
                    'La fecha de devolución esperada no puede '
                    'ser anterior a la fecha del préstamo.'
                )

            if (
                record.fecha_devolucion_real
                and record.fecha_devolucion_real < record.fecha_prestamo
            ):
                raise ValidationError(
                    'La fecha de devolución real no puede '
                    'ser anterior a la fecha del préstamo.'
                )

    # Comprobar disponibilidad del equipo
    def _validar_disponibilidad(self, equipo, excluir_ids=None):
        excluir_ids = excluir_ids or []

        if equipo.estado == 'mantenimiento':
            raise ValidationError(
                'No se puede prestar un equipo que está en mantenimiento.'
            )

        if equipo.estado == 'prestado':
            raise ValidationError(
                'Este equipo ya se encuentra prestado.'
            )

        dominio = [
            ('equipo_id', '=', equipo.id),
            ('estado', 'in', ['activo', 'atrasado']),
        ]

        if excluir_ids:
            dominio.append(('id', 'not in', excluir_ids))

        prestamo_existente = self.search(dominio, limit=1)

        if prestamo_existente:
            raise ValidationError(
                'Este equipo ya tiene un préstamo activo.'
            )

    # Actualizar disponibilidad del equipo
    def _actualizar_estado_equipo(self, equipos):
        for equipo in equipos:
            prestamos_activos = self.search_count([
                ('equipo_id', '=', equipo.id),
                ('estado', 'in', ['activo', 'atrasado']),
            ])

            if prestamos_activos:
                equipo.estado = 'prestado'
            elif equipo.estado == 'prestado':
                equipo.estado = 'disponible'

    # Crear préstamos
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            equipo_id = vals.get('equipo_id')

            if not equipo_id:
                raise ValidationError(
                    'Debes seleccionar un equipo para el préstamo.'
                )

            estado = vals.get('estado', 'activo')

            if estado in ('activo', 'atrasado'):
                equipo = self.env[
                    'equipo.prestamos.equipo'
                ].browse(equipo_id)

                self._validar_disponibilidad(equipo)

        prestamos = super().create(vals_list)

        equipos = prestamos.mapped('equipo_id')
        prestamos._actualizar_estado_equipo(equipos)

        return prestamos

    # Modificar préstamos
    def write(self, vals):
        equipos_anteriores = self.mapped('equipo_id')

        equipo_nuevo_id = vals.get('equipo_id')
        nuevo_estado = vals.get('estado')

        if equipo_nuevo_id or nuevo_estado in ('activo', 'atrasado'):
            for prestamo in self:
                equipo = self.env[
                    'equipo.prestamos.equipo'
                ].browse(
                    equipo_nuevo_id or prestamo.equipo_id.id
                )

                estado_final = nuevo_estado or prestamo.estado

                if estado_final in ('activo', 'atrasado'):
                    self._validar_disponibilidad(
                        equipo,
                        excluir_ids=[prestamo.id],
                    )

        resultado = super().write(vals)

        equipos_actuales = self.mapped('equipo_id')

        todos_equipos = equipos_anteriores | equipos_actuales

        self._actualizar_estado_equipo(todos_equipos)

        return resultado

