import tkinter as tk
from tkinter import *
from tkinter import messagebox
from SerializadorCorresponsal import SerializadorCorresponsal
from MenuCorresponsal import MenuC

class Loggin():
    def salirApp(self):
        respuesta = messagebox.askquestion('Confirmación', '¿Está seguro de salir?')
        if (respuesta == 'yes'):
            self.ventana.destroy()
        else:
            pass
    
    def validarIngreso(self):
        usuario = self.txUsuario.get()
        password = self.txtPassword.get()
        
        if len(usuario) < 1 or len(password) < 1:
            messagebox.showwarning('Advertencia', 'Por favor complete todos los campos')
            return
            
        miSerializadorCorresponsal = SerializadorCorresponsal()
        listaCorresponsal = miSerializadorCorresponsal.leerArchivo()
        encontrado = False
        
        for corresponsal in listaCorresponsal:
            if(corresponsal.getNombre() == usuario and corresponsal.getCedula() == password):
                self.ventana.withdraw()  # Ocultar ventana de login
                miMenu = MenuC(self.ventana, corresponsal)
                encontrado = True
                break
        
        if not encontrado:
            messagebox.showwarning('Advertencia', 'Usuario y/o contraseña incorrectos')

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.geometry('450x350')
        self.ventana.title('Sistema de Gestión Financiera')
        self.ventana.resizable(0,0)
        self.ventana.configure(bg='#e8eaf6')
        
        # Frame principal con borde
        frame_principal = tk.Frame(self.ventana, bg='white', relief='raised', borderwidth=2)
        frame_principal.place(relx=0.5, rely=0.5, anchor='center', width=380, height=280)
        
        # Título
        self.lblTitulo = tk.Label(frame_principal, text='Iniciar Sesión', 
                                 font=('Arial', 18, 'bold'), bg='white', fg='#3f51b5')
        self.lblTitulo.pack(pady=20)
        
        # Frame para campos
        frame_campos = tk.Frame(frame_principal, bg='white')
        frame_campos.pack(pady=10)
        
        # Usuario
        self.lblUsuario = tk.Label(frame_campos, text='Usuario*:', 
                                   font=('Arial', 10), bg='white')
        self.lblUsuario.grid(row=0, column=0, padx=10, pady=15, sticky='w')
        self.txUsuario = tk.Entry(frame_campos, width=25, font=('Arial', 10))
        self.txUsuario.grid(row=0, column=1, padx=10, pady=15)
        
        # Contraseña
        self.lblPassword = tk.Label(frame_campos, text='Contraseña*:', 
                                    font=('Arial', 10), bg='white')
        self.lblPassword.grid(row=1, column=0, padx=10, pady=15, sticky='w')
        self.txtPassword = tk.Entry(frame_campos, width=25, font=('Arial', 10), show='●')
        self.txtPassword.grid(row=1, column=1, padx=10, pady=15)
        
        # Bind Enter key
        self.txtPassword.bind('<Return>', lambda e: self.validarIngreso())
        
        # Frame para botones
        frame_botones = tk.Frame(frame_principal, bg='white')
        frame_botones.pack(pady=20)
        
        self.btnIngresar = tk.Button(frame_botones, text='Ingresar', 
                                     command=self.validarIngreso,
                                     bg='#3f51b5', fg='white', 
                                     font=('Arial', 10, 'bold'),
                                     width=12, height=1,
                                     relief='flat',
                                     cursor='hand2')
        self.btnIngresar.grid(row=0, column=0, padx=10)
        
        self.btnSalir = tk.Button(frame_botones, text='Salir', 
                                 command=self.salirApp,
                                 bg='#f44336', fg='white', 
                                 font=('Arial', 10, 'bold'),
                                 width=12, height=1,
                                 relief='flat',
                                 cursor='hand2')
        self.btnSalir.grid(row=0, column=1, padx=10)
        
        # Footer
        lblFooter = tk.Label(frame_principal, text='Sistema Bancario v1.0', 
                            font=('Arial', 8), bg='white', fg='gray')
        lblFooter.pack(side='bottom', pady=5)

        self.ventana.mainloop()