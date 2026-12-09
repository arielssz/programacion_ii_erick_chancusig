#Instancia de modelo 
Etiqueta=env['equipo.etiqueta']

#recuperar datos
etiquetas=Etiqueta.search([])

#imprimir ids
etiqueta_ids

#tamaño de un arreglo
len(arreglo)

#filtrar datos de una base de datos
equipos.filtered(lambda e: e.estado == 'disponible')



#para borrar cache(luego hay que volver a 
# montar los modelos y consultar en la base de datos)
env.cr.rollback()
env.invalidate_all()


# recorrer con condicionales
for equipo in esquipos:
    print("Nombre del equipo: "+ equipo_name)
    if (equipo.marca_id):
        print("marca :"+ rquipo.marca_id.name)


#ver el nombre de quien esta conectado
env.user.name





# ------------------ teoria de conjuntos -----------------------

# UNION

a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a | b

>>> equipo.prestamos.equipo(1, 2, 3, 4)


# INTERSECCION

a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a & b

>>> equipo.prestamos.equipo(2, 3)


# RESTA 

a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a - b

>>> equipo.prestamos.equipo(1,)


# consulta de grupos asociados o grupos usuarios

env.ref('base.group_user')
>>> res.groups(1,)

# consulta de contexto 

env.context
>>> {'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}


# privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

# Consutlas

Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'nueva laptop')])
Equipo.search([('estado', '=', 'disponible')])







def dominio_equipos(self, categoria=None, estado=None):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', 'proyector'))
    if estado:
        filtro.append(('estado', '=', 'disponible'))
    return self.env['equipo.prestamos.equipo'].search(filtro)

#Instancia de modelo
Etiqueta=env['equipo.prestamos.etiqueta']
Equipo=env['equipo.prestamos.equipo']
Prestamo= env['equipo.prestamos.prestamo']
#Recuperar datos de la base de datos
etiquetas= Etiqueta.search([])
equipos= Equipo.search([])
prestamos= Prestamo.search([])
#Imprimir ids
etiquetas
etiquetas.ids

# Ver vista de un campo especifico
etiquetas.mapped('name')


#Tamaño de un arreglo de modelos
len(arreglo)
len(etiquetas)

#Filtrar datos de la base de datos
equipos.filtered(lambda  e: e.estado == 'disponible')

#Ordenar datos
equipos.sorted('name', reverse=True)

#borrar cache de shell
env.cr.rollback()
env.invalidate_all() # luego volver a montar los modelos y consultar en base de datos

# Crear conjuntos
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
# Union
a|b
# Interseccion 
a & b
#Resta 
a - b

# Recorrer un recordset
Equipo=env['equipo.prestamos.equipo']
equipos= Equipo.search([])
for equipo in equipos:
    print('Nombre del equipo: ' + equipo.name)
    if (equipo.marca_id):
            print("marca: " +equipo.marca_id.name)


for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

#Ver el usuario conectado
env.user.name

# Consultar grupos de usuario
env.ref('base.group_user')

#Consulta de contexto
env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

#sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

# Consultas
Equipo.search([('estado','=','disponible')])  #Search simple
Equipo.search([('estado','=','disponible'),('name','=','Nueva laptop')]) #Search multiple

#Busqueda para paginación 
Equipo.search([], order ='name desc', limit=2, offset=0)

#Consulta 
for equipo in equipos:
    print('Equipo nombre', equipo.name)
    print('Equipo codigo', equipo.codigo)
 
Equipo nombre SILLA EJECUTIVA
Equipo codigo SILLA01
Equipo nombre Nueva laptop
Equipo codigo abc1
Equipo nombre Monitor HD 4K
Equipo codigo MON03
Equipo nombre MONITOR LG 32 PULGADAS
Equipo codigo LG01


for equipo in Equipo.search([], order ='name desc', limit=4, offset=0):
    print('Equipo nombre', equipo.name)

Equipo nombre SILLA EJECUTIVA
Equipo nombre Nueva laptop
Equipo nombre Monitor HD 4K
Equipo nombre MONITOR LG 32 PULGADAS

#Consulta útil
#Conteo
Equipo.search_count([])
#Dominios de rango
Equipo.search([('estado','=','disponible')]) 
Equipo.search([('estado','!=','disponible')]) 
Equipo.search([('estado','in',['disponible','mantenimiento'])]) 
Equipo.search_count([('name','like','MONI')])
Equipo.search_count([('name','ilike','moni')])
Equipo.search([('estado','not in',['disponible','mantenimiento'])]) 
Equipo.search_count([('name','not like','MONI')])
Equipo.search_count([('id','>=','3')])
Equipo.search_count([('id','>=','3')])
Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')]) #OR
Equipo.search([('estado','=','disponible'),'|',('categoria','=','impresora'),('estado','=','mantenimiento')]) #compuesta


def dominio_equipos(categoria=None,solo_disponibles=False):
    filtro=[]
    if categoria:
        filtro.append(('categoria','=',categoria))
    if solo_disponibles:
        filtro.append(('estado','=','disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)

equipos=dominio_equipos(categoria='proyector', estado='disponible').search([])