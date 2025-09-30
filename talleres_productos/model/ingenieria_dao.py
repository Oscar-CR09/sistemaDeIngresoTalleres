from .conexion_db import ConexionDB
from tkinter import messagebox

def crear_tabla():
    conexion = ConexionDB()


    sql = '''
        CREATE TABLE productos(
        id_productos INTEGER PRIMARY  KEY AUTOINCREMENT,
        nombre VARCHAR(100),
        ubicacion VARCHAR(50),
        area VARCHAR(50),
        servicio VARCHAR(40),
        estatus VARCHAR(40),
        cantidad INTEGER

        )
        '''
    try:
        conexion.cursor.execute(sql)
        conexion.cerrar()

        titulo = 'Crear Registro'
        mensaje = 'Se creó la tabla en la base de datos exitosamente.'
        messagebox.showinfo(titulo, mensaje)
    except Exception as e:
        titulo = 'Crear Registro'
        mensaje = 'Error al crear la tabla: La tabla ya existe.'
        messagebox.showwarning(titulo, f'{mensaje}\n\nDetalle: {e}')
def borrar_tabla():
    conexion = ConexionDB()

    sql = 'Drop TABLE productos'
    try:
        conexion.cursor.execute(sql)
        conexion.cerrar()

        titulo = 'Borrar Registro'
        # Se sigue la misma lógica de corrección que en la función anterior.
        mensaje = 'La tabla de la base de datos se borró con éxito.'
        messagebox.showinfo(titulo, mensaje)
    except Exception as e:
        titulo = 'Borrar Registro'
        mensaje = 'Error al borrar la tabla: No existe o no se pudo eliminar.'
        messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')
class Productos:
    def __init__(self,nombre,ubicacion,area,servicio,estatus,cantidad):
        self.id_productos=None
        self.nombre=nombre
        self.ubicacion=ubicacion
        self.area=area
        self.servicio=servicio
        self.estatus=estatus
        self.cantidad=cantidad

    def __str_(self):
        return f'Productos[{self.nombre},{self.ubicacion},{self.area},{self.servicio},{self.estatus},{self.cantidad}]'
def guardar(productos):
    conexion = ConexionDB()

    sql = f""" INSERT INTO productos (nombre,ubicacion,area,servicio,estatus,cantidad)
    VALUES('{productos.nombre}','{productos.ubicacion}','{productos.area}','{productos.servicio}','{productos.estatus}','{productos.cantidad}')"""
    try:
        conexion.cursor.execute(sql)
        conexion.cerrar()
    except Exception as e:
        titulo = 'Conexion al Registro'
        mensaje = 'La tabla productos no esta creado en la base de datos'
        messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')
def listar():
    conexion = ConexionDB()

    lista_productos = []
    sql ='SELECT * FROM productos'

    try:
        conexion.cursor.execute(sql)
        lista_productos = conexion.cursor.fetchall()
        conexion.cerrar()
    except Exception as e:
        titulo = 'Conexion al Registro'
        mensaje = 'Crea la tabla productos en la base de datos '
        messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')

    return lista_productos
def editar(productos,id_producto):

    conexion = ConexionDB()

    sql = f"""UPDATE productos
    SET nombre ='{productos.nombre}',ubicacion='{productos.ubicacion}',area='{productos.area}',
    servicio='{productos.servicio}',estatus='{productos.estatus}',cantidad={productos.cantidad}
    WHERE id_productos = {id_producto} """

    try:
        conexion.cursor.execute(sql)
        conexion.cerrar()

    except Exception as e:
        titulo = 'Edicion de datos'
        mensaje = 'No se a realizado la edicion de este registro'
        messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')
def eliminar(id_producto):
    conexion =ConexionDB()
    sql =f'DELETE FROM productos WHERE id_productos = {id_producto}'

    try:
        conexion.cursor.execute(sql)
        conexion.cerrar()

    except Exception as e:
        titulo = 'Eliminar datos'
        mensaje = 'No se a realizado la Eliminacion del registro'
        messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')