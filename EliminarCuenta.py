import tkinter as tk
from tkinter import *
from tkinter import messagebox


class EliminarCuenta():

    def eliminarCuenta(self):
        numeroCuenta = self.txtNumeroCta.get()
        if len(numeroCuenta) > 0:
            confirmacion = messagebox.askyesno('Confirmar Eliminación', 
                                              f'¿Está seguro de eliminar la cuenta {numeroCuenta}?')
            if confirmacion:
                resultado = self.corresponsal.eliminarCuenta(numeroCuenta)
                if resultado:
                    messagebox.showinfo('Confirmación', f'La cuenta con número {numeroCuenta} ha sido eliminada exitosamente')
                    self.limpiarCampoCYC()
                else:
                    messagebox.showerror('Error', f'La cuenta {numeroCuenta} no fue encontrada')
        else:
            messagebox.showwarning('Advertencia', 'Ingrese el número de cuenta')

    def buscarCuenta(self):
        numeroCuenta = self.txtNumeroCta.get()
        if len(numeroCuenta) >0:
            cuentaEncontrada = self.corresponsal.buscarCuenta(numeroCuenta)
            if cuentaEncontrada:
                messagebox.showinfo('Confirmación', f'La cuenta con numero {numeroCuenta} si Existe...:)')
            else:
                messagebox.showinfo('Confirmación', f'La cuenta con número {numeroCuenta} no Existe')
        else:
            messagebox.showwarning('Advertencia', 'Los campos con * son obligatorios')

    def salirCrearCuenta(self):
        seguro = messagebox.askquestion('Confirmacion', '¿Esta seguro de Salir?')
        if (seguro == 'yes'):
            self.ventana.destroy()
        else:
            pass

    def buscarCedula1(self):
        cedula = self.txtNumeroCta.get()
        if len(cedula) > 0:
            clienteEncontrado = self.corresponsal.buscarClientePorCedula(cedula)
            if clienteEncontrado:
                self.btnEliminar.config(state="normal")
                self.mostrarBotonEliminar()
                messagebox.showinfo('Confirmación', f'El Cliente con cedula {cedula} sí existe')
            else:
                self.ocultarBotonEliminar()
                messagebox.showinfo('Confirmación', f'El Cliente con cedula {cedula} no existe')
        else:
            messagebox.showwarning('Advertencia', 'Los campos con * son obligatorios')


    def limpiarCampoCYC(self):
        self.txtNumeroCta.delete(0, tk.END)


    def mostrarBotonEliminar(self):
        pass

    def ocultarBotonEliminar(self):
        self.btnEliminar.config(state=tk.DISABLED)




    def __init__(self, menu, corresponsal):
        self.ventana = tk.Toplevel(menu)
        self.ventana.title('Gestionar Cuenta')
        self.ventana.resizable(0,0)
        self.ventana.focus_set()
        self.ventana.geometry('300x150')

        self.corresponsal = corresponsal


        self.lblTitulo = tk.Label(self.ventana, text='Eliminar Cuenta')
        self.lblTitulo.grid(row=0, column=1, columnspan=2)

        self.lblCedula = tk.Label(self.ventana, text='Cedula*:')
        self.lblCedula.grid(row=1, column=0)
        self.lblSaldo = tk.Label(self.ventana, text='Saldo*:')
        self.lblSaldo.grid(row=2,column=0)
        self.lblNumeroCta = tk.Label(self.ventana, text='Numero Cta*:')
        self.lblNumeroCta.grid(row=3, column=0)
        self.txtCedula = tk.Entry(self.ventana, width=20,state=tk.DISABLED)
        self.txtCedula.grid(row=1, column=1)
        self.txtSaldo = tk.Entry(self.ventana, width=20, state=tk.DISABLED)
        self.txtSaldo.grid(row=2,column=1)
        self.txtNumeroCta = tk.Entry(self.ventana, width=20)
        self.txtNumeroCta.grid(row=3,column=1)
        self.btnBuscar = tk.Button(self.ventana, text='Buscar', command=lambda:self.buscarCuenta())
        self.btnBuscar.grid(row=3,column=3)

        espacioLinea = tk.Frame(self.ventana, height=10)
        espacioLinea.grid(row=4, column=0, columnspan=3)

        self.btnEliminar = tk.Button(self.ventana, text='Eliminar', command=lambda:self.eliminarCuenta())
        self.btnEliminar.grid(row=5, column=0,columnspan=1)
        self.btnLimpiar = tk.Button(self.ventana, text='Limpiar', command=lambda:self.limpiarCampoCYC())
        self.btnLimpiar.grid(row=5,column=1,columnspan=1)
        self.btnSalir = tk.Button(self.ventana, text='Salir', command=lambda:self.salirCrearCuenta())
        self.btnSalir.grid(row=5,column=2,columnspan=1)

    