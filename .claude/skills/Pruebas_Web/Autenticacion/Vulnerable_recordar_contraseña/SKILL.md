---
name: Pruebas de credenciales recordadas y autorrelleno
description: Auditoría y evaluación de seguridad en funcionalidades de "Recordarme" (Remember Me), almacenamiento de credenciales en el cliente, autocompletado de formularios por gestores de contraseñas y gestión del ciclo de vida de tokens de sesión persistentes.
---

Procedimiento Paso a Paso

Paso 1: Auditoría del Almacenamiento de Credenciales en el Cliente

Inspecciona todos los mecanismos de almacenamiento web del lado del cliente tras activar la función "Recordarme" o iniciar sesión.

Inspección de Almacenamiento Local y de Sesión:

Abre las herramientas para desarrolladores del navegador (F12) y revisa:

localStorage y sessionStorage.

IndexedDB y Web SQL.

Inspección de Cookies HTTP:

Captura las cookies emitidas por el servidor mediante Set-Cookie en la respuesta HTTP:

HTTP

HTTP/1.1 200 OK

Set-Cookie: remember_me=dXNlcjE3Mzg6cGFzczEyMw==; Path=/; Secure; HttpOnly; SameSite=Lax

Criterio de Evaluación:

Vulnerable: La aplicación guarda la contraseña o el usuario en texto plano o codificado en Base64/Hex (ejemplo: dXNlcjE3Mzg6cGFzczEyMw== $\rightarrow$ user1738:pass123).

Seguro: La aplicación utiliza únicamente tokens de sesión persistentes generados en el servidor (criptográficamente aleatorios y de alta entropía) mapeados en la base de datos, sin guardar las credenciales subyacentes.

Paso 2: Análisis del Ciclo de Vida y Seguridad del Token "Recordarme"

Evalúa la robustez, el tiempo de caducidad y la revocación de los tokens de persistencia.

Evaluación de Expiración (Session Timeout):

Confirma que el token persistente tenga una fecha de expiración límite fija (Max-Age / Expires) adecuada al riesgo del negocio (ejemplo: 14 a 30 días) y no indefinida.

Revocación de Tokens:

Cierre de Sesión Explicitado (Logout): Al hacer clic en "Cerrar Sesión", el token "Recordarme" debe ser revocado e invalidado inmediatamente en el servidor.

Cambio de Contraseña: Modifica la contraseña de la cuenta desde otra sesión o navegador y verifica si los tokens "Recordarme" activos en otros dispositivos son invalidados automáticamente.

Invalidez de Uso Único (Selector / Validator Pattern):

Verifica si la aplicación utiliza el patrón seguro de dos componentes en la cookie del token (selector:validator). Cada vez que la cookie de persistencia se utiliza para autenticar automáticamente, el validator debe regenerarse en la base de datos para prevenir ataques de reutilización si la cookie es interceptada.

Paso 3: Pruebas de Abuso en Autocompletado (Auto-fill) y Clickjacking

Sondea si los gestores de contraseñas de los usuarios pueden ser engañados para inyectar credenciales en formularios maliciosos o invisibles.

Prueba de Inyección de Formularios Ocultos (Credential Harvesting):

Crea una página de prueba donde exista un formulario de inicio de sesión visible y se agreguen campos de entrada invisibles (<input type="password" style="opacity:0">).Criterio: Evalúa si el gestor de contraseñas del navegador o extensiones de terceros inyectan automáticamente las credenciales guardadas en los campos no visibles sin requerir interacción explícita del usuario.

Protección contra Clickjacking en Formularios de Login:Verifica que la página de autenticación restrinja el reencuadre en <iframe> mediante los encabezados de seguridad:

HTTP

Content-Security-Policy: frame-ancestors 'none';
X-Frame-Options: DENY

Paso 4: Pruebas de Resistencia contra CSRF en Formularios Autocompletados

Evalúa si las solicitudes de autenticación o acciones automáticas desencadenadas por el navegador están protegidas contra peticiones de origen cruzado.

Verificación de Tokens CSRF y Atributos de Cookie:

Asegúrate de que los formularios de autenticación o endpoints que procesan tokens persistentes incluyan:

Atributos SameSite=Lax o SameSite=Strict en la cookie de sesión/persistente.

Tokens CSRF uniuso (Anti-CSRF Tokens) validados obligatoriamente en el servidor.

Mitigación y Recomendaciones

Nunca Almacenar Credenciales en el Cliente: Sustituir cualquier almacenamiento de credenciales en el cliente por tokens de persistenia aleatorios (Remember-Me Tokens) generados por el servidor.

Implementar el Patrón Selector/Validator: Para cookies de persistencia, almacenar el hash del token de validación en la base de datos y rotar el valor del validador en cada uso autenticado.

Revocación Global de Sesiones: Asegurar que los cambios de credenciales, cierres de sesión y restablecimientos de contraseña revoquen de forma inmediata todos los tokens "Recordarme" asociados a la cuenta.

Desactivar Autocompletado Sensible en Campos Específicos: Utilizar atributos autocomplete="current-password" o autocomplete="off" cuando corresponda y proteger las páginas de acceso contra el reencuadre (Clickjacking) mediante directivas CSP frame-ancestors 'none'.
