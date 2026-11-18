---
name: Pruebas de transmisión y exposición de datos confidenciales
description: Auditoría y evaluación de la transmisión de datos confidenciales sobre canales no cifrados (HTTP), autenticación básica/formularios expuestos, cookies sin bandera Secure, redirecciones inseguras y búsqueda de credenciales/PII en código fuente y registros.
---

Procedimiento Paso a Paso
Paso 1: Intercepción y Análisis de Tráfico en Tránsito
Monitorea las peticiones de la aplicación web utilizando un proxy interceptor (Burp Suite, ZAP) o cURL para identificar intercambios que no utilicen TLS.

Pruebas de Autenticación Básica sobre HTTP:
Verifica si el servidor acepta o solicita credenciales codificadas en Base64 enviadas sobre HTTP:

Bash
curl -kis http://ejemplo.com/restricted/
Respuesta vulnerable: Código 401 Authorization Required con la cabecera WWW-Authenticate: Basic realm="..." sobre HTTP sin cifrar.

Auditoría de Atributo action en Formularios Sensibles:
Inspecciona los formularios de inicio de sesión, cambio de clave, registro o pagos en busca de URLs HTTP explícitas en el atributo action:

HTML
<!-- Inseguro: Envía datos sensibles en texto plano -->
<form action="http://ejemplo.com/login" method="POST">
Verificación de Redirecciones Automáticas:
Prueba si los endpoints HTTP fuerzan una redirección inmediata hacia HTTPS mediante códigos 301 o 308:

Bash
curl -kis -o /dev/null -D - http://ejemplo.com/login
Criterio: Si el endpoint responde con 200 OK sobre HTTP o redirige a otro punto final no cifrado, la transmisión es vulnerable.

Paso 2: Evaluación de Banderas de Seguridad en Cookies (Secure)
Verifica si las cookies de sesión (JSESSIONID, PHPSESSID, session_id) están protegidas contra la transmisión accidental en peticiones HTTP.

Análisis de la Cabecera Set-Cookie:
Captura la respuesta HTTP enviada al autenticarse o iniciar sesión:

HTTP
HTTP/1.1 200 OK
Set-Cookie: JSESSIONID=BD99F321233AF69593EDF52B123B5BDA; Path=/; Domain=ejemplo.com; HttpOnly; Secure
Prueba de Fuga de Cookie:
Solicita una ruta no protegida sobre HTTP ([http://ejemplo.com/public](http://ejemplo.com/public)) tras haber iniciado sesión en HTTPS.
Vulnerabilidad: Si la cookie de sesión sin la bandera Secure se incluye en la cabecera Cookie: de la petición HTTP, un atacante pasivo en la red podrá interceptar el identificador de sesión.

Paso 3: Auditoría de Funcionalidades Críticas de la Cuenta
Comprueba que todos los flujos de gestión de credenciales apliquen cifrado TLS en todo momento:

Restablecimiento y Olvido de Contraseña: Formularios de solicitud y recepción de tokens de recuperación.

Edición de Perfil y Credenciales: Cambio de contraseña, modificación de correo o teléfono de recuperación.

Proveedores Terceros de Autenticación / Pago: Formularios de redirección o API webhooks integrados con pasarelas de pago o proveedores OAuth.

Paso 4: Búsqueda de Secretos y PII en Código Fuente y Registros
Audita el repositorio de código fuente y archivos de registro para detectar datos confidenciales almacenados en texto plano.

Búsqueda de Credenciales y Llaves Incrustadas (Hardcoded Credentials):
Utiliza expresiones regulares con grep para buscar asignaciones de claves o contraseñas en el código fuente:

Bash
grep -r -E -i "pass|password|pwd|user|guest|admin|encry|key|decrypt|sharekey" ./RutaCodigoFuente/
Búsqueda de Información de Identificación Personal (PII) en Logs:
Busca patrones de números de tarjetas, identificaciones, correos o teléfonos que se estén registrando indebidamente en los archivos de log:

Bash
# Ejemplo: Búsqueda de patrones numéricos de identificación o tarjetas
grep -r -E "[0-9]{13,16}" /var/log/app/
Mitigación y Recomendaciones
Obligatoriedad de HTTPS en Toda la Aplicación: Desplegar TLS de forma global y aplicar redirecciones estrictas 301/308 de HTTP a HTTPS para todos los recursos.

Activar Atributos Estrictos en Cookies: Incluir las banderas Secure (impide el envío sobre HTTP) y HttpOnly (previene el acceso desde scripts del cliente) en todas las cookies de autenticación o sesión.

Implementar HSTS (HTTP Strict Transport Security): Enviar la cabecera Strict-Transport-Security: max-age=31536000; includeSubDomains; preload para forzar a los navegadores a usar HTTPS de forma automática.

Gestión Segura de Secretos y Sanitización de Logs: Extraer las claves y contraseñas del código fuente hacia administradores de secretos (Key Vaults, AWS Secrets Manager) y aplicar filtros de sanitización (masking) en los registradores de logs para evitar escribir PII en disco.

