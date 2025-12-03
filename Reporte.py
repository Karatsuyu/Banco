from Analizador import Analizador
from datetime import datetime
class Reporte():
    '''Esta clase me almacena los reportes de las cuentas de los clientes'''
    '''def generarReporte(self,ListaCuentas):
        if (len(ListaCuentas)== 0):
            print('Error, no hay niguna cuenta registrada...:(')
        else:
            promedio = Analizador.calcularSaldoPromedio(self,ListaCuentas)
            catidadCuentas = len(ListaCuentas)
            cuentaC = []
            cedulaC = []
            for cuenta in ListaCuentas:
                cedulaCliente = str(cuenta.getCedulaCliente())
                numeroCuenta = str(cuenta.getNumeroCuenta())
                privado1 = '****' + cedulaCliente[-4:]
                privado2 = '****' + numeroCuenta[-4:]
                cedulaC.append(privado1)
                cuentaC.append(privado2)

            print('La cedula de Cliente es:\n'+'\n'.join(cedulaC))
            print('El numero de la la Cuenta del Cliente es:\n'+'\n'.join(cuentaC))
            print(f'El numero total de Cuentas registradas es de: {catidadCuentas}')
            print(f'El saldo promedio de las Cuentas registrasdas es de: {promedio}')
            print('La fecha en la que se realizo el Reporte es:',datetime.now())'''

