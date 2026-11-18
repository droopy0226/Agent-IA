---
name: Pruebas de autenticación multifactor (MFA)
description: Auditoría y evaluación de la seguridad en sistemas de autenticación multifactor (MFA/2FA), abarcando bypass por navegación forzada/APIs, elusión de parámetros OIDC/B2C, vulnerabilidades en OTP/TOTP/HOTP, manipulación de cabeceras de IP (X-Forwarded-For), fallos en flujos de recuperación y códigos de respaldo.
---

Procedimiento Paso a Paso

Paso 1: Pruebas de Omisión de MFA (MFA Bypass Vectors)

Analiza si la aplicación exige el segundo factor de forma uniforme en todas las interfaces y puntos de acceso.

Navegación Forzada (Forced Browsing):
Completa el paso 1 (usuario y contraseña) pero detén la solicitud en el paso 2 (pantalla de OTP).
Intenta acceder directamente a URLs internas o endpoints protegidos de la API (ejemplo: /dashboard, /api/v1/user/profile).Criterio: La aplicación debe validar la sesión completa en el servidor y devolver 401 Unauthorized o 403 Forbidden hasta completar el MFA.

Manipulación de Flujos OIDC / Azure B2C:
En proveedores de identidad federada, inspecciona la solicitud de autenticación e intenta alterar el parámetro de política o flujo:
HTTP
GET /authorize?p=B2C_1_SignInWithMFA&client_id=... HTTP/1.1
Host: login.microsoftonline.com
Prueba: Modifica el parámetro p a nombres de flujos sin MFA (ej. B2C_1_SignIn, B2C_1_SignInWithoutMFA o B2C_1_PasswordReset).

Suplantación de Red de Confianza (IP Spoofing):
Si la MFA se omite al conectarse desde la red corporativa, simula estar en un rango confiable inyectando encabezados HTTP:
HTTP
X-Forwarded-For: 10.0.0.1
X-Client-IP: 192.168.1.50
X-Custom-IP-Authorization: 127.0.0.1

Colisión de Cuentas Locales vs. Federadas:
Crea una cuenta local y configura MFA. Luego, en el proveedor federado (Google, Azure AD), crea una cuenta con la misma dirección de correo (sin MFA) e intenta iniciar sesión en la aplicación mediante SSO.Riesgo: Si la aplicación fusiona las cuentas sin exigir la verificación MFA local previa, la protección es eludida.

Paso 2: Auditoría de Contraseñas de Un Solo Uso (OTP / TOTP / HOTP)
Sondea los parámetros de generación, expiración y límite de intentos sobre los códigos numéricos.

Fuerza Bruta sobre Códigos OTP:
En códigos numéricos típicos de 6 dígitos ($10^6$ combinaciones), verifica si existe bloqueo o limitación de tasa (Rate Limiting):

Bash
ffuf -w otp_list.txt -X POST -d "user=victima&otp=FUZZ" -u https://ejemplo.com/api/v1/mfa/verify
Evaluación: Verificar si el servidor aplica retardo exponencial, bloqueo de cuenta o invalidación de la sesión activa tras 3 a 5 intentos fallidos.

Ventana de Aceptación de TOTP (Time Window Tolerance):
Mide cuántos intervalos de tiempo de 30 segundos pasados y futuros son aceptados por el servidor. Aceptar múltiples códigos desincronizados aumenta drásticamente la probabilidad de éxito por fuerza bruta en poco tiempo.

Reutilización y Vinculación de Códigos (Replay & Re-binding):
Prueba de Reuso: Captura un código OTP válido, completa el inicio de sesión, cierra la sesión e intenta autenticarte nuevamente usando el mismo código dentro del período de validez.
Prueba de Vinculación: Genera un OTP para la Cuenta_A e intente enviarlo en la petición de verificación de la Cuenta_B.

Paso 3: Auditoría de Códigos de Respaldo y Mecanismos de Recuperación
Evalúa los canales alternativos que permiten recuperar el acceso ante la pérdida del dispositivo MFA.

Análisis de Códigos de Respaldo (Backup Codes):
Verificar la entropía y longitud de los códigos generados (mínimo 80 bits de entropía).
Comprobar que cada código quede marcado como invalidador de un solo uso (Single-Use) inmediatamente tras su consumo.
Confirmar que la aplicación notifique por un canal alternativo (correo/SMS) cuando se utilice un código de recuperación.

Degradación a Preguntas de Seguridad:
Riesgo Crítico: Si la opción de "Recuperar cuenta sin teléfono" permite sustituir el MFA por la respuesta a preguntas secretas, la seguridad general de la cuenta se degrada a la solidez de la pregunta más débil.

Paso 4: Auditoría de la Gestión de MFA en Sesión
Evalúa los flujos administrativos para la desactivación o reconfiguración del segundo factor dentro del panel de usuario.

Reautenticación Obligatoria:
Intenta deshabilitar o eliminar el dispositivo MFA registrado desde la configuración del perfil.Criterio: La aplicación debe solicitar confirmación mediante la contraseña actual y un código MFA activo antes de aplicar cambios en la configuración.

Resistencia a IDOR y CSRF:
Verifica que la desactivación de MFA no sea susceptible a ataques CSRF (ausencia de tokens Anti-CSRF) ni permita modificar el parámetro del identificador de usuario (userid) para remover la MFA de otras cuentas.

Mitigación y Recomendaciones

Validación Estricta del Estado de Sesión: Asegurar que las sesiones no completamente autenticadas (paso 1 completado, paso 2 pendiente) permanezcan en un estado intermedio sin privilegios, impidiendo el acceso a APIs o páginas internas.
Implementar Rate Limiting y Bloqueo en OTP: Invalidar el desafío MFA y bloquear temporalmente la cuenta o IP tras un máximo de 3 a 5 intentos de OTP fallidos acumulados.
Descartar Preguntas Secretas como Recuperación: Eliminar el uso de preguntas de seguridad como mecanismo alternativo para eludir la MFA.
Notificaciones Fuera de Banda: Configurar el envío automático de alertas cuando se añada, modifique o elimine un factor MFA, o cuando se consuma un código de respaldo.


