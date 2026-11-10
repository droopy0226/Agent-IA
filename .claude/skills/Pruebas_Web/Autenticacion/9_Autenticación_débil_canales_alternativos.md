---
name: Pruebas de canales de autenticación alternativos
description: Identificación y evaluación de seguridad en canales de autenticación alternativos (subdominios móviles, APIs para apps nativas, portales de accesibilidad, entornos de preproducción/UAT, portales SSO para socios y centros de atención telefónica/IVR) para detectar elusiones de controles del canal principal.
---

Procedimiento Paso a Paso
Paso 1: Mapeo y Descubrimiento de Canales Alternativos
Utiliza técnicas de reconocimiento pasivo y activo para localizar puntos de entrada alternativos.

Revisión de Recursos Públicos y Metadatos:
Inspecciona la página principal, secciones de ayuda/FAQ, términos de servicio, avisos de privacidad, archivos robots.txt y sitemap.xml en busca de menciones a aplicaciones móviles, portales dedicados o subdominios específicos.

Análisis de Registros de Proxy y Fuzzing de Directorios/Subdominios:
Busca patrones de cadenas en peticiones interconectadas o respuestas de API:

Plaintext
mobile, m., android, iphone, ipad, api, v1, auth, sso, partner, uat, staging, dev, access, ivr, callcenter
Identificación de Infraestructura Paralela y Entornos de Prueba:
Busca instancias de preproducción o pruebas expuestas a Internet (uat.ejemplo.com, dev-login.ejemplo.com) que compartan el directorio de usuarios (Active Directory, LDAP, Okta/Auth0) con producción pero que tengan deshabilitados controles como MFA o limitación de tasa (Rate Limiting).

Paso 2: Construcción de la Matriz Comparativa de Funcionalidades
Elabora un inventario estructurado que permita contrastar el nivel de protección de cada función de autenticación en todos los canales descubiertos.

Funcionalidad / Control	Canal Principal (www)	Canal Móvil (m.)	API Móvil (/api/v1)	Portal Socios (SSO)	Centro de Atención / IVR
Cifrado en Tránsito (TLS)	Requerido (HTTPS)	¿Ausente / Opcional?	Requerido	Requerido	N/A
Inicio de Sesión / MFA	Usuario + Clave + MFA	Usuario + Clave (¿Sin MFA?)	Token OAuth / API Key	SSO / SAML	PIN / Datos PII
Cierre de Sesión (Logout)	Sí (Invalida token)	No / Solo borrado local	Sí	Sí	N/A
Restablecimiento de Clave	Enlace firmado + MFA	Pregunta secreta	Enlace sin expiración	Redirección SSO	Confirmación por operador
Cambio de Contraseña	Exige clave actual	Exige clave actual	¿No exige clave actual?	Vía IdP	Vía operador

Paso 3: Evaluación de Degradación de Seguridad y Vectores de Bypass
Compara los controles de los canales alternativos contra las funciones del canal principal para identificar brechas de seguridad.

Pruebas de Falta de TLS o Cifrado Débil:
Verifica si los canales alternativos (ejemplo: m.ejemplo.com o endpoints legacy de API) permiten la transmisión de credenciales sobre HTTP sin cifrar o soportan suites de cifrado deprecadas.

Elusión de Autenticación Multifactor (MFA Bypass):
Si el canal principal exige un segundo factor (MFA/TOTP) pero una API dedicada o la versión móvil del sitio web procesa la autenticación con solo usuario y contraseña, utiliza dicho canal para autenticarte y obtener un token o cookie de sesión válida.

Evaluación de Controles en Centros de Llamadas (Call Center / IVR):
Analiza si los procedimientos de validación de identidad en la atención telefónica se basan únicamente en datos PII de dominio público o fáciles de obtener mediante OSINT (fecha de nacimiento, número de documento, dirección), permitiendo a un atacante solicitar el restablecimiento de contraseña o la actualización del correo de la víctima a través del operador.

Paso 4: Auditoría de Gestión de Sesión Cruzada (Cross-Channel Session Overlap)
Evalúa la interacción entre los identificadores de sesión emitidos por diferentes canales.

Ámbito de Cookies (Cookie Domain Scope):
Comprueba si una cookie de sesión emitida en un canal menos seguro (m.ejemplo.com o dev.ejemplo.com) con el atributo Domain=.ejemplo.com se transmite automáticamente al canal principal ([www.ejemplo.com](https://www.ejemplo.com)).

Invalidation de Sesiones Simultáneas:
Ingresa al sistema desde el canal principal y simultáneamente desde la aplicación móvil/API. Cierra la sesión en el canal principal o cambia la contraseña para verificar si las sesiones activas en los canales alternativos son invalidadas de forma inmediata.

Mitigación y Recomendaciones
Homogeneización Estricta de Políticas de Seguridad: Garantizar que todos los canales (web, móvil, APIs, portales de socios) apliquen los mismos estándares de seguridad, incluyendo el uso obligatorio de HTTPS/TLS, autenticación multifactor (MFA) y limitación de tasa.

Aislamiento de Entornos de Prueba: Desconectar los entornos de desarrollo, UAT y preproducción de las bases de datos de usuarios de producción o restringir su acceso exclusivamente a redes internas/VPN.

Validación Robusta en Atención Telefónica: Reemplazar la validación basada en datos PII en centros de atención por mecanismos de confirmación fuera de banda (Push Notifications en la app oficial o validaciones vía OTP firmado).

Invalidation Global de Sesiones: Asegurar que los eventos críticos (cierre de sesión, cambio de credenciales o revocación de acceso) invaliden los tokens y cookies en todos los canales y subdominios asociados de forma centralizada.

