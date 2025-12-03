import tkinter as tk
from tkinter import *
from tkinter import messagebox

class CrearCuenta():

    def buscarCedula1(self):
        cedula = self.txtCedula.get()
        if len(cedula) > 0:
            cliente_encontrado = self.corresponsal.buscarClientePorCedula(cedula)
            if cliente_encontrado:
                self.habilitarTextoCuentaCta()
                messagebox.showinfo('Confirmación', f'El Cliente con cedula {cedula} sí existe')
            else:
                messagebox.showinfo('Confirmación', f'El Cliente con cedula {cedula} no existe')
        else:
            messagebox.showwarning('Advertencia', 'Los campos con * son obligatorios')

    def buscarCedula(self):
        cedula = self.txtCedula.get()
        encontrado = False
        if len(cedula) > 0:
            self.clientes = self.corresponsal.serializador.leerArchivo()
            for cliente in self.clientes:
                #clientes = self.corresponsal.serializador.leerArchivo()
                if cliente.getCedula() == self.txtCedula.get():
                    encontrado = True
            if encontrado == True:
                self.habilitarTextoCuentaCta()
                messagebox.showinfo('Confimación', f'El Ciente con cedula {cedula} si Existe')
        else:
            messagebox.showwarning('Advertencia', 'Los campos con * son Obligatorios')

    def habilitarTextoCuentaCta(self):
        self.txtNumeroCta.config(state=tk.NORMAL)

    def salirCrearCuenta(self):
        seguro = messagebox.askquestion('Confirmacion', '¿Esta seguro de Salir?')
        if (seguro == 'yes'):
            self.ventana.destroy()
        else:
            pass


    def limpiarCampoCYC(self):
        self.txtCedula.delete(0, tk.END)
        self.txtNumeroCta.delete(0, tk.END)

    def agregarCuenta(self):
        numeroCedula = self.txtCedula.get()
        numeroCuenta = self.txtNumeroCta.get()

        if numeroCedula and numeroCuenta:
            resultado = self.corresponsal.crearCuenta(numeroCuenta, numeroCedula)
            if resultado:
                messagebox.showinfo('Confirmación', f'La cuenta {numeroCuenta} para el Cliente con Cedula {numeroCedula} fue creada con éxito')
                self.limpiarCampoCYC()
            else:
                messagebox.showerror('Error', 'No se pudo crear la cuenta')
        else:
            messagebox.showwarning('Advertencia', 'Los Campos con * son Obligatorios')



    def __init__(self, menu,corresponsal):
        self.ventana = tk.Toplevel(menu)
        self.ventana.title('Gestionar Cuenta')
        self.ventana.resizable(0,0)
        self.ventana.focus_set()
        self.ventana.geometry('300x150')

        self.corresponsal = corresponsal


        self.lblTitulo = tk.Label(self.ventana, text='Crear Cuenta')
        self.lblTitulo.grid(row=0, column=1, columnspan=2)

        self.lblCedula = tk.Label(self.ventana, text='Cedula*:')
        self.lblCedula.grid(row=1, column=0)
        self.lblSaldo = tk.Label(self.ventana, text='Saldo*:')
        self.lblSaldo.grid(row=2,column=0)
        self.lblNumeroCta = tk.Label(self.ventana, text='Numero Cta*:')
        self.lblNumeroCta.grid(row=3, column=0)
        self.txtCedula = tk.Entry(self.ventana, width=20)
        self.txtCedula.grid(row=1, column=1)
        self.txtSaldo = tk.Entry(self.ventana, width=20, state=tk.DISABLED)
        self.txtSaldo.grid(row=2,column=1)
        self.txtNumeroCta = tk.Entry(self.ventana, width=20, state=tk.DISABLED)
        self.txtNumeroCta.grid(row=3,column=1)
        self.btnAgregar = tk.Button(self.ventana, text='Agregar',command=lambda:self.agregarCuenta())
        self.btnAgregar.grid(row=4, column=0,columnspan=1)
        self.btnLimpiar = tk.Button(self.ventana, text='Limpiar', command=lambda:self.limpiarCampoCYC())
        self.btnLimpiar.grid(row=4,column=1,columnspan=1)
        self.btnSalir = tk.Button(self.ventana, text='Salir', command=lambda:self.salirCrearCuenta())
        self.btnSalir.grid(row=4,column=2,columnspan=1)
        self.btnBuscar = tk.Button(self.ventana, text='Buscar', command=self.buscarCedula1)
        self.btnBuscar.grid(row=1,column=3)
