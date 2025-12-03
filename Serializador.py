from Cliente import Cliente

class Serializador():
    '''Esta clase me permite dar persistencia a los datos, en este caso este serializador es para almacenar los datos de los clientes'''
    def __init__(self):
        self.archivo = open('Clientes.txt','a')#Crear el archivo en donde se almacenan todos los clientes

    def getArchivo(self):
        '''Para ver la informacion de el archivo'''
        return self.archivo

    def escribirArchivo(self,texto):
        '''El metodo de escribir archivo para escribir en el archivo los datos de los clientes'''
        self.archivo = open('Clientes.txt','a')#Escribir en el archivo
        self.archivo.write(texto)
        self.archivo.close()

    def sobreEscribirArchivo(self,texto):
        '''El metodo de Sobreescribir archivo para modificar en el archivo los datos de los clientes'''
        self.archivo = open('Clientes.txt','w')#Sobre Escribir Archivo
        self.archivo.write(texto)
        self.archivo.close()

    def leerArchivo(self):
        '''El metodo me permite almacenar la informacion que se pasa por el teclado y reconstruir le objeto para guardarlo'''
        cedula = '' #i = 0
        nombre = '' #i = 1
        apellido = ''#i = 2
        correoElectronico = ''#i = 3
        telefono = ''#i = 4
        clientes = []
        i = 0
        try:
            self.archivo = open('Clientes.txt', 'r')
            for linea in self.archivo:
                if (i == 0):
                    cedula = linea.strip()
                    i += 1
                elif(i == 1):
                    nombre = linea.strip()
                    i += 1
                elif(i == 2):
                    apellido = linea.strip()
                    i += 1
                elif(i == 3):
                    correoElectronico = linea.strip()
                    i += 1
                else:
                    telefono = linea.strip()
                    i = 0
                    miCliente = Cliente(nombre,apellido,cedula,telefono,correoElectronico)
                    clientes.append(miCliente)
            self.archivo.close()
        except FileNotFoundError:
            pass
        return clientes
    

    #Solo se documento una de los serializadores por que los demas funcionan igual
    

    




               


    