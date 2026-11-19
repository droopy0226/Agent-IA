---
name: Encabezados de seguridad HTTP e inyección
description: Auditoría y evaluación de encabezados de seguridad HTTP (X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, COOP, COEP, Clear-Site-Data), detección de directivas obsoletas, duplicadas o permisivas, y pruebas de inyección Hop-by-Hop para la elusión de controles internos.
---


Procedimiento Paso a Paso
Paso 1: Obtención y Auditoría Básica de Encabezados HTTP
Inspecciona las respuestas HTTP de la aplicación siguiendo redirecciones y omitiendo bloqueos de agentes de usuario predeterminados.

Recopilación mediante cURL:

Bash
curl -I -L -k --user-agent "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" https://ejemplo.com

Matriz de Referencia de Encabezados y Valores Seguros:

Encabezado	Valor Estándar Recomendado	Riesgo de Mala Configuración / Valor Inseguro
X-Frame-OptionsDENY o SAMEORIGINALLOW-FROM (Obsoleto/Sin soporte). Usar frame-ancestors en CSP.
X-Content-Type-OptionsnosniffAusente o vacío (permite ataques de sniffing de tipos MIME).
Referrer-Policystrict-origin-when-cross-origin o no-referrerunsafe-url (filtra tokens o URLs sensibles en la cabecera Referer).
Permissions-Policygeolocation=(), camera=(), microphone=()Uso de comodines * que conceden acceso global a hardware del cliente.
Cross-Origin-Opener-Policy (COOP)same-originAusente (no previene ataques Spectre o la filtración de contexto de ventana).
Cross-Origin-Embedder-Policy (COEP)require-corpAusente en aplicaciones que requieren aislamiento estricto de origen cruzado.
Clear-Site-Data"cache", "cookies", "storage"Enviado globalmente en lugar de restringirse a los endpoints de cierre de sesión (/logout).
Access-Control-Allow-Origin{origen_especifico_autorizado}* combinado con Access-Control-Allow-Credentials: true.

Verificación de Encabezados Obsoletos / Heredados:

X-XSS-Protection: Obsoleto en navegadores modernos. En versiones antiguas puede introducir vulnerabilidades de inyección XSS. Debe removerse y reemplazarse por una CSP estricta.

Public-Key-Pins (HPKP): Completamente en desuso. Representa un riesgo crítico de denegación de servicio (bricking) si se pierde la clave privada.

Paso 2: Verificación de Ubicación, Duplicados y Etiquetas <meta>
Encabezados Duplicados o Contradictorios:
Confirma que la respuesta no contenga múltiples instancias del mismo encabezado con valores opuestos (ejemplo: Referrer-Policy: no-referrer y Referrer-Policy: unsafe-url en la misma respuesta), ya que el navegador puede ignorar ambos o aplicar la regla más permisiva.

Manejo de Etiquetas <meta http-equiv="...">:
Inspecciona el HTML para verificar que las etiquetas <meta> no anulen las políticas restrictivas enviadas a nivel de encabezados HTTP por el servidor web.

Puntos de Entrega Condicional:
Verifica que los encabezados que dependen del cifrado (como Strict-Transport-Security) sean emitidos exclusivamente sobre HTTPS y nunca sobre HTTP en texto plano.

Paso 3: Pruebas de Inyección de Encabezados Salto por Salto (Hop-by-Hop Header Injection)
Los proxies e intermediarios eliminan los encabezados declarados en la cabecera Connection antes de reenviar la petición al backend. Un atacante puede aprovechar esta norma para "eliminar" cabeceras de seguridad internas inyectadas por el proxy perimetral.

Reconocimiento de Encabezados Internos:
Provoca errores 404 o 500 o consulta endpoints de diagnóstico (/debug, /phpinfo, /env) para identificar los nombres de las cabeceras utilizadas por el proxy inverso (ejemplo: X-Forwarded-For, X-Real-IP, X-Authenticated-User, X-Forwarded-Proto).

Escenario A: Elusión de Filtros y Control de Acceso basado en IP:
Envía una solicitud agregando el encabezado X-Forwarded-For a la lista de eliminación del parámetro Connection:

HTTP
GET /admin HTTP/1.1
Host: ejemplo.com
X-Forwarded-For: 203.0.113.10
Connection: close, X-Forwarded-For
Escenario B: Stripping de Encabezados de Autenticación / Contexto:
Intenta remover cabeceras inyectadas por el proxy de entrada para verificar si el backend cae en un estado inseguro o no autenticado por defecto:

HTTP
GET /api/user/profile HTTP/1.1
Host: ejemplo.com
X-Authenticated-User: usuario_victima
Connection: close, X-Authenticated-User
Análisis del Resultado:

Vulnerable: El proxy elimina el encabezado indicado y el comportamiento de la aplicación backend cambia (se concede acceso o se elude la regla de control).

Seguro: El proxy ignora la manipulación en Connection, mantiene el encabezado o rechaza la solicitud con un error 400 Bad Request.

Mitigación y Recomendaciones
Estandarización de Encabezados en el Borde (Edge/CDN): Centralizar la inyección de encabezados de seguridad (nosniff, DENY, strict-origin-when-cross-origin) en el proxy inverso o CDN para asegurar una aplicación uniforme.

Eliminar Encabezados Deprecados: Remover definitivamente X-XSS-Protection y Public-Key-Pins (HPKP) de la configuración del servidor web.

Sanitización Estricta de la Cabecera Connection: Configurar los proxies inversos y WAFs para rechazar o sanear cualquier solicitud entrante desde el cliente que contenga encabezados personalizados o sensibles listados dentro de la directiva Connection.


