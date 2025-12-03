import tkinter as tk
from tkinter import *
from tkinter import messagebox

class RealizarDeposito():
    
    def buscarCuenta(self):
        numeroCuenta = self.txtNumeroCta.get()
        if len(numeroCuenta) > 0:
            cuentaEncontrada = self.corresponsal.buscarCuenta(numeroCuenta)
            if cuentaEncontrada:
                self.lblSaldoActual.config(text=f"Saldo Actual: ${cuentaEncontrada.getSaldo():,.2f}")
                self.txtMonto.config(state=tk.NORMAL)
                self.btnDepositar.config(state=tk.NORMAL)
                messagebox.showinfo('Confirmación', f'Cuenta encontrada')
            else:
                messagebox.showwarning('Advertencia', f'La cuenta {numeroCuenta} no existe')
                self.txtMonto.config(state=tk.DISABLED)
                self.btnDepositar.config(state=tk.DISABLED)
        else:
            messagebox.showwarning('Advertencia', 'Ingrese el número de cuenta')

    def realizarDeposito(self):
        numeroCuenta = self.txtNumeroCta.get()
        try:
            monto = float(self.txtMonto.get())
            if monto <= 0:
                messagebox.showwarning('Advertencia', 'El monto debe ser mayor a 0')
                return
            
            resultado = self.corresponsal.realizarDeposito(numeroCuenta, monto)
            if resultado:
                cuentaActualizada = self.corresponsal.buscarCuenta(numeroCuenta)
                messagebox.showinfo('Éxito', f'Depósito realizado exitosamente\nNuevo saldo: ${cuentaActualizada.getSaldo():,.2f}')
                self.limpiarCampos()
            else:
                messagebox.showerror('Error', 'No se pudo realizar el depósito')
        except ValueError:
            messagebox.showwarning('Advertencia', 'Ingrese un monto válido')

    def limpiarCampos(self):
        self.txtNumeroCta.delete(0, tk.END)
        self.txtMonto.delete(0, tk.END)
        self.lblSaldoActual.config(text="Saldo Actual: $0.00")
        self.txtMonto.config(state=tk.DISABLED)
        self.btnDepositar.config(state=tk.DISABLED)

    def salir(self):
        self.ventana.destroy()

    def __init__(self, menu, corresponsal):
        self.ventana = tk.Toplevel(menu)
        self.ventana.title('Realizar Depósito')
        self.ventana.resizable(0, 0)
        self.ventana.focus_set()
        self.ventana.geometry('400x250')
        self.ventana.configure(bg='#f0f0f0')

        self.corresponsal = corresponsal

        # Título
        lblTitulo = tk.Label(self.ventana, text='Realizar Depósito', font=('Arial', 14, 'bold'), bg='#f0f0f0')
        lblTitulo.grid(row=0, column=0, columnspan=3, pady=15)

        # Número de cuenta
        lblNumeroCta = tk.Label(self.ventana, text='Número de Cuenta*:', bg='#f0f0f0')
        lblNumeroCta.grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.txtNumeroCta = tk.Entry(self.ventana, width=20)
        self.txtNumeroCta.grid(row=1, column=1, pady=5)
        btnBuscar = tk.Button(self.ventana, text='Buscar', command=self.buscarCuenta, bg='#4CAF50', fg='white')
        btnBuscar.grid(row=1, column=2, padx=5)

        # Saldo actual
        self.lblSaldoActual = tk.Label(self.ventana, text='Saldo Actual: $0.00', bg='#f0f0f0', font=('Arial', 10, 'bold'))
        self.lblSaldoActual.grid(row=2, column=0, columnspan=3, pady=10)

        # Monto
        lblMonto = tk.Label(self.ventana, text='Monto a Depositar*:', bg='#f0f0f0')
        lblMonto.grid(row=3, column=0, padx=10, pady=5, sticky='e')
        self.txtMonto = tk.Entry(self.ventana, width=20, state=tk.DISABLED)
        self.txtMonto.grid(row=3, column=1, pady=5)

        # Botones
        frame_botones = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_botones.grid(row=4, column=0, columnspan=3, pady=20)

        self.btnDepositar = tk.Button(frame_botones, text='Depositar', command=self.realizarDeposito, 
                                      bg='#2196F3', fg='white', width=10, state=tk.DISABLED)
        self.btnDepositar.grid(row=0, column=0, padx=5)

        btnLimpiar = tk.Button(frame_botones, text='Limpiar', command=self.limpiarCampos, 
                              bg='#FF9800', fg='white', width=10)
        btnLimpiar.grid(row=0, column=1, padx=5)

        btnSalir = tk.Button(frame_botones, text='Salir', command=self.salir, 
                            bg='#f44336', fg='white', width=10)
        btnSalir.grid(row=0, column=2, padx=5)
