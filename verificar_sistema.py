"""
Script de verificación del Sistema de Gestión Financiera
Este script verifica que todos los módulos se importen correctamente
"""

print("=" * 70)
print(" VERIFICACIÓN DEL SISTEMA DE GESTIÓN FINANCIERA")
print("=" * 70)

errores = []
exitosos = []

# Verificar importaciones
modulos = [
    ("Usuario", "Usuario.py"),
    ("Cliente", "Cliente.py"),
    ("Corresponsal", "Corresponsal.py"),
    ("Cuenta", "Cuenta.py"),
    ("Transaccion", "Transaccion.py"),
    ("Deposito", "Deposito.py"),
    ("Retiro", "Retiro.py"),
    ("Analizador", "Analizador.py"),
    ("Reporte", "Reporte.py"),
    ("Serializador", "Serializador.py"),
    ("SerializadorC", "SerializadorC.py"),
    ("SerializadorD", "SerializadorD.py"),
    ("SerializadorR", "SerializadorR.py"),
    ("SerializadorCorresponsal", "SerializadorCorresponsal.py"),
    ("Loggin", "Loggin.py"),
    ("MenuCorresponsal", "MenuCorresponsal.py"),
    ("RegistrarCliente", "RegistrarCliente.py"),
    ("EliminarCliente", "EliminarCliente.py"),
    ("CrearCuenta", "CrearCuenta.py"),
    ("EliminarCuenta", "EliminarCuenta.py"),
    ("RealizarDeposito", "RealizarDeposito.py"),
    ("RealizarRetiro", "RealizarRetiro.py"),
    ("GenerarReporte", "GenerarReporte.py"),
]

print("\n📦 Verificando módulos...")
print("-" * 70)

for modulo, archivo in modulos:
    try:
        exec(f"from {modulo} import *")
        exitosos.append(modulo)
        print(f"✅ {modulo:30} - OK")
    except Exception as e:
        errores.append((modulo, str(e)))
        print(f"❌ {modulo:30} - ERROR: {str(e)[:30]}")

print("\n" + "=" * 70)
print(f"📊 RESUMEN DE VERIFICACIÓN")
print("=" * 70)
print(f"✅ Módulos exitosos: {len(exitosos)}/{len(modulos)}")
print(f"❌ Módulos con errores: {len(errores)}/{len(modulos)}")

if errores:
    print("\n⚠️  ERRORES DETECTADOS:")
    print("-" * 70)
    for modulo, error in errores:
        print(f"  • {modulo}: {error}")
else:
    print("\n🎉 ¡TODOS LOS MÓDULOS SE IMPORTARON CORRECTAMENTE!")
    print("\n✨ El sistema está listo para usarse.")
    print("\n🚀 Para iniciar el sistema ejecuta:")
    print("   python MainP.py")
    print("\n🔐 Credenciales de acceso:")
    print("   Usuario: JulianEs")
    print("   Contraseña: 1098576021")

print("\n" + "=" * 70)
print(" Verificación completada")
print("=" * 70)
