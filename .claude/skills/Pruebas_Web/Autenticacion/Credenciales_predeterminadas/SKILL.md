---
name: Pruebas de contraseñas predeterminadas y predecibles
description: Auditoría y evaluación de credenciales predeterminadas del proveedor (Default Credentials), contraseñas estáticas de aprovisionamiento organizacional y patrones de generación predecible en nuevas cuentas de usuario (PRNG débiles, algoritmos basados en tiempo o hashes de datos del usuario).
---

Procedimiento Paso a Paso

Paso 1: Reconocimiento y Descubrimiento de Credenciales Predeterminadas del Proveedor
Identifica el software, dispositivo o marco subyacente para consultar bases de datos de credenciales conocidas.

Fingerprinting del Software/Dispositivo:
Consulta el encabezado Server, páginas de inicio de sesión, archivos robots.txt o la documentación del sistema para determinar el nombre exacto de la solución y su versión.

Consulta de Diccionarios y Repositorios de Credenciales:
Busca credenciales conocidas en repositorios especializados:

Repositorios públicos: SecLists Default Passwords, DefaultCreds-cheat-sheet, CIRT.net.

Inspección de manuales y guías de instalación oficiales del proveedor.

Revisión de etiquetas físicas en dispositivos de red/hardware (números de serie, direcciones MAC).

Pruebas Sistemáticas de Credenciales Comunes:
Prueba combinaciones universales en páneles de administración (/admin, /login, /console):

Nombre de Usuario Candidato	Contraseña Candidata
admin, root, system, administrator	admin, password, 12345, Pass123!, (vacío)
<nombre_del_software>	<nombre_del_software>, admin
support, service, operator	support, operator, 123456

Paso 2 Auditoría de Patrones en Contraseñas de Aprovisionamiento Organizacional (Caja Gris / Blanca)
Evalúa los procedimientos seguidos por el personal administrativo o de mesa de ayuda al crear usuarios manualmente.

Detección de Patrones Fijos o Estacionales:
Analiza si las cuentas recién creadas reciben credenciales basadas en:

El nombre o acrónimo de la empresa (ejemplo: Empresa123!, Organizacion2024).

El día o mes de creación (ejemplo: Lunes123, Enero2024).

Una cadena estática universal compartida para todos los empleados (ejemplo: Bienvenido123).

Fuerza Bruta Dirigida:
Construye diccionarios de prueba basados en el contexto organizacional para verificar si los usuarios activos conservan la clave asignada inicialmente sin haberla modificado.

Paso 3: Análisis de Algoritmos de Generación Automática de Contraseñas
Crea múltiples cuentas de forma simultánea o en intervalos conocidos para evaluar la entropía y aleatoriedad de las claves generadas por la aplicación.

Generación Múltiple de Cuentas:
Registra varias cuentas consecutivas utilizando datos similares (user1@ejemplo.com, user2@ejemplo.com) y registra las contraseñas generadas o los enlaces de restablecimiento enviados.

Análisis de Patrones Algorítmicos:
Evalúa si las contraseñas generadas corresponden a:

Hashes de Datos del Usuario: Verifica si la clave equivale a la representación hash de un parámetro conocido:

Python
# Ejemplos de patrones inseguros habituales:
password = md5(username)
password = sha1(email)
Semillas Basadas en Marca de Tiempo (Time-based PRNG): Comprueba si dos cuentas creadas en el mismo segundo o minuto reciben la misma clave o secuencias idénticas de caracteres.

Uso de Generadores Pseudoaleatorios Débiles (PRNG): En revisiones de código fuente, verifica si la aplicación utiliza clases no criptográficas para generar claves (ejemplo: java.util.Random, rand(), Math.random()).

Paso 4: Verificación de Políticas de Expiración en el Primer Acceso (First-Logon Policy)
Prueba de Autenticación Inicial:
Ingresa a la aplicación utilizando una cuenta recién creada con contraseña predeterminada o generada automáticamente.

Criterio de Evaluación:

Vulnerable: La aplicación permite al usuario navegar por la plataforma, acceder a datos y ejecutar funciones utilizando la contraseña predeterminada o temporal sin forzar una redirección inmediata hacia un formulario de cambio de clave.

Seguro: La aplicación detecta el primer inicio de sesión o la marca de tiempo de clave temporal, invalida la sesión de forma inmediata y exige la definición de una nueva contraseña con requisitos mínimos de complejidad.

Mitigación y Recomendaciones
Desactivar o Forzar Cambio de Credenciales Predeterminadas: Configurar los procesos de instalación para que exijan el cambio de la contraseña del administrador en la primera ejecución o generen credenciales únicas y aleatorias almacenadas en un entorno seguro.

Utilizar Generadores Aleatorios Criptográficamente Fuertes (CSPRNG): Sustituir cualquier función de generación aleatoria simple por clases orientadas a la seguridad (java.security.SecureRandom, crypto.getRandomValues(), crypto/rand).

Implementar Flujos de Activación Vía Enlace Uniuso: No enviar contraseñas en texto plano por correo electrónico. En su lugar, emitir un token temporal de activación con tiempo de expiración corto (ejemplo: 15-30 minutos) que fuerce al usuario a definir su propia clave.

Forzar Expiración Obligatoria (First-Login Expire): Marcar las cuentas recién aprovisionadas con un parámetro de estado (must_change_password: true) que bloquee cualquier operación en la API hasta que la credencial haya sido actualizada.

