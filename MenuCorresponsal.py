import tkinter as tk
from tkinter import *
from tkinter import messagebox
from Corresponsal import Corresponsal
from RegistrarCliente import RegistrarCliente
from EliminarCliente import EliminarCliente
from CrearCuenta import CrearCuenta
from EliminarCuenta import EliminarCuenta
from RealizarDeposito import RealizarDeposito
from RealizarRetiro import RealizarRetiro
from GenerarReporte import GenerarReporte


class MenuC():
    def salirP(self):
        seguro = messagebox.askquestion('Confirmación', '¿Está seguro de salir?')
        if (seguro == 'yes'):
            self.ventana.destroy()
            self.ventanaLogin.destroy()  # Cerrar también la ventana de login
        else:
            pass
    
    def registrarCliente(self):
        RegistrarCliente(self.ventana, self.corresponsal)

    def eliminarCliente(self):
        EliminarCliente(self.ventana, self.corresponsal)

    def crearCuenta(self):
        CrearCuenta(self.ventana, self.corresponsal)

    def eliminarCuenta(self):
        EliminarCuenta(self.ventana, self.corresponsal)
    
    def realizarDeposito(self):
        RealizarDeposito(self.ventana, self.corresponsal)
    
    def realizarRetiro(self):
        RealizarRetiro(self.ventana, self.corresponsal)
    
    def generarReporte(self):
        GenerarReporte(self.ventana, self.corresponsal)

    def __init__(self, loggin, corresponsal):
        self.ventanaLogin = loggin
        self.ventana = tk.Toplevel(loggin)
        self.ventana.geometry('800x500')
        self.ventana.focus_set()
        self.ventana.title('Sistema de Gestión Financiera')
        self.ventana.resizable(0, 0)
        self.ventana.configure(bg='#f5f5f5')
        
        self.corresponsal = corresponsal
        
        # Cerrar aplicación completa al cerrar esta ventana
        self.ventana.protocol("WM_DELETE_WINDOW", self.salirP)

        # Crear menú
        self.menu = tk.Menu(self.ventana)
        self.ventana.config(menu=self.menu)
        
        # Menú Clientes
        menuClientes = tk.Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Gestionar Clientes', menu=menuClientes)
        menuClientes.add_command(label='Registrar Cliente', command=self.registrarCliente)
        menuClientes.add_separator()
        menuClientes.add_command(label='Eliminar Cliente', command=self.eliminarCliente)

        # Menú Cuentas
        menuCuentas = tk.Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Gestionar Cuentas', menu=menuCuentas)
        menuCuentas.add_command(label='Crear Cuenta', command=self.crearCuenta)
        menuCuentas.add_separator()
        menuCuentas.add_command(label='Eliminar Cuenta', command=self.eliminarCuenta)

        # Menú Transacciones
        menuTransaccion = tk.Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Gestionar Transacciones', menu=menuTransaccion)
        menuTransaccion.add_command(label='Realizar Depósito', command=self.realizarDeposito)
        menuTransaccion.add_separator()
        menuTransaccion.add_command(label='Realizar Retiro', command=self.realizarRetiro)

        # Menú Consultas
        menuConsultas = tk.Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Consultas y Reportes', menu=menuConsultas)
        menuConsultas.add_command(label='Generar Reporte de Cuentas', command=self.generarReporte)

        # Menú Salir
        self.menu.add_command(label='Salir', command=self.salirP)
        
        # Contenido principal
        frame_header = tk.Frame(self.ventana, bg='#3f51b5', height=80)
        frame_header.pack(fill='x')
        
        lblBienvenido = tk.Label(frame_header, 
                                text=f'Bienvenido Corresponsal {corresponsal.getNombre()} {corresponsal.getApellido()}',
                                font=('Arial', 16, 'bold'), bg='#3f51b5', fg='white')
        lblBienvenido.pack(pady=25)
        
        # Frame central con información
        frame_central = tk.Frame(self.ventana, bg='#f5f5f5')
        frame_central.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Tarjetas de información
        self.crear_tarjeta_info(frame_central, 'Total Clientes', 
                               str(len(self.corresponsal.clientes)), '#4CAF50', 0, 0)
        self.crear_tarjeta_info(frame_central, 'Total Cuentas', 
                               str(len(self.corresponsal.cuentas)), '#2196F3', 0, 1)
        self.crear_tarjeta_info(frame_central, 'Total Depósitos', 
                               str(len(self.corresponsal.deposito)), '#FF9800', 1, 0)
        self.crear_tarjeta_info(frame_central, 'Total Retiros', 
                               str(len(self.corresponsal.retiro)), '#f44336', 1, 1)
        
        # Información del corresponsal
        frame_info = tk.LabelFrame(frame_central, text='Información del Corresponsal', 
                                   bg='white', font=('Arial', 10, 'bold'), 
                                   relief='raised', borderwidth=2)
        frame_info.grid(row=2, column=0, columnspan=2, pady=20, padx=10, sticky='ew')
        
        info_text = f"""
        Nombre: {corresponsal.getNombre()} {corresponsal.getApellido()}
        Cédula: {corresponsal.getCedula()}
        Teléfono: {corresponsal.getTelefono()}
        Correo: {corresponsal.getCorreoElectronico()}
        Corresponsal: {corresponsal.getNombreCorresponsal()}
        Dirección: {corresponsal.getDireccion()}
        """
        
        lblInfo = tk.Label(frame_info, text=info_text, bg='white', 
                          font=('Arial', 10), justify='left')
        lblInfo.pack(padx=20, pady=10)
    
    def crear_tarjeta_info(self, parent, titulo, valor, color, row, col):
        frame = tk.Frame(parent, bg=color, relief='raised', borderwidth=2)
        frame.grid(row=row, column=col, padx=15, pady=15, sticky='nsew')
        
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        lblTitulo = tk.Label(frame, text=titulo, bg=color, fg='white', 
                            font=('Arial', 12, 'bold'))
        lblTitulo.pack(pady=10)
        
        lblValor = tk.Label(frame, text=valor, bg=color, fg='white', 
                           font=('Arial', 24, 'bold'))
        lblValor.pack(pady=5, padx=40)
        
        frame.configure(width=200, height=120)
        frame.grid_propagate(False)


        


