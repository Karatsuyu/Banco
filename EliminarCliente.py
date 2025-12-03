import tkinter as tk
from tkinter import *
from tkinter import messagebox

class EliminarCliente():

    def eliminarCliente(self):
        cedula = self.txtCedula.get()
        if len(cedula) > 0:
            confirmacion = messagebox.askyesno('Confirmar Eliminación', 
                                              f'¿Está seguro de eliminar al cliente con cédula {cedula}?')
            if confirmacion:
                resultado = self.corresponsal.eliminarCliente(cedula)
                if resultado:
                    messagebox.showinfo('Confirmación', 'Cliente eliminado exitosamente')
                    self.limpiarCampos()
                else:
                    messagebox.showerror('Error', f'No se encontró el cliente con cédula {cedula}')
        else:
            messagebox.showwarning('Advertencia', 'Ingrese el número de cédula')


    def buscarCliente(self):
        cedula = self.txtCedula.get()
        encontrado = False
        if len(cedula) > 0:
            self.clientes = self.corresponsal.serializador.leerArchivo()
            for cliente in self.clientes:
                clientes = self.corresponsal.serializador.leerArchivo()
                if cliente.getCedula() == self.txtCedula.get():
                    encontrado = True
            if encontrado == True:
                self.mostrarBotonEliminar()
                messagebox.showinfo('Confimación', f'El Ciente con cedula {cedula} si Existe')

            
            else:
                self.ocultarBotonEliminar()
                messagebox.showwarning('Advertencia', 'Cliente no encontrado.')

            '''if cliente_encontrado:
                self.mostrarBotonEliminar()
                messagebox.showinfo('Cliente encontrado', f'Nombre: {cliente_encontrado["nombre"]} {cliente_encontrado["apellido"]}')
            else:
                self.ocultarBotonEliminar()
                messagebox.showwarning('Advertencia', 'Cliente no encontrado.')'''




    def mostrarBotonEliminar(self):
        self.btnEliminar.config(state=tk.NORMAL)

    def ocultarBotonEliminar(self):
        self.btnEliminar.config(state=tk.DISABLED)

    def limpiarCampos(self):
        self.txtCedula.delete(0, tk.END)
        self.ocultarBotonEliminar()


    def __init__(self, menu, corresponsal):
        self.ventana = tk.Toplevel(menu)
        self.ventana.title('Gestionar Usuarios')
        self.ventana.resizable(0,0)
        self.ventana.geometry('300x279')
        self.ventana.focus_set()

        self.corresponsal = corresponsal


        self.lblTitulo = tk.Label(self.ventana,text='Crear Usuario')
        self.lblTitulo.grid(row=0,column =1)
        self.lblCedula = tk.Label(self.ventana, text='Cedula*:')
        self.lblCedula.grid(row=2, column=0)
        self.lblNombre = tk.Label(self.ventana, text='Nombre*:')
        self.lblNombre.grid(row=3, column=0)
        self.lblApellido = tk.Label(self.ventana, text='Apellido*:')
        self.lblApellido.grid(row=4, column=0)
        self.lblTelefono = tk.Label(self.ventana, text='Telefono*:')
        self.lblTelefono.grid(row=5,column=0)
        self.lblCorreoElectronico = tk.Label(self.ventana, text='Correo Electrónico')
        self.lblCorreoElectronico.grid(row=6, column=0)
        self.txtCedula = tk.Entry(self.ventana, width=20)
        self.txtCedula.grid(row=2,column=1)
        self.txtNombre = tk.Entry(self.ventana, width=20, state='disabled')
        self.txtNombre.grid(row=3,column=1)
        self.txtApellido = tk.Entry(self.ventana, width=20, state='disabled')
        self.txtApellido.grid(row=4,column=1)
        self.txtTelefono = tk.Entry(self.ventana, width=20, state='disabled')
        self.txtTelefono.grid(row=5,column=1)
        self.txtCorreoElectronico = tk.Entry(self.ventana, width=20, state='disabled')
        self.txtCorreoElectronico.grid(row=6,column=1)
        self.btnBuscar = tk.Button(self.ventana, text='Buscar', command=lambda:self.buscarCliente())
        self.btnBuscar.grid(row=2, column=2, columnspan=2)
        self.btnEliminar = tk.Button(self.ventana, text='Eliminar', command=lambda:self.eliminarCliente(), state=tk.DISABLED)
        self.btnEliminar.grid(row=7, column=0, columnspan=2)
        self.btnLimpiar = tk.Button(self.ventana, text='Limpiar', command=lambda:self.limpiarCampos())
        self.btnLimpiar.grid(row=7,column=1,columnspan=2)
        self.btnSalir = tk.Button(self.ventana, text='Salir', command=lambda:self.salirP())
        self.btnSalir.grid(row=7,column=2, columnspan=2)
    
    def salirP(self):
        self.ventana.destroy()