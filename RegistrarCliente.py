import tkinter as tk
from tkinter import *
from tkinter import messagebox


class RegistrarCliente():
    def salirP(self):
        seguro = messagebox.askquestion('Confirmacion', '¿Esta seguro de Salir?')
        if (seguro == 'yes'):
            self.ventana.destroy()
        else:
            pass

    def registrarCliente(self):
        cedula = self.txtCedula.get()
        nombre = self.txtNombre.get()
        apellido = self.txtApellido.get()
        telefono = self.txtTelefono.get()
        correoElectronico = self.txtCorreoElectronico.get()
        if(len(cedula)>0 and len(nombre)>0 and len(apellido)>0 and len(telefono)>0 and len(correoElectronico)>0):
            self.clientes = self.corresponsal.serializador.leerArchivo()
            self.corresponsal.crearCliente(self.clientes, nombre,apellido,cedula,telefono,correoElectronico)
            messagebox.showinfo('Confirmación', 'Cliente Registrado Exitosamente... :)')
            #self.corresponsal.serializador.sobreEscribirArchivo(texto)
        else:
            messagebox.showwarning('Advertencia', 'Los campos con * son obligatorios')

    
    def limpiarCampos(self):
        self.txtCedula.delete(0, tk.END)
        self.txtNombre.delete(0, tk.END)
        self.txtApellido.delete(0, tk.END)
        self.txtTelefono.delete(0, tk.END)
        self.txtCorreoElectronico.delete(0, tk.END)

    def salirP(self):
        seguro = messagebox.askquestion('Confirmacion', '¿Esta seguro de Salir?')
        if (seguro == 'yes'):
            self.ventana.destroy()
        else:
            pass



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
        self.txtNombre = tk.Entry(self.ventana, width=20)
        self.txtNombre.grid(row=3,column=1)
        self.txtApellido = tk.Entry(self.ventana, width=20)
        self.txtApellido.grid(row=4,column=1)
        self.txtTelefono = tk.Entry(self.ventana, width=20)
        self.txtTelefono.grid(row=5,column=1)
        self.txtCorreoElectronico = tk.Entry(self.ventana, width=20)
        self.txtCorreoElectronico.grid(row=6,column=1)
        self.btnIngresar = tk.Button(self.ventana, text='Ingresar', command=lambda:self.registrarCliente())
        self.btnIngresar.grid(row=7, column=0,columnspan=2)
        self.btnLimpiar = tk.Button(self.ventana, text='Limpiar', command=lambda:self.limpiarCampos())
        self.btnLimpiar.grid(row=7,column=1,columnspan=2)
        self.btnSalir = tk.Button(self.ventana, text='Salir', command=lambda:self.salirP())
        self.btnSalir.grid(row=7,column=2, columnspan=2)

        
        