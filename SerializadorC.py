from Cuenta import Cuenta

class SerializadorC():
    def __init__(self):
        self.archivo = open('Cuentas.txt', 'a')

    def getArchivo(self):
        return self.archivo
    
    def escribirArchivo(self,texto):
        self.archivo = open('Cuentas.txt','a')
        self.archivo.write(texto)
        self.archivo.close()

    def sobreEscribirArchivo(self,texto):
        self.archivo = open('Cuentas.txt','w')
        self.archivo.write(texto)
        self.archivo.close()
    
    def leerArchivo(self):
        numeroCuenta = ''# i = 0
        saldo = 0.0 # i = 1
        cedulaCliente = '' # i = 2
        cuentas = []
        i = 0
        try:
            self.archivo = open('Cuentas.txt', 'r')
            for linea in self.archivo:
                if (i == 0):
                    numeroCuenta = linea.strip()
                    i += 1 
                elif(i == 1):
                    saldo = float(linea.strip())
                    i += 1
                else:
                    cedulaCliente = linea.strip()
                    i = 0
                    miCuenta = Cuenta(numeroCuenta,saldo,cedulaCliente)
                    cuentas.append(miCuenta)
            self.archivo.close()
        except FileNotFoundError:
            pass
        return cuentas

                
                
            

    
    