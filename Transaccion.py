class Transaccion():
    '''Esta clase sirve para representar una transacción real'''
    def __init__(self,numeroTransaccion,referenciaCuenta,monto):
        '''Creamos el objeto que nos va a inicializar y representar los objetos de tipo transaccion

        Parametros o argumentos de la clase transacción

        numeroTransaccion: es una cadena(string) que se pide por teclado a el usuario y representa el numero de la tranasacción
        referenciaCuenta: es una cadena(string) que se pide por teclado a el usuario y es el dato que se asocia como una referencia de la cuenta del cliente
        monto: es una cadena(string) que se pide por teclado a el usuario y es iniciamente en 0 y representa la cantidad de dinero en la cuenta del cliente para las transacciones
        '''
        self.__numeroTransaccion = numeroTransaccion
        self.__referenciaCuenta = referenciaCuenta
        self.__monto = monto
    #Metodos Getter y Setter
    def getNumeroTransaccion(self):
        '''sirve para mostrar los datos que estan en el numero de referencia ya que los atributos son privados y sin ellos no podriamos realizar esta accion que es necesaria en funcianamiento del programama'''
        return self.__numeroTransaccion
    def getReferenciaCuenta(self):
        '''Sirve para visualizar los datos que esten almacenados en referenciia cuenta'''
        return self.__referenciaCuenta
    def getMonto(self):
        '''Sirve para visualizar la cantidad de dinero que esta asociada a una de las cuentas del cliente'''
        return self.__monto
        
    
    def setNumeroTransaccion(self,numeroTransaccion):
        '''Modifica el numero de la transaccion, pero no esta siendo utilizado en la implementacion del programa'''
        self.__numeroTransaccion = numeroTransaccion  
    def setReferenciaCuenta(self,referenciaCuenta):
        '''Modifica la referencua de la cuenta del cliente pero no se esta utilizando en la implementacion dek programa'''
        self.__referenciaCuenta = referenciaCuenta
    def setMonto(self,monto):
        '''Modifica el saldo de cuenta asociada a el cliente cuando se realiza una transaccion, ya sea Depositar o retirar el saldo de la cuenta'''
        self.__monto = monto


    def realizarTransaccion(self,monto):
        '''Este metodo me permite relizar transaccion, y se usaria en las clases hijas que serian Deposito y Retiro'''
        pass