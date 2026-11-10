---
name: Auditoría de Content Security Policy y Trusted Types
description: Auditoría y evaluación de seguridad de la Política de Seguridad de Contenido (CSP) y Trusted Types, abarcando la identificación de directivas inseguras (unsafe-inline, unsafe-eval), validación de Nonces/Hashes, bypasses por JSONP, interacción con DOM XSS y mecanismos de reporte (Report-Only, report-to).
---

Procedimiento Paso a Paso
Paso 1: Verificación de Entrega y Modo de Aplicación
Inspecciona los encabezados HTTP de la respuesta para determinar si la política se está aplicando activamente.

Identificar la Vía de Entrega:

Encabezado HTTP (Preferido): Content-Security-Policy:

Etiqueta <meta>: Comprueba si la CSP se entrega mediante <meta http-equiv="Content-Security-Policy" content="...">.
Nota: Las etiquetas <meta> no soportan directivas críticas como frame-ancestors, report-uri, report-to o sandbox.

Identificar el Modo Report-Only:
Comprueba si el encabezado enviado es Content-Security-Policy-Report-Only. En este modo, las violaciones se registran pero no se bloquea ninguna ejecución, ofreciendo cero protección activa.

Paso 2: Revisión de Directivas de Alto Riesgo y Omisiones
Analiza la política en busca de palabras clave permisivas o directivas faltantes.

Directiva / Fuente	Riesgo / Condición Insegura	Impacto en la Seguridad
'unsafe-inline'		Permite scripts o estilos embebidos en el HTML.		Anula la protección principal contra XSS.
'unsafe-eval'		Permite la evaluación dinámica de código (eval(), setTimeout(string)).	Facilita la ejecución de vectores XSS basados en DOM.
Comodines (* o https://*)	Carga recursos desde cualquier origen.	Permite incluir scripts de dominios maliciosos o bajo control del atacante.
Puntos finales JSONP	Dominio permitido que hospeda endpoints JSONP o CDNs públicas (ej. *.googleapis.com, cdnjs.cloudflare.com).	Permite la ejecución de JavaScript inyectando respuestas JSONP arbitrarias.
Sin object-src 'none'	Permite la carga de objetos dinámicos (Flash/Java/PDF).	Expone a vulnerabilidades de ejecución mediante complementos o plugins.
Sin base-uri 'none'	Ausencia de restricción sobre la etiqueta <base>.	Permite secuestrar rutas relativas inyectando una etiqueta <base href="[http://atacante.com](http://atacante.com)">.
Sin frame-ancestors	Ausencia de restricción de reencuadre en iframes.	Expone la aplicación a ataques de Clickjacking.

Auditoría de Nonces, Hashes y strict-dynamic
Validación de Nonces ('nonce-...'):

Aleatoriedad Criptográfica: Confirma que el nonce sea un valor pseudoaleatorio único (ejemplo: Base64 de 128+ bits).

Regeneración por Solicitud: Verifica que el valor del nonce cambie en cada respuesta HTTP individual y nunca sea estático ni se reutilice.

Validación de Hashes ('sha256-...'):

Confirma que el hash coincida exactamente con el bloque de script en línea.

Si se utiliza 'unsafe-hashes', verifica que solo se aplique a controladores de eventos explícitos (onclick) estrictamente delimitados.

Uso de 'strict-dynamic':

La directiva confía en scripts creados dinámicamente por un script ya autorizado mediante nonce o hash.

Compatibilidad heredada: Comprueba que la lista de dominios de reserva (fallback) definida para navegadores antiguos que no soportan strict-dynamic no sea excesivamente permisiva.

Paso 4: Auditoría de Trusted Types (DOM XSS Mitigation)
Trusted Types fuerza a los sumideros del DOM (innerHTML, document.write, eval) a aceptar únicamente objetos de tipo seguro (TrustedHTML, TrustedScript).

Verificar la Directiva Principal:
Confirma la presencia de require-trusted-types-for 'script'. Sin esta instrucción, Trusted Types no se aplica, aunque existan directivas trusted-types.

Evaluar las Políticas Declaradas:
Analiza las políticas con nombre permitidas (trusted-types policyA policyB):

Evitar la política por defecto permisiva (trusted-types default): Una política por defecto que devuelva la cadena sin sanear anula por completo la protección.

Evitar el comodín (trusted-types *): Permite a cualquier script crear políticas con cualquier nombre.

Paso 5: Auditoría del Mecanismo de Reportes (report-to / report-uri)
Verificación de Coincidencia en API de Reportes (CSP Level 3):
Si se utiliza report-to group-name, confirma que el grupo coincida exactamente con lo declarado en el encabezado Reporting-Endpoints:

HTTP
Reporting-Endpoints: csp-endpoint="https://ejemplo.com/reports"
Content-Security-Policy: default-src 'self'; report-to csp-endpoint
Nota: Si el nombre del grupo en report-to no coincide con Reporting-Endpoints, las infracciones se descartan en silencio.

Privacidad en el Reporte: Confirma que las URLs registradas en los reportes (blocked-uri, document-uri) no filtren tokens de sesión o parámetros sensibles expuestos en la cadena de consulta.

Mitigación y Recomendaciones
Adopción de una CSP Estricta (Strict CSP):
Implementar un patrón basado en Nonces o strict-dynamic prescindiendo de listas blancas de dominios y desactivando explícitamente 'unsafe-inline' y 'unsafe-eval':

HTTP
Content-Security-Policy: default-src 'self'; script-src 'nonce-rAnd0m123' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'self';
Habilitación Obligatoria de Trusted Types: Declarar require-trusted-types-for 'script' en aplicaciones SPA/JavaScript complejas para bloquear la inyección de cadenas sin sanear en sumideros del DOM.

Transición de Report-Only a Enforce: Utilizar el encabezado de solo reporte únicamente durante la fase de desarrollo/sintonización, asegurando la migración a Content-Security-Policy en entornos de producción.
