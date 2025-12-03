from Deposito import Deposito

class SerializadorD():
    def __init__(self):
        self.archivo = open('Depositos.txt', 'a')

    def getArchivo(self):
        return self.archivo
    
    def escribirArchivo(self,texto):
        self.archivo = open('Depositos.txt','a')
        self.archivo.write(texto)
        self.archivo.close()

    def sobreEscribirArchivo(self,texto):
        self.archivo = open('Depositos.txt','w')
        self.archivo.write(texto)
        self.archivo.close()

    def leerArchivo(self):
        numeroTransaccion = '' # i = 0
        referenciaCuenta = '' # i = 1
        monto = '' # i = 2
        depositos = []
        i  = 0
        try:
            self.archivo = open('Depositos.txt', 'r')
            for linea in self.archivo:
                if (i == 0):
                    numeroTransaccion = linea.strip()
                    i += 1
                elif (i == 1):
                    referenciaCuenta = linea.strip()
                    i += 1
                else:
                    monto = float(linea.strip())
                    i = 0   
                    miDeposito = Deposito(numeroTransaccion,referenciaCuenta,monto)
                    depositos.append(miDeposito)
            self.archivo.close()
        except FileNotFoundError:
            pass
        return depositos