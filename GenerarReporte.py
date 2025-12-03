import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from Analizador import Analizador
from datetime import datetime

class GenerarReporte():
    
    def generarReporte(self):
        if not self.corresponsal.cuentas:
            messagebox.showwarning('Advertencia', 'No hay cuentas registradas para generar reporte')
            return
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Llenar tabla con datos
        for cuenta in self.corresponsal.cuentas:
            numeroCuenta = '****' + cuenta.getNumeroCuenta()[-4:]
            
            # Buscar cliente asociado
            clienteAsociado = next((cliente for cliente in self.corresponsal.clientes 
                                   if cliente.getCedula() == cuenta.getCedulaCliente()), None)
            
            if clienteAsociado:
                numeroCedula = '****' + clienteAsociado.getCedula()[-4:]
                nombreCliente = f"{clienteAsociado.getNombre()} {clienteAsociado.getApellido()}"
            else:
                numeroCedula = "N/A"
                nombreCliente = "N/A"
            
            saldoActual = f"${cuenta.getSaldo():,.2f}"
            
            self.tree.insert('', 'end', values=(numeroCuenta, numeroCedula, nombreCliente, saldoActual))
        
        # Calcular y mostrar estadísticas
        analizador = Analizador()
        totalCuentas = len(self.corresponsal.cuentas)
        saldoTotal = sum(cuenta.getSaldo() for cuenta in self.corresponsal.cuentas)
        promedioTexto = analizador.calcularSaldoPromedio(self.corresponsal.cuentas)
        
        self.lblEstadisticas.config(
            text=f"Total de Cuentas: {totalCuentas} | Saldo Total: ${saldoTotal:,.2f}\n{promedioTexto}"
        )
    
    def exportarReporte(self):
        if not self.corresponsal.cuentas:
            messagebox.showwarning('Advertencia', 'No hay datos para exportar')
            return
        
        try:
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombreArchivo = f"Reporte_Cuentas_{fecha}.txt"
            
            with open(nombreArchivo, 'w', encoding='utf-8') as archivo:
                archivo.write("=" * 80 + "\n")
                archivo.write(f"{'REPORTE DE CUENTAS':^80}\n")
                archivo.write(f"Corresponsal: {self.corresponsal.getNombreCorresponsal()}\n")
                archivo.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
                archivo.write("=" * 80 + "\n\n")
                
                archivo.write(f"{'Nº Cuenta':<15} {'Cédula':<15} {'Cliente':<30} {'Saldo':<15}\n")
                archivo.write("-" * 80 + "\n")
                
                for cuenta in self.corresponsal.cuentas:
                    numeroCuenta = '****' + cuenta.getNumeroCuenta()[-4:]
                    
                    clienteAsociado = next((cliente for cliente in self.corresponsal.clientes 
                                           if cliente.getCedula() == cuenta.getCedulaCliente()), None)
                    
                    if clienteAsociado:
                        numeroCedula = '****' + clienteAsociado.getCedula()[-4:]
                        nombreCliente = f"{clienteAsociado.getNombre()} {clienteAsociado.getApellido()}"
                    else:
                        numeroCedula = "N/A"
                        nombreCliente = "N/A"
                    
                    saldoActual = f"${cuenta.getSaldo():,.2f}"
                    
                    archivo.write(f"{numeroCuenta:<15} {numeroCedula:<15} {nombreCliente:<30} {saldoActual:<15}\n")
                
                archivo.write("\n" + "=" * 80 + "\n")
                analizador = Analizador()
                totalCuentas = len(self.corresponsal.cuentas)
                saldoTotal = sum(cuenta.getSaldo() for cuenta in self.corresponsal.cuentas)
                
                archivo.write(f"Total de Cuentas: {totalCuentas}\n")
                archivo.write(f"Saldo Total: ${saldoTotal:,.2f}\n")
                archivo.write(f"{analizador.calcularSaldoPromedio(self.corresponsal.cuentas)}\n")
                archivo.write("=" * 80 + "\n")
            
            messagebox.showinfo('Éxito', f'Reporte exportado exitosamente como:\n{nombreArchivo}')
        except Exception as e:
            messagebox.showerror('Error', f'No se pudo exportar el reporte:\n{str(e)}')
    
    def salir(self):
        self.ventana.destroy()
    
    def __init__(self, menu, corresponsal):
        self.ventana = tk.Toplevel(menu)
        self.ventana.title('Generar Reporte de Cuentas')
        self.ventana.resizable(0, 0)
        self.ventana.focus_set()
        self.ventana.geometry('750x500')
        self.ventana.configure(bg='#f0f0f0')
        
        self.corresponsal = corresponsal
        
        # Título
        lblTitulo = tk.Label(self.ventana, text='Reporte de Cuentas', 
                            font=('Arial', 16, 'bold'), bg='#f0f0f0')
        lblTitulo.pack(pady=15)
        
        # Frame para la tabla
        frame_tabla = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_tabla.pack(padx=20, pady=10, fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Tabla
        self.tree = ttk.Treeview(frame_tabla, 
                                 columns=('Cuenta', 'Cedula', 'Cliente', 'Saldo'),
                                 show='headings',
                                 yscrollcommand=scrollbar.set,
                                 height=12)
        
        self.tree.heading('Cuenta', text='Nº Cuenta')
        self.tree.heading('Cedula', text='Cédula')
        self.tree.heading('Cliente', text='Nombre Cliente')
        self.tree.heading('Saldo', text='Saldo')
        
        self.tree.column('Cuenta', width=120)
        self.tree.column('Cedula', width=120)
        self.tree.column('Cliente', width=250)
        self.tree.column('Saldo', width=150)
        
        self.tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Estadísticas
        self.lblEstadisticas = tk.Label(self.ventana, text='', 
                                       font=('Arial', 10), bg='#f0f0f0', 
                                       justify='left')
        self.lblEstadisticas.pack(pady=10)
        
        # Botones
        frame_botones = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_botones.pack(pady=15)
        
        btnGenerar = tk.Button(frame_botones, text='Generar Reporte', 
                              command=self.generarReporte,
                              bg='#4CAF50', fg='white', width=15, height=1)
        btnGenerar.grid(row=0, column=0, padx=5)
        
        btnExportar = tk.Button(frame_botones, text='Exportar a TXT', 
                               command=self.exportarReporte,
                               bg='#2196F3', fg='white', width=15, height=1)
        btnExportar.grid(row=0, column=1, padx=5)
        
        btnSalir = tk.Button(frame_botones, text='Salir', 
                            command=self.salir,
                            bg='#f44336', fg='white', width=15, height=1)
        btnSalir.grid(row=0, column=2, padx=5)
        
        # Generar reporte automáticamente al abrir
        self.generarReporte()
