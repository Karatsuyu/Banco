from datetime import datetime
class Analizador():
    '''def __init__(self,fecha):
        self.__fecha = fecha
    def getFecha(self):
        return self.__fecha
    def setFecha(self,fecha):
        self.__fecha = fecha'''
    
    def calcularSaldoPromedio(self,cuentas):
        cantidad = len(cuentas)
        acumulado = sum(saldo.getSaldo() for saldo in cuentas)
        promedioSaldo = acumulado/cantidad
        fecha = datetime.now()
        return f'El promedio de los saldos de las Cuentas es de: {promedioSaldo}' +'\n'f'Fecha Analisis: {fecha}'
    
        

    
