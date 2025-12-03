from Reporte import Reporte
from Cuenta import Cuenta
from Cliente import Cliente
from Usuario import Usuario
from Deposito import Deposito
from Retiro import Retiro
from Analizador import Analizador
from Serializador import Serializador
from SerializadorC import SerializadorC
from SerializadorD import SerializadorD
from SerializadorR import SerializadorR

#holaMumdo = print('Hola Mummdo')


class Corresponsal(Usuario):
    '''Clase para reprensetar un Corresponsal'''
    def __init__(self, nombre, apellido, cedula, telefono, correoElectronico,nombreCorresponsal,direccion):
        Usuario.__init__(self,nombre,apellido,cedula,telefono,correoElectronico)
        '''Creamos y almacenmos a los corresposales, la clase corresponsal hereda la mayoria de los atributos de su clase padre

        Parámetros:
        - nombre: Heredado.
        - apellido: Heredado.
        - cedula: Heredado.
        - telefono: Heredado.
        - correoElectronico: Heredado.
        - nombreCorresponsal: Nombre específico del corresponsal que es de tipo string
        - direccion: Dirección del corresponsal que es de tipo string
        Adicicional a esto esta calse almacena las listas de cada una de las clases que crear objetos, como lo son las clases, Cliente,Cuenta,Deposito,Retiro
        
        '''
        self.__nombreCorresponsal = nombreCorresponsal
        self.__direccion = direccion
        self.serializador = Serializador()#Serializador para guardar los datos de todos los Clientes
        self.serializadorC = SerializadorC()#Serializador para guardar los datos de todas las Cuentas
        self.serializadorD = SerializadorD()#Serializador para guardar todos los depositos
        self.serializadorR = SerializadorR()#Serializador para guardar todos los retiros
        self.clientes = self.serializador.leerArchivo()
        self.cuentas = self.serializadorC.leerArchivo()
        self.deposito = self.serializadorD.leerArchivo()
        self.retiro = self.serializadorR.leerArchivo()

    def getNombreCorresponsal(self):
        '''Metodo consultor para la informacion en en nombre del corresponsal, no se utiliza por que el corresponsal es estatico'''
        return self.__nombreCorresponsal
    def getDireccion(self):
        '''Metodo consultor para ver la informacion de la direccion del corresponsal, no funcianoa por que el corresponsal es estatico'''
        return self.__direccion
    def setNombreCorresponsal(self,nombreCorresponsal):
        '''Metodo madificador para cambiar la informacion de el nombre del corresponsal, que no esta funcionando'''
        self.__nombreCorresponsal = nombreCorresponsal
    def setDireccion(self,direccion):
        '''Metodo modificador para camdiar la informacion de la direccion del corresponsal, que no esta funcionando'''
        self.__direccion = direccion

    def crearCliente(self,clientes,nombre,apellido,cedula,telefono,correo):
        '''Este metodo me permite crear un objetos de tipo cliente o los clientes como tal, recibe como parametro a arguemnto una lista de clientes que esta instaciada en esta misma clase
        crea un cliente y lo añade a la lista mencionada
        '''
        '''cedulaC = input('Ingrese la cedula del Cliente: ')
        if len(cedulaC) <= 10:
                    cedula = cedulaC
                    nombre = input('ingrese el nombre del cliente: ')
                    apellido = input('Ingrese el apellido del cliente: ')
                    telefono = input('Ingrese el telefono del cliente: ')
                    correo = input('Ingrese el correo del cliente: ')'''
        miCliente = Cliente(nombre, apellido, cedula, telefono, correo)
        self.clientes.append(miCliente)
        # Reescribir todo el archivo con todos los clientes
        texto = ''
        for cliente in self.clientes:
            texto = texto + cliente.getCedula() + '\n'
            texto = texto + cliente.getNombre() + '\n'
            texto = texto + cliente.getApellido() + '\n'
            texto = texto + cliente.getCorreoElectronico() + '\n'
            texto = texto + cliente.getTelefono() + '\n'
        self.serializador.sobreEscribirArchivo(texto)
        #print(f"Se ha ingresado el Cliente {miCliente.getNombre()} con Exito!.")

        '''else:
            print('El numero que ingreso no cumple los requisitos de una Cedula... :(')'''
        
    def crearCuenta(self, numeroCuenta, cedulaCliente):
        '''Este metodo de crear cuenta me toma como parametros o argumentos un numero de cuenta y cedula del cliente que me permite asociar la cuenta con el cliente
           y me añade la cuenta creada a la lista de cuentas
        '''
        cliente = None
        for c in self.clientes:
            if c.getCedula() == cedulaCliente :
                cliente = c
                break
        if cliente:
            # Crear la cuenta y asociarla al cliente y al corresponsal
            cuenta = Cuenta(numeroCuenta,0,cedulaCliente)
            self.cuentas.append(cuenta)
            # Reescribir todo el archivo con todas las cuentas
            texto = ''
            for cta in self.cuentas:
                texto = texto + cta.getNumeroCuenta() + '\n'
                texto = texto + str(cta.getSaldo()) + '\n'
                texto = texto + cta.getCedulaCliente() + '\n'
            self.serializadorC.sobreEscribirArchivo(texto)
            return True
        else:
            return False

    def realizarDeposito(self, numeroCuenta, monto):
        '''Realiza un depósito en una cuenta específica'''
        for c in self.cuentas:
            if c.getNumeroCuenta() == numeroCuenta:
                numeroTransaccion = str(len(self.deposito) + 1)
                miDeposito = Deposito(numeroTransaccion, numeroCuenta, monto)
                c.setSaldo(c.getSaldo() + monto)
                self.deposito.append(miDeposito)
                
                # Actualizar archivo de cuentas
                texto = ''
                for cuenta in self.cuentas:
                    texto = texto + cuenta.getNumeroCuenta() + '\n'
                    texto = texto + str(cuenta.getSaldo()) + '\n'
                    texto = texto + cuenta.getCedulaCliente() + '\n'
                self.serializadorC.sobreEscribirArchivo(texto)
                
                # Actualizar archivo de depósitos
                textoD = ''
                for deposito in self.deposito:
                    textoD = textoD + deposito.getNumeroTransaccion() + '\n'
                    textoD = textoD + deposito.getReferenciaCuenta() + '\n'
                    textoD = textoD + str(deposito.getMonto()) + '\n'
                self.serializadorD.sobreEscribirArchivo(textoD)
                return True
        return False

    def realizarRetiro(self, numeroCuenta, monto):
        '''Realiza un retiro en una cuenta específica'''
        for c in self.cuentas:
            if c.getNumeroCuenta() == numeroCuenta:
                if c.getSaldo() >= monto:
                    numeroTransaccion = str(len(self.retiro) + 1)
                    miRetiro = Retiro(numeroTransaccion, numeroCuenta, monto)
                    c.setSaldo(c.getSaldo() - monto)
                    self.retiro.append(miRetiro)
                    
                    # Actualizar archivo de cuentas
                    texto = ''
                    for cuenta in self.cuentas:
                        texto = texto + cuenta.getNumeroCuenta() + '\n'
                        texto = texto + str(cuenta.getSaldo()) + '\n'
                        texto = texto + cuenta.getCedulaCliente() + '\n'
                    self.serializadorC.sobreEscribirArchivo(texto)
                    
                    # Actualizar archivo de retiros
                    textoR = ''
                    for retiro in self.retiro:
                        textoR = textoR + retiro.getNumeroTransaccion() + '\n'
                        textoR = textoR + retiro.getReferenciaCuenta() + '\n'
                        textoR = textoR + str(retiro.getMonto()) + '\n'
                    self.serializadorR.sobreEscribirArchivo(textoR)
                    return True
                else:
                    return False  # Saldo insuficiente
        return False  # Cuenta no encontrada


    def generarReporte(self):
        '''Genera un reporte de las cuentas asociasdas a los clientes, donde se muestra parte del numero de cuenta y del numero de cedula
           muestra el numero del saldo de cada una de las cuentas y edemas muestra el promedio de todos los saldos de las cuentas y me muestra el repote por consola
        '''
        promedio = Analizador.calcularSaldoPromedio(self,self.cuentas)
        if not self.cuentas:
            print("No hay cuentas para generar el reporte.")
            return

        print("Reporte de Cuentas:")
        print("{:<15} {:<20} {:<15}".format("Número de Cuenta", "Cédula del Cliente","Saldo Actual"))
        for cuenta in self.cuentas:
            numeroCuenta ='****' + cuenta.getNumeroCuenta()[-4:]
            #for cliente in self.clientes:
            #numeroCedula = '****' + cliente.getCedula()[-4:]

            clienteAsociado = next((cliente for cliente in self.clientes if cliente.getCedula() == cuenta.getCedulaCliente()),None)
            if clienteAsociado:
                numeroCedula = '****' + clienteAsociado.getCedula()[-4:]
                saldoActual = cuenta.getSaldo()
            ''' 
            #Asumo que el atributo cliente es una instancia de la clase Cliente
            cliente = cuenta.Cliente if hasattr(cuenta, 'Cliente') else None

            if cliente:
                #Asumo que cedulaCliente es un string
                cedulaFormateada = "****" + cliente.getCedula()[-4:]
            else:
                cedulaFormateada = "Cédula no válida"
            '''
            #saldo_inicial = cuenta.getSaldo()  # Asumo que hay un método getSaldo en la clase Cuenta
        #for c in self.cuentas:
            
            #saldoActual = cuenta.getSaldo()
            print("{:<15} {:<20} {:<15}".format(numeroCuenta,numeroCedula,saldoActual))
        print(f'{promedio}')
        print("Fin del Reporte.")

    def eliminarCuenta(self,numeroCuenta):
        '''Este metodo me permite eliminar las cuentas que estan saciandas a los clientes, y me recibe como parametro o argumento un numero de cuenta, que es el de la cuenta a eliminar
           y se valida que este la cuenta para eliminar la cuenta
        '''
        #numeroCuenta = input('Ingrese el numero de la Cuenta que desea Eliminar: ')
        encontrado = False
        for cuenta in self.cuentas:
            if (numeroCuenta == cuenta.getNumeroCuenta()):
                encontrado = True
                self.cuentas.remove(cuenta)
                break
                #print('La cuenta fue eliminada con exito..:)')
        '''if(encontrado == False):
            pass
            #print(f'La cuenta con numero {numeroCuenta} no se encontro')
        else:'''
        if encontrado:
            texto = ''
            for cuenta in self.cuentas:
                texto = texto+cuenta.getNumeroCuenta() +'\n'
                texto = str(texto+cuenta.getSaldo()) +'\n'
                texto = texto+cuenta.getCedulaCliente() +'\n'
            self.serializadorC.sobreEscribirArchivo(texto)
            return True #Para indicar que la cuenta fue encontrada y elliminada
        else:
            return False#para indicar que la cuenta no fue encontrada

    def eliminarCliente(self,cedulaCliente):
        '''Este metodo me permite eliminar un cliente ingresado, me pideo por parametro o argumento la cedula del cliente, para validar que el cliente esta ingresado para que se pueda eliminar'''
        encontrado = False
        for cliente in self.clientes:
            if (cedulaCliente == cliente.getCedula()):
                encontrado = True
                self.clientes.remove(cliente)
                break
        
        if encontrado:
            texto = ''
            for cliente in self.clientes:
                texto = texto + cliente.getCedula() + '\n'
                texto = texto + cliente.getNombre() + '\n'
                texto = texto + cliente.getApellido() + '\n'
                texto = texto + cliente.getCorreoElectronico() + '\n'
                texto = texto + cliente.getTelefono() + '\n'
            self.serializador.sobreEscribirArchivo(texto)
            return True
        else:
            return False



    def buscarClientePorCedula(self, cedula):
        for cliente in self.clientes:
            if cliente.getCedula() == cedula:
                return cliente  # Cliente encontrado
        return None  # Cliente no encontrado
    
    def buscarCuenta(self, numeroCuenta):
        for cuenta in self.cuentas:
            if cuenta.getNumeroCuenta() == numeroCuenta:
                return cuenta
        return None
        
