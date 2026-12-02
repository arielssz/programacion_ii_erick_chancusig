# Gestión de Recursos Humanos — módulo académico Odoo

Este paquete contiene el módulo `gestion_recursos_humanos` para practicar Odoo
con el tema de Gestión de Recursos Humanos.

## Modelos incluidos

- `rrhh.departamento`: departamentos de la organización.
- `rrhh.cargo`: cargos o puestos.
- `rrhh.empleado`: información personal y laboral del empleado.
- `rrhh.capacitacion`: capacitaciones y participantes.

## Relaciones

- Departamento 1:N Empleado (`Many2one` / `One2many`).
- Cargo 1:N Empleado (`Many2one` / `One2many`).
- Empleado N:M Capacitación (`Many2many`).

## Estructura

- `models/`: modelos Python.
- `views/`: vistas de lista y formulario, acciones y menús XML.
- `security/ir.access.csv`: permisos para usuarios internos según el formato del material del curso.

## Instalación del módulo (cuando Odoo esté instalado)

1. Copiar la carpeta `gestion_recursos_humanos` dentro de una carpeta de addons personalizados.
2. Añadir esa carpeta a `addons_path` en el archivo `odoo.conf`.
3. Reiniciar Odoo.
4. Activar el modo desarrollador y actualizar la lista de aplicaciones.
5. Instalar **Gestión de Recursos Humanos**.

También se puede actualizar desde terminal con `-u gestion_recursos_humanos -d NOMBRE_BASE`.

## Importante sobre la base de datos

Odoo administra el esquema mediante su ORM. No crear manualmente las tablas
`rrhh_*` con SQL en PostgreSQL: se generan al instalar o actualizar el módulo.

## Nota de compatibilidad

El CSV de seguridad sigue la estructura `ir.access.csv` enseñada en las páginas
del curso compartidas por el estudiante. Antes de instalarlo, hay que verificar
que la versión exacta de Odoo que se instale admita ese formato. Si el Odoo
instalado utiliza el formato estándar `ir.model.access.csv`, habrá que adaptar
ese archivo y el manifest.

## Recomendación académica

Este es un punto de partida funcional y didáctico, no un sistema de RR. HH.
listo para producción. Antes de usar datos reales, deben añadirse grupos,
reglas de registro, validaciones de negocio y protección de datos personales.
