---
name: Pruebas de restablecimiento y cambio de contraseña
description: Auditoría y evaluación de la seguridad en flujos de restablecimiento y cambio de contraseña, abarcando análisis de tokens (CSPRNG, expiración, uniuso), fugas de tokens vía cabecera Referer/Host, vectores de bypass de MFA, ataques de fuerza bruta en códigos SMS/OTP y vulnerabilidades de manipulación de ID/CSRF.
---

Procedimiento Paso a Paso

Paso 1: Auditoría de Recuperación Vía Enlace de Correo Electrónico

Analiza la generación, transmisión y caducidad de los tokens de restablecimiento incluidos en URLs enviadas por correo.

Análisis del Token y Generación:
Verifica que el token sea de alta entropía (mínimo 128 bits / 32 caracteres hexadecimales) y generado mediante un generador pseudoaleatorio criptográficamente seguro (CSPRNG).
Comprueba que el token no sea un resumen hash de datos conocidos (ejemplo: md5($email)) o un GUID predecible.Verificación en Base de Datos (Caja Gris): Confirmar que el backend guarde únicamente una versión con hash del token en disco en lugar del token en texto plano.

Evaluación de Expiración y Uniuso:
Completa el restablecimiento con el enlace recibido y luego vuelve a enviar la misma URL para verificar que el token haya sido invalidado (Single-Use).
Mide el tiempo de expiración pasiva (el token debe caducar en un intervalo corto, idealmente $\le 1$ hora si no se utiliza).

Pruebas de Inyección de Cabecera Host:
Envía la solicitud de restablecimiento modificando el encabezado Host en la petición HTTP:

HTTP
POST /forgot-password HTTP/1.1
Host: servidor-malicioso.com
Content-Type: application/x-www-form-urlencoded
email=victima@ejemplo.com

Criterio: Si el enlace enviado en el correo de la víctima apunta a [https://servidor-malicioso.com/reset?token=](https://servidor-malicioso.com/reset?token=)..., la aplicación es vulnerable a secuestro de tokens mediante Host Header Injection.

Inspección de Filtración por Cabecera Referer:

Abre la URL de restablecimiento e inspecciona en el proxy/DevTools todas las peticiones a recursos externos de terceros (analítica, scripts CDN, imágenes).Vulnerabilidad: Si la URL con el token sensible se transmite en la cabecera Referer: hacia un servidor externo, un atacante con control sobre ese dominio podrá capturar el token.Solución esperada: Directiva Referrer-Policy: no-referrer o procesamiento del token fuera del fragmento de ruta pública.

Paso 2: Auditoría de Recuperación Vía SMS / Código Numérico (OTP)

Sondea los flujos de recuperación basados en códigos numéricos cortos enviados por telefonía o aplicaciones de mensajería.

Evaluación de Espacio de Búsqueda y Fuerza Bruta:
Si el código enviado es un PIN numérico de 6 dígitos ($10^6$ combinaciones $\approx 20$ bits de seguridad), prueba enviar múltiples peticiones erróneas.Criterio: La aplicación debe bloquear el proceso o invalidar el código tras un máximo de 3 a 5 intentos fallidos acumulados.

Pruebas de Amplificación de Costos y Denegación de Servicio (DoS):
Envía peticiones masivas de emisión de SMS/Llamadas para comprobar si existen controles de tasa (Rate Limiting). La falta de límites permite a un atacante agotar el presupuesto del proveedor de mensajería de la organización (SMS Toll Fraud) o saturar el dispositivo de la víctima.

Paso 3: Auditoría de Cambios de Contraseña y Datos en Sesión Autenticada
Evalúa las políticas de seguridad cuando un usuario autenticado intenta modificar su contraseña o sus datos de contacto de recuperación.

Reautenticación Obligatoria:
Accede a la sección de configuración de perfil y ejecuta un cambio de contraseña o modificación del correo electrónico/teléfono de recuperación.Criterio: El backend debe exigir la confirmación de la contraseña actual (y código MFA si está activo) antes de guardar el nuevo correo o credencial. De lo contrario, un atacante con acceso temporal a una sesión abierta (o vía cookie robada) podría cambiar el correo de destino y tomar el control total de la cuenta.

Protección contra Falsificación de Solicitud en Sitio Cruzado (CSRF):
Verifica que el formulario de cambio de clave incluya tokens Anti-CSRF validados en el servidor o atributos de cookie SameSite=Strict/Lax.

Manipulación de Identificador de Usuario (userid):
Intercepta la petición de cambio de contraseña e intenta alterar el parámetro de identificación:
HTTP
POST /api/user/change-password HTTP/1.1
Host: ejemplo.com
Content-Type: application/json
{"userid": "1002", "new_password": "NewPassword123!"}

Vulnerable: Si la contraseña del usuario 1002 se actualiza sin validar que la sesión pertenezca a dicho identificador, el endpoint sufre de una vulnerabilidad de Referencia Directa Insegura a Objetos (IDOR).

Mitigación y Recomendaciones
Tokens Criptográficamente Fuertes y Hasheados: Generar tokens de restablecimiento mediante CSPRNG de al menos 128 bits, almacenar únicamente su hash en la base de datos y marcarlos como usados inmediatamente tras el primer cambio.
Protección contra Fuga de Tokens (Referrer-Policy): Configurar la cabecera Referrer-Policy: no-referrer en las páginas de restablecimiento y evitar cargar scripts de análisis o recursos de terceros en dichas vistas.
Exigir Reautenticación Estricta: Requerir siempre la contraseña actual antes de permitir cambios en el correo electrónico, número de teléfono o credenciales de la cuenta.
Implementar Rate Limiting Global: Aplicar limitación de tasa por IP y por cuenta en todos los endpoints que activen el envío de correos, SMS o validaciones de códigos OTP.
Validar el Encabezado Host: Configurar los servidores de aplicaciones para que utilicen un nombre de dominio base fijo en la construcción de URLs de restablecimiento en lugar de evaluar dinámicamente la cabecera Host enviada por el cliente.
