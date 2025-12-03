from Retiro import Retiro

class SerializadorR():
    def __init__(self):
        self.archivo = open('Retiros.txt', 'a')

    def getArchivo(self):
        return self.archivo
    
    def escribirArchivo(self,texto):
        self.archivo = open('Retiros.txt','a')
        self.archivo.write(texto)
        self.archivo.close()

    def sobreEscribirArchivo(self,texto):
        self.archivo = open('Retiros.txt','w')
        self.archivo.write(texto)
        self.archivo.close()

    def leerArchivo(self):
        numeroTransaccion = '' # i = 0
        referenciaCuenta = '' # i = 1
        monto = '' # i = 2
        retiros = []
        i  = 0
        try:
            self.archivo = open('Retiros.txt', 'r')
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
                    miRetiro = Retiro(numeroTransaccion,referenciaCuenta,monto)
                    retiros.append(miRetiro)
            self.archivo.close()
        except FileNotFoundError:
            pass
        return retiros