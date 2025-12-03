from Corresponsal import Corresponsal
class Main():
    '''Esta clase me permite ejecutar el programa, creando diferentes instancias de las clases para el funcianamiento de le menu interactivo'''
    def main():
        miCorresponsal = Corresponsal('Julian','Gutierrez','1098576021','3234378971','julian.estiven.gutierrez@correounivalle.edu.co','Segurito','Génova')
        listaClientes = []
        listaCuentas = []
        opcion = 999
        while (opcion != 0):
            opcion = int(input('Menu Principal\n1. Registrar Cliente\n2. Crear Cuenta\n3. Eliminar Cliente\n4. Eliminar Cuenta\n5. Realizar Transacción\n6. Generar Analisis Y Reporte\n0. Salir\n ʕ•́ᴥ•̀ʔっ'))
        #creacion de cliente
            if (opcion == 1):
                cuentas = []
                miCorresponsal.crearCliente(cuentas)
        #creacion de cuenta
            elif(opcion == 2):
                numeroCuenta = input("Ingrese el número de cuenta: ")
                cedulaCliente = input("Ingrese la cédula del cliente: ")
                miCorresponsal.crearCuenta(numeroCuenta, cedulaCliente)
        #realizar transaccion
            elif(opcion == 3):
                miCorresponsal.eliminarCliente(cedulaCliente)
            elif(opcion == 4):
                miCorresponsal.eliminarCuenta(numeroCuenta)
            elif(opcion == 5):
                miCorresponsal.realizarTransaccion()
            elif(opcion == 6):
                miCorresponsal.generarReporte()
            elif(opcion == 0):
                print('Hasta Pronto...')
            else:
                print('Opcion no valida...Intente nuevamente')

                
    main()   