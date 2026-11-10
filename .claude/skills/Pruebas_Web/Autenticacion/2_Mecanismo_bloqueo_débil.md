---
name: Pruebas de bloqueo de cuenta y de fuerza bruta
description: Auditoría y evaluación de la efectividad de los mecanismos de bloqueo de cuentas contra ataques de fuerza bruta, Credential Stuffing y Password Spraying, análisis de bloqueos progresivos/exponenciales, bypass de CAPTCHA y seguridad en flujos de desbloqueo.
---

Procedimiento Paso a Paso

Paso 1: Pruebas de Credential Stuffing y Fuerza Bruta Distribuida

Verifica si el contador de intentos fallidos se asocia a la cuenta de usuario (Account-Based Locking) o únicamente a la dirección IP de origen (IP-Based Rate Limiting).

Sondeo con Rotación de IPs (Password Spraying):

Envía intentos de autenticación hacia una única cuenta de prueba utilizando herramientas como ffuf, Burp Intruder o scripts personalizados configurados para rotar la dirección IP mediante proxies o VPNs:

Bash
ffuf -w passwords.txt -X POST -d "username=test_user&password=FUZZ" -u https://ejemplo.com/login -x http://proxy-rotativo:8080

Criterio de Evaluación:Vulnerable: 

La cuenta permanece activa indefinidamente porque las peticiones provienen de diferentes IPs (el servidor solo limita por IP).

Seguro: El servidor bloquea la cuenta objetivo tras alcanzar el umbral de intentos fallidos (ej. 5 intentos), respondiendo con estados 429 Too Many Requests o respuestas HTTP indicando el bloqueo del usuario.

Paso 2: Evaluación del Mecanismo de Bloqueo y Umbrales

Determina el número exacto de intentos fallidos permitidos y el tiempo de recuperación del bloqueo.

Prueba de Umbral Progresivo:

Realiza 3 intentos fallidos con contraseña errónea $\rightarrow$ ingresa la contraseña correcta. (Confirma que 3 intentos no activan el bloqueo).

Realiza 5 intentos fallidos con contraseña errónea.

Intenta acceder inmediatamente con la contraseña correcta. (Verifica la activación del mensaje de bloqueo).

Prueba de Expiración del Bloqueo (Cooldown Period):

Intenta acceder con la clave correcta a los 5, 10 y 15 minutos tras el bloqueo para calcular la duración exacta de la restricción.

Identificación de Algoritmos Exponenciales (ej. AWS Cognito):

Algunos proveedores aplican una función matemática de retardo basada en $2^{(n-5)}$ segundos (donde $n$ es el número de intentos fallidos).

Verificación con Fuzzing: Configura Burp Intruder en 1 hilo simultáneo con intervalos de 2 segundos. Envía 200 peticiones inválidas. Si tras esperar 2 minutos la cuenta permite el acceso correcto, el sistema aplica escalado exponencial de retardo sin exponer un error explícito de bloqueo.

Paso 3: Pruebas de Resistencia y Bypass de CAPTCHA

Determina si el desafío CAPTCHA actúa como un control efectivo o si puede ser eludido por fallos en su implementación.


Vector de Bypass CAPTCHA	Prueba de Validación
Reutilización de Tokens		Captura una respuesta de CAPTCHA válida y reenvíala múltiples veces en solicitudes sucesivas de inicio de sesión.
Omisión del Parámetro		Intercepta la petición con Burp Suite y elimina por completo el campo o parámetro del token CAPTCHA antes de enviarlo al servidor.
Fallo Intencional		Envía un valor aleatorio o erróneo en el parámetro del CAPTCHA para verificar si el servidor valida la respuesta en el backend.
Puntos Finales Alternativos	Comprueba si existen rutas de API diseñadas para aplicaciones móviles (ej. /api/v1/mobile/login) que procesen la autenticación sin exigir CAPTCHA.
Limpieza de Cookies		Elimina las cookies de sesión para verificar si el contador que activa el CAPTCHA se reinicia.


Paso 4: Evaluación de Seguridad en el Mecanismo de Desbloqueo
Audita los flujos de autoservicio para la reactivación de cuentas bloqueadas.

Unicidad y Expiración del Token de Desbloqueo:

Solicita un enlace de desbloqueo vía correo electrónico.

Confirma que el token o enlace sea uniuso (single-use) y expire tras un tiempo determinado.

Intenta reutilizar el mismo enlace de desbloqueo tras haber completado el proceso.

Adivinación de Respuestas de Seguridad:

Si el desbloqueo utiliza preguntas de seguridad, verifica que no exista vulnerabilidad de fuerza bruta sobre las respuestas y que se apliquen límites de intentos independientes.

Mitigación y Recomendaciones
Bloqueo Basado en la Identidad del Usuario: Implementar contadores de intentos fallidos vinculados directamente al identificador de la cuenta (username/email) y no únicamente a la IP del cliente.

Implementar Retardo Exponencial (Progressive Delay): Aplicar incrementos exponenciales en los tiempos de espera tras intentos fallidos para mitigar ataques de fuerza bruta sin provocar bloqueos permanentes que habiliten ataques de denegación de servicio (DoS).

Validación Estricta de CAPTCHA en Servidor: Asegurar que las soluciones CAPTCHA (reCAPTCHA, hCaptcha) sean validadas del lado del servidor (Server-Side Validation), invalidando cada token inmediatamente tras su primer uso.

Tokens de Desbloqueo Fuertes Criptográficamente: Emitir tokens de desbloqueo de alta entropía, temporales y de un solo uso para prevenir la reutilización por parte de atacantes.
