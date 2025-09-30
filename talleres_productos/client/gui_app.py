import tkinter as tk
from tkinter import ttk
from model.ingenieria_dao import crear_tabla, borrar_tabla
from model.ingenieria_dao import Productos,guardar,listar,editar,eliminar
from tkinter import messagebox


def barra_menu(root):
    barra_menu=tk.Menu(root)
    root.config(menu=barra_menu,width=300,height=300)

    menu_inicio = tk.Menu(barra_menu,tearoff=0)
    barra_menu.add_cascade(label='Inicio',menu = menu_inicio)

    menu_inicio.add_command(label='Crear Registro en BD', command=crear_tabla)
    menu_inicio.add_command(label='Eliminar Registro en BD',command=borrar_tabla)
    menu_inicio.add_command(label='Salir',command=root.destroy)

    barra_menu.add_cascade(label='Consulta')
    barra_menu.add_cascade(label='Configuracion')
    barra_menu.add_cascade(label='Ayuda')
    
class Frame(tk.Frame):
    def __init__(self, root=None):
        super().__init__(root, width=600, height=520)

        self.root = root
        self.pack()
        #self.config(bg='white')
        self.id_producto = None

        self.campo_especiales()
        self.desabilitar_campos()
        self.tabla_pedidos()

    def campo_especiales(self):
        #Este campo es para ingresar los labeles para que se visualicen en el frame
        self.label_nombre = tk.Label(self,text="Nombre Articulo: ")
        self.label_nombre.config(font=('Arial',12,'bold'))
        self.label_nombre.grid(row=0,column=0,padx=10,pady=10)

        self.label_ubicacion = tk.Label(self, text="Ubicación: ")
        self.label_ubicacion.config(font=('Arial', 12, 'bold'))
        self.label_ubicacion.grid(row=1, column=0,padx=10,pady=10)

        self.label_area = tk.Label(self, text="Area: ")
        self.label_area.config(font=('Arial', 12, 'bold'))
        self.label_area.grid(row=2, column=0,padx=10,pady=10)

        self.label_servicio = tk.Label(self, text="Tipo/servicio: ")
        self.label_servicio.config(font=('Arial', 12, 'bold'))
        self.label_servicio.grid(row=3, column=0, padx=10, pady=10)

        self.label_estatus = tk.Label(self, text="Estatus: ")
        self.label_estatus.config(font=('Arial', 12, 'bold'))
        self.label_estatus.grid(row=4, column=0, padx=10, pady=10)

        self.label_cantidad = tk.Label(self, text="Cantidad: ")
        self.label_cantidad.config(font=('Arial', 12, 'bold'))
        self.label_cantidad.grid(row=5, column=0, padx=10, pady=10)

        #Campos de entrada
        self.mi_nombre=tk.StringVar()
        self.entry_nombre = tk.Entry(self,textvariable=self.mi_nombre)
        self.entry_nombre.config(width=50,font=('Arial', 12))
        self.entry_nombre.grid(row=0,column=1, padx=10, pady=10,columnspan=2)

        self.mi_ubicacion=tk.StringVar()
        self.entry_ubicacion = tk.Entry(self,textvariable=self.mi_ubicacion)
        self.entry_ubicacion.config(width=50,font=('Arial', 12))
        self.entry_ubicacion.grid(row=1, column=1, padx=10, pady=10,columnspan=2)

        self.mi_area=tk.StringVar()
        self.entry_area = tk.Entry(self,textvariable=self.mi_area)
        self.entry_area.config(width=50, font=('Arial', 12))
        self.entry_area.grid(row=2, column=1, padx=10, pady=10,columnspan=2)

        self.mi_servicio=tk.StringVar()
        self.entry_servicio = tk.Entry(self,textvariable=self.mi_servicio)
        self.entry_servicio.config(width=50, font=('Arial', 12))
        self.entry_servicio.grid(row=3, column=1, padx=10, pady=10,columnspan=2)

        service_options = ["","Entregado", "Pendiente", "Cancelado", "Regresado"]
        self.selected_estatus = tk.StringVar()

        self.combobox_estatus = ttk.Combobox(
            self,
            textvariable=self.selected_estatus,
            values=service_options,
            state="readonly"
        )
        self.combobox_estatus.set(service_options[0])
        self.combobox_estatus.config(width=50, font=('Arial', 12))
        self.combobox_estatus.grid(row=4, column=1, padx=10, pady=10,columnspan=2)

        self.mi_cantidad=tk.StringVar()
        self.entry_cantidad = tk.Entry(self,textvariable=self.mi_cantidad)
        self.entry_cantidad.config(width=50,font=('Arial', 12))
        self.entry_cantidad.grid(row=5, column=1, padx=10, pady=10,columnspan=2)

        #botones

        self.boton_nuevo=tk.Button(self,text="Nuevo",command = self.habilitar_campos)
        self.boton_nuevo.config(width=20,font=('Arial', 12,'bold'),
                                fg='#DAD5D6',bg='#158645',cursor='hand2',activebackground='#35BD6F')
        self.boton_nuevo.grid(row=6,column=0, padx=10, pady=10)

        self.boton_guardar = tk.Button(self, text="Guardar",command=self.guardar_datos)
        self.boton_guardar.config(width=20, font=('Arial', 12, 'bold'),
                                fg='#DAD5D6', bg='#1658A2', cursor='hand2', activebackground='#3586DF')
        self.boton_guardar.grid(row=6, column=1, padx=10, pady=10)

        self.boton_cancelar = tk.Button(self, text="cancelar",command=self.desabilitar_campos)
        self.boton_cancelar.config(width=20, font=('Arial', 12, 'bold'),
                                fg='#DAD5D6', bg='#BD152E', cursor='hand2', activebackground='#E15370')
        self.boton_cancelar.grid(row=6, column=2, padx=10, pady=10)
    def habilitar_campos(self):
        self.mi_nombre.set('')
        self.mi_ubicacion.set('')
        self.mi_area.set('')
        self.mi_servicio.set('')
        self.combobox_estatus.set('')
        self.mi_cantidad.set('')

        self.entry_nombre.config(state='normal')
        self.entry_ubicacion.config(state='normal')
        self.entry_area.config(state='normal')
        self.entry_servicio.config(state='normal')
        self.combobox_estatus.config(state='normal')
        self.entry_cantidad.config(state='normal')

        self.boton_guardar.config(state='normal')
        self.boton_cancelar.config(state='normal')
    def desabilitar_campos(self):
        self.id_producto=None

        self.mi_nombre.set('')
        self.mi_ubicacion.set('')
        self.mi_area.set('')
        self.mi_servicio.set('')
        self.combobox_estatus.set('')
        self.mi_cantidad.set('')

        self.entry_nombre.config(state='disabled')
        self.entry_ubicacion.config(state='disabled')
        self.entry_area.config(state='disabled')
        self.entry_servicio.config(state='disabled')
        self.combobox_estatus.config(state='disabled')
        self.entry_cantidad.config(state='disabled')

        self.boton_guardar.config(state='disabled')
        self.boton_cancelar.config(state='disabled')
    def guardar_datos(self):
        productos = Productos(
            self.mi_nombre.get(),
            self.mi_ubicacion.get(),
            self.mi_area.get(),
            self.mi_servicio.get(),
            self.combobox_estatus.get(),
            self.mi_cantidad.get(),
        )
        if self.id_producto == None:
            guardar(productos)
        else:
            editar(productos,self.id_producto)

        self.tabla_pedidos()
        self.desabilitar_campos()
    def tabla_pedidos(self):
        #recuperar la lsita de rpoductos
        self.lista_productos =listar()
        self.lista_productos.reverse()

        self.tabla =ttk.Treeview(self,
                                column=('Nombre','Ubicacion','area','T/Servicio','Estatus','Cantidad') )
        self.tabla.grid(row=7,column=0,columnspan=3,sticky='nse')
        #scroll para la tabla si excede 10 registros
        self.scroll = ttk.Scrollbar(self,
                                    orient='vertical',command=self.tabla.yview)
        self.scroll.grid(row=7,column=4,sticky='nse')
        self.tabla.configure(yscrollcommand=self.scroll.set)

        self.tabla.heading('#0',text='ID')
        self.tabla.heading('#1', text='Nombre')
        self.tabla.heading('#2', text='Ubicacion')
        self.tabla.heading('#3', text='Area')
        self.tabla.heading('#4', text='Servicio')
        self.tabla.heading('#5', text='Estatus')
        self.tabla.heading('#6', text='Cantidad')

        #Iterar la lista de productos crea los datos de la base de datos a la tabla
        for p in self.lista_productos:
            self.tabla.insert('',0,text=p[0],
                              values=(p[1],p[2],p[3],p[4],p[5],p[6]))

        #Boton Editar
        self.boton_editar = tk.Button(self, text="Editar",command=self.editar_datos)
        self.boton_editar.config(width=20, font=('Arial', 12, 'bold'),
                                fg='#DAD5D6', bg='#158645', cursor='hand2', activebackground='#35BD6F')
        self.boton_editar.grid(row=8, column=0, padx=10, pady=10)

        #Boton Eliminar
        self.boton_eliminar = tk.Button(self, text="Eliminar",command=self.eliminar_datos)
        self.boton_eliminar.config(width=20, font=('Arial', 12, 'bold'),
                                   fg='#DAD5D6', bg='#BD152E', cursor='hand2', activebackground='#E15370')
        self.boton_eliminar.grid(row=8, column=2, padx=10, pady=10)
    def editar_datos(self):

        try:
            self.id_producto = self.tabla.item(self.tabla.selection())['text']
            self.nombre_producto = self.tabla.item(
                self.tabla.selection())['values'][0]
            self.ubicacion_producto = self.tabla.item(
                self.tabla.selection())['values'][1]
            self.area_producto = self.tabla.item(
                self.tabla.selection())['values'][2]
            self.servicio_producto = self.tabla.item(
                self.tabla.selection())['values'][3]
            self.estatus_producto = self.tabla.item(
                self.tabla.selection())['values'][4]
            self.cantidad_producto = self.tabla.item(
                self.tabla.selection())['values'][5]

            self.habilitar_campos()

            self.entry_nombre.insert(0,self.nombre_producto)
            self.entry_ubicacion.insert(0, self.ubicacion_producto)
            self.entry_area.insert(0, self.area_producto)
            self.entry_servicio.insert(0, self.servicio_producto)
            self.combobox_estatus.insert(0, self.estatus_producto)
            self.entry_cantidad.insert(0, self.cantidad_producto)

        except Exception as e:
            titulo = 'Edicion de datos'
            mensaje = 'No se a realizado la edicion de este registro'
            messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')
    def eliminar_datos(self):

        try:
            self.id_producto = self.tabla.item(self.tabla.selection())['text']
            eliminar(self.id_producto)

            self.tabla_pedidos()
            self.id_producto=None

        except Exception as e:
            titulo = 'Eliminacion de datos'
            mensaje = 'No se a realizado la Eliminacion del registro'
            messagebox.showerror(titulo, f'{mensaje}\n\nDetalle: {e}')
