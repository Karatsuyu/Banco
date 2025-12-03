class Usuario():
    '''Clase para crear y representar a datos de tipo Usuario'''
    def __init__(self,nombre,apellido,cedula,telefono,correoElectronico):
        '''El metodo consttrucctor para crear los Usurios nuevos
        Parámetros:
        - nombre: Nombre del usuario que se pide por consola que es de tipo (string)
        - apellido:Apellido del usuario es de tipo (string)
        - cedula: Cédula del usuario es de tipo (string)
        - telefono: Número de teléfono del usuario es de tipo (string)
        - correoElectronico: Correo electrónico del usuario es de tipo (string)
        '''
        self.__nombre = nombre
        self.__apellido = apellido
        self.__cedula = cedula
        self.__telefono = telefono
        self.__correoElectronico = correoElectronico

    def getNombre(self):
        '''Metedo consultor para ver los datos de el nombre de los Usuarios'''
        return self.__nombre 
    def getApellido(self):
        '''Metodo consultor para ver los datos de el  apellido de los Usuarios'''
        return self.__apellido
    def getCedula(self):
        '''Metodo consultor para ver los datos de las cedulas de los Usuarios'''
        return self.__cedula
    def getTelefono(self):
        '''Metodo consultor para ver los datos de los telefonos de los Usuarios'''
        return self.__telefono
    def getCorreoElectronico(self):
        '''Metodo consultor para ver los datos de los Correos electronicos de los Usuarios'''
        return self.__correoElectronico
    
    def setNombre(self,nombre):
        '''Modifica el nombre de los Usuarios'''
        self.__nombre = nombre
    def setApellido(self,apellido):
        '''Modifica el apellido de los Usuarios'''
        self.__apellido = apellido
    def setCedula(self,cedula):
        '''Modifica las cedulas del usuario pero la implementacion del programa no permite acerlo'''
        self.__cedula = cedula
    def setTelefono(self,telefono):
        '''Modifica el telefono de los clientes pero el programa no lo esta utilizando'''
        self.__telefono = telefono
    def setCorreoElectronico(self,correoElectronico):
        '''Modifica el correo de los clientes pero el programa no lo esta utilizando'''
        self.__correoElectronico = correoElectronico

    
    def __str__(self):
        '''Muestra la informacio de los clientes de forma coherente y entendible mediante un toString'''
        return f"{self.__nombre} {self.__apellido} - Cédula: {self.__cedula}, Teléfono: {self.__telefono}, Correo: {self.__correoElectronico}"

    

        