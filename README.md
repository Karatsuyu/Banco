# Sistema de Gestión Financiera - Corresponsal Bancario

## Descripción
Sistema bancario completo desarrollado en Python con interfaz gráfica (Tkinter) que permite a un corresponsal gestionar clientes, cuentas bancarias y transacciones (depósitos/retiros), además de generar reportes financieros con análisis de datos.

## Características Principales
- ✅ **Autenticación de usuarios** (Corresponsales)
- ✅ **Gestión de Clientes** (Crear, Eliminar, Buscar)
- ✅ **Gestión de Cuentas** (Crear, Eliminar, Consultar)
- ✅ **Transacciones Bancarias** (Depósitos y Retiros)
- ✅ **Generación de Reportes** (Con análisis de saldos promedios)
- ✅ **Persistencia de Datos** (Archivos de texto)
- ✅ **Interfaz Gráfica Moderna** (Tkinter con diseño Material Design)

## Tecnologías Utilizadas
- **Lenguaje:** Python 3.x
- **GUI:** Tkinter
- **Persistencia:** Archivos de texto plano (.txt)
- **Paradigma:** POO (Programación Orientada a Objetos)
- **Librerías:** datetime (para timestamps)

## Estructura del Proyecto
```
├── MainP.py                    # Punto de entrada principal
├── Loggin.py                   # Ventana de inicio de sesión
├── MenuCorresponsal.py         # Menú principal del sistema
├── Usuario.py                  # Clase base Usuario
├── Cliente.py                  # Clase Cliente (hereda de Usuario)
├── Corresponsal.py             # Clase Corresponsal (lógica principal)
├── Cuenta.py                   # Clase Cuenta bancaria
├── Transaccion.py              # Clase base Transacción
├── Deposito.py                 # Clase Depósito
├── Retiro.py                   # Clase Retiro
├── Analizador.py               # Análisis de datos financieros
├── Reporte.py                  # Generación de reportes (legacy)
├── RegistrarCliente.py         # Ventana para registrar clientes
├── EliminarCliente.py          # Ventana para eliminar clientes
├── CrearCuenta.py              # Ventana para crear cuentas
├── EliminarCuenta.py           # Ventana para eliminar cuentas
├── RealizarDeposito.py         # Ventana para depósitos
├── RealizarRetiro.py           # Ventana para retiros
├── GenerarReporte.py           # Ventana para reportes
├── Serializador.py             # Persistencia de Clientes
├── SerializadorC.py            # Persistencia de Cuentas
├── SerializadorD.py            # Persistencia de Depósitos
├── SerializadorR.py            # Persistencia de Retiros
├── SerializadorCorresponsal.py # Persistencia de Corresponsales
├── Clientes.txt                # Base de datos de clientes
├── Cuentas.txt                 # Base de datos de cuentas
├── Depositos.txt               # Registro de depósitos
├── Retiros.txt                 # Registro de retiros
└── Corresponsales.txt          # Base de datos de corresponsales
```

## Instalación y Ejecución

### Requisitos
- Python 3.7 o superior
- Tkinter (incluido por defecto en Python)

### Pasos para ejecutar
1. Clona o descarga el proyecto
2. Navega a la carpeta del proyecto
3. Ejecuta el archivo principal:
```bash
python MainP.py
```

## Credenciales de Acceso

**Usuario:** JulianEs  
**Contraseña:** 1098576021

## Uso del Sistema

### 1. Inicio de Sesión
- Ingresa tu usuario y contraseña
- Haz clic en "Ingresar"

### 2. Gestión de Clientes
- **Registrar:** Menú > Gestionar Clientes > Registrar Cliente
- **Eliminar:** Menú > Gestionar Clientes > Eliminar Cliente

### 3. Gestión de Cuentas
- **Crear:** Menú > Gestionar Cuentas > Crear Cuenta
  - Primero ingresa la cédula del cliente
  - Haz clic en "Buscar" para verificar
  - Ingresa el número de cuenta
- **Eliminar:** Menú > Gestionar Cuentas > Eliminar Cuenta

### 4. Transacciones
- **Depósito:** Menú > Gestionar Transacciones > Realizar Depósito
- **Retiro:** Menú > Gestionar Transacciones > Realizar Retiro

### 5. Reportes
- **Generar:** Menú > Consultas y Reportes > Generar Reporte de Cuentas
- Puedes exportar el reporte a archivo TXT

## Características de Seguridad
- ✅ Autenticación de usuario
- ✅ Validación de saldo antes de retiros
- ✅ Enmascaramiento de datos sensibles en reportes (***4567)
- ✅ Confirmaciones antes de eliminar datos

## Características de la Interfaz
- 🎨 Diseño moderno con colores Material Design
- 📊 Dashboard con estadísticas en tiempo real
- 🔍 Búsqueda de clientes y cuentas
- 💾 Guardado automático de datos
- ✅ Validaciones de entrada
- 📝 Mensajes informativos y de error claros

## Modelo de Datos

### Cliente
- Cédula
- Nombre
- Apellido
- Teléfono
- Correo Electrónico

### Cuenta
- Número de Cuenta
- Saldo
- Cédula del Cliente (referencia)

### Transacción
- Número de Transacción
- Referencia de Cuenta
- Monto

## Análisis y Reportes
El sistema calcula automáticamente:
- Total de clientes registrados
- Total de cuentas activas
- Total de depósitos realizados
- Total de retiros realizados
- Saldo promedio de todas las cuentas
- Fecha y hora del análisis

## Mejoras Implementadas
✅ Corrección de errores en serializadores (.close() faltante)  
✅ Orden correcto de parámetros en crearCuenta  
✅ Manejo de errores FileNotFoundError  
✅ Interfaz gráfica moderna y responsive  
✅ Validaciones completas de entrada  
✅ Mensajes de confirmación antes de eliminar  
✅ Sistema de reportes con exportación a TXT  
✅ Dashboard con estadísticas en tiempo real  
✅ Transacciones con verificación de saldo  

## Autor
Desarrollado por: Julián Estiven Gutiérrez  
Institución: Universidad del Valle  
Proyecto: Sistema de Gestión Financiera - Corresponsal Bancario

## Licencia
Este proyecto es de uso académico.
