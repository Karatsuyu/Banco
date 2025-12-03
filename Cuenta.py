class Cuenta():
    '''Clase para representar una cuenta bancaria'''
    def __init__(self,numeroCuenta,saldo,cedulaCliente): 
        '''Permine crear e inicializar una una cuenta

        Parámetros:
        - numeroCuenta: Número de la cuenta que es de tipo string
        - saldo: Saldo inicial de la cuenta que es de tipo float por que se teinen que hacer operaciones con estos datos
        - cedulaCliente: Cédula del cliente asociado a la cuenta que es de tipo string
        '''
        self.__NumeroCuenta = numeroCuenta
        self.__saldo = saldo
        self.__cedulaCliente = cedulaCliente

    def getNumeroCuenta(self):
        '''Metodo consultor para ver los numeros de las cuentas'''
        return self.__NumeroCuenta
    def getSaldo(self):
        '''Metodo consultor para ver los saldos de las cuentas'''
        return self.__saldo
    def getCedulaCliente(self):
        '''Metodo consultor para ver la cedula del cliente en las cuentas'''
        return self.__cedulaCliente
    
    def setNumeroCuenta(self,numeroCuenta):
        '''Modificar numero de la cuenta, no se esta utilizando'''
        self.__NumeroCuenta = numeroCuenta
    def setSaldo(self,saldo):
        '''Modificar el saldo de la cuentas cuando se raaliza una transaccion'''
        self.__saldo = saldo
    def setCedulaCliente(self,cedulaCliente):
        '''Modificar la cedula de el cliente, no se esta utilizando'''
        self.__cedulaCliente = cedulaCliente


    
