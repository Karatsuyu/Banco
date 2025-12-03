from Usuario import Usuario
class Cliente(Usuario):
    '''Para representar a un cliente y crear los odjetos de tipo cliente,hereda todo de su clase padre'''
    def __init__(self,nombre,apellido,cedula,telefono,correoElectronico):
        Usuario.__init__(self,nombre,apellido,cedula,telefono,correoElectronico)

    

