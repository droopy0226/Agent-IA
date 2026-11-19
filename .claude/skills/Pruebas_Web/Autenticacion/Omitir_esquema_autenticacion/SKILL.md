---
name: Pruebas de elusión del esquema de autenticación
description: Evaluación y auditoría de controles de autenticación, abarcando la omisión de lógica mediante manipulación de parámetros de solicitud, predicción de identificadores de sesión, vulnerabilidades de coerción de tipos (Type Juggling) y hashes mágicos en PHP.
---

Procedimiento Paso a Paso

Paso 1: Pruebas de Modificación de Parámetros de Estado

Analiza si la aplicación confía en banderas o parámetros fijos para determinar si un usuario está autenticado.

Inspección de Parámetros de Entrada:

Identifica en la URL, cuerpo POST o cookies parámetros que indiquen estado de acceso (ejemplo: authenticated=false, is_logged_in=0, role=user).

Manipulación de Valores:

Utiliza cURL o un proxy de intercepción (Burp Suite, ZAP) para alterar dichos valores:

HTTP

GET /page.asp?authenticated=yes HTTP/1.1
Host: ejemplo.com

Criterio de Evaluación:

Vulnerable: La aplicación responde con un código 200 OK y rinde el contenido protegido sin exigir credenciales válidas.

Seguro: La aplicación gestiona el estado de autenticación exclusivamente mediante una sesión del lado del servidor (Server-Side Session) vinculada a un token seguro.

Paso 2: Análisis de Identificadores de Sesión (Session ID Prediction)

Evalúa si los identificadores de sesión generados por la aplicación siguen patrones secuenciales o predecibles.

Recopilación de Secuencias:

Genera múltiples IDs de sesión consecutivas registrando cuentas o iniciando sesión repetidamente.

Análisis de Entropía:

Examina si las cookies o tokens incrementan linealmente o si solo una porción del identificador cambia en cada solicitud. Criterio: Si un identificador de sesión es predecible o de baja entropía, se pueden realizar ataques de fuerza bruta dirigidos para suplantar sesiones activas.

Paso 3: Auditoría de Coerción de Tipos en PHP (Type Juggling)

Revisa el código fuente (caja blanca / gris) para identificar comparaciones no estrictas entre entradas del usuario y claves cifradas.

Uso de Comparaciones Débiles (== vs ===):

Identifica en el código comparaciones sueltas entre arreglos deserializados o cadenas de entrada y los hashes de base de datos:

PHP

// INSEGURO: Comparación débil que permite Type Juggling
if ($sessiondata['autologinid'] == $auto_login_key) {
    $login = 1;
}

Explotación con Deserialización:

En PHP, una comparación entre una cadena y un booleano true ("hash_secreto" == true) devuelve true. Si los datos provenientes de la cookie son procesados con unserialize(), se puede enviar un objeto con valor booleano para eludir la comprobación:

Plaintext

a:2:{s:11:"autologinid";b:1;s:6:"userid";s:1:"2";}

Paso 4: Detección de Magic Hashes en Comparaciones Inseguras

Evalúa si las comparaciones no estrictas de cadenas que comienzan con la notación científica 0e son interpretadas como el número cero (0).

Concepto de Magic Hash:

En PHP, cadenas como "0e462097431906509019562988736854" son interpretadas numéricamente como $0 \times 10^{462} = 0$. Si dos cadenas distintas generan hashes MD5/SHA-1 que inician con 0e seguido únicamente de dígitos, la comparación con == se evaluará como verdadera (0 == 0).

Revisión del Código:

PHP

// INSEGURO: Si md5($pass1) y md5($pass2) inician con '0e...', la condición se cumple
if (md5($input_password) == $stored_md5_hash) {
    // Autenticación concedida
}

Paso 5: Identificación de Lógica Insegura por Comodines en Consultas SQL

Analiza el comportamiento del sistema cuando se ingresan cadenas de longitud válida pero compuestas por caracteres desconocidos o comodines.

Uso de Caracteres Especiales:

En ocasiones, inconsistencias de codificación convierten caracteres no soportados en signos de interrogación ?, los cuales pueden actuar como comodines en clausulas LIKE de SQL.

Criterio de Evaluación:

Si la aplicación autoriza el acceso enviando cualquier cadena de longitud equivalente a la contraseña real (ejemplo: reemplazar password por ????????), indica que las contraseñas no están almacenadas como resúmenes hash seguros y que la consulta SQL utiliza comparaciones de coincidencia parcial en lugar de coincidencia exacta.

Mitigación y Recomendaciones

Nunca Confiar en Parámetros del Cliente para Estado de Autenticación: El estado de sesión debe ser gestionado íntegramente en el servidor mediante tokens de alta entropía (como UUIDv4 o JWT firmados).

Usar Comparaciones Estrictas (===): En lenguajes de tipado débil como PHP, utilizar siempre operadores de igualdad estricta (===) o funciones de comparación resistentes a ataques de tiempo como hash_equals().

Desactivar unserialize() sobre Datos de Entrada: Evitar deserializar datos directamente desde cookies o solicitudes del usuario; utilizar formatos estructurados e independientes como JSON (json_decode()).

Almacenamiento Seguro de Contraseñas: Utilizar algoritmos de derivación de claves modernos con sal integrada (Bcrypt, Argon2id, PBKDF2) en lugar de hashes simples sin sal como MD5 o SHA-1.


