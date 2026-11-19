---
name: Pruebas de manipulación de métodos y verbos HTTP
description: Enumeración y prueba de métodos HTTP (GET, POST, PUT, DELETE, TRACE, CONNECT, PATCH, WebDAV, QUERY), evasión de controles de acceso mediante cambio de verbos y pruebas de anulación de métodos (HTTP Method Override).
---

Procedimiento Paso a Paso

Paso 1: Descubrimiento y Enumeración de Métodos HTTP
Determina qué verbos son aceptados por el servidor web y la aplicación en diferentes rutas.

Solicitud OPTIONS:
Consulta los métodos permitidos mediante una petición OPTIONS:

HTTP
OPTIONS / HTTP/1.1
Host: ejemplo.com
Respuesta esperada:

HTTP
HTTP/1.1 200 OK
Allow: OPTIONS, GET, HEAD, POST, PUT, DELETE
Sondeo Directo de Métodos y Verbos Arbitrarios:
Dado que OPTIONS puede omitir o reportar información incompleta, prueba directamente enviando solicitudes con métodos específicos o no estándar:

Bash
curl -i -X PUT https://ejemplo.com/recurso
curl -i -X DELETE https://ejemplo.com/recurso
curl -i -X FOO https://ejemplo.com/
Criterio: Si un método no está permitido, el servidor debe responder con 405 Method Not Allowed. Respuestas 200 OK a métodos arbitrarios (como FOO) indican que el servidor interpreta verbos desconocidos como GET, lo cual puede aprovecharse para eludir reglas de filtrado en WAFs.

Paso 2: Evaluación de Métodos Específicos y Riesgos Asociados
PUT y DELETE (Servidores Heredados vs. APIs REST):

Servidores estáticos/heredados: Verifica si PUT o DELETE permiten subir o eliminar archivos directamente en el sistema de archivos.

Bash
curl -i -X PUT https://ejemplo.com/test.txt -d "Prueba de escritura"
APIs RESTful: PUT y DELETE son habituales para crear, actualizar o eliminar recursos. Su presencia en APIs es estándar, pero se debe auditar rigurosamente la autorización subyacente.

TRACE / TRACK (Cross-Site Tracing - XST):
Envía una solicitud TRACE para comprobar si el servidor refleja las cabeceras de entrada.

HTTP
TRACE / HTTP/1.1
Host: ejemplo.com
Criterio: Aunque bloqueado en navegadores modernos, la habilitación de TRACE refleja falta de endurecimiento en el servidor web.

CONNECT (Uso de Proxy no Autorizado):
Prueba si el método CONNECT permite establecer un túnel TCP hacia redes o servicios internos:

HTTP
CONNECT 192.168.1.1:443 HTTP/1.1
Host: ejemplo.com
Métodos WebDAV (PROPFIND, MKCOL, COPY, MOVE):
Verifica si el servidor tiene habilitado WebDAV, lo que podría permitir listar directorios o mover archivos subidos para eludir extensiones bloqueadas.

HTTP
PROPFIND /uploads/ HTTP/1.1
Host: ejemplo.com
Depth: 1
Método QUERY (RFC 9110):
En servicios que implementen el método QUERY, verifica que sea tratado como una operación segura (solo lectura) y que no altere el estado del servidor.

Paso 3: Prueba de Elusión de Controles de Acceso (HTTP Verb Tampering)
Comprueba si la capa de autorización restringe únicamente métodos específicos (como GET o POST), dejando otros verbos no protegidos.

Sustitución por HEAD o Métodos Alternativos:
Si una ruta protegida devuelve una redirección 302 o un error 401/403 al solicitarse con GET:

HTTP
GET /admin/createUser.php HTTP/1.1
Host: ejemplo.com
Intenta la misma solicitud cambiando el verbo a HEAD, POST o un método arbitrario (FOO):

HTTP
HEAD /admin/createUser.php?username=test&role=admin HTTP/1.1
Host: ejemplo.com
Criterio: Si la respuesta devuelve 200 OK o ejecuta la acción en el backend, la regla de autorización está mal configurada a nivel de servidor web/middleware.

Paso 4: Pruebas de Anulación de Métodos (HTTP Method Override)
Algunos frameworks permiten sobrescribir el verbo HTTP real mediante cabeceras o parámetros para eludir restricciones de red o WAFs.

Anulación Mediante Cabeceras HTTP:
Envía una solicitud GET o POST incluyendo cabeceras de anulación dirigidas a un método restringido (por ejemplo, DELETE):

HTTP
POST /api/users/123 HTTP/1.1
Host: ejemplo.com
X-HTTP-Method-Override: DELETE
Otras cabeceras equivalentes a probar: X-HTTP-Method, X-Method-Override.

Anulación Mediante Parámetros de Consulta / Formulario:
Prueba el uso del parámetro _method en la URL o cuerpo de la solicitud:

HTTP
POST /api/users/123?_method=DELETE HTTP/1.1
Host: ejemplo.com
Comparación Borde vs. Origen:
Compara la respuesta procesada por la CDN/WAF frente al servidor de origen para verificar si el intermediario ignora la cabecera de anulación pero el servidor backend la ejecuta.

Mitigación y Recomendaciones
Desactivar Métodos Innecesarios: Configurar el servidor web y los proxies para aceptar únicamente los métodos requeridos por la aplicación (por ejemplo, permitir solo GET, POST, OPTIONS y bloquear TRACE, CONNECT, WebDAV).

Autorización Independiente del Verbo: Aplicar controles de acceso basados en la ruta o recurso objetivo, no en el verbo HTTP de la solicitud.

Desactivar Cabeceras de Method Override: Deshabilitar el soporte de X-HTTP-Method-Override y el parámetro _method si no son indispensables para la arquitectura.

Normalización en WAF / Reverse Proxy: Asegurar que los componentes perimetrales inspeccionen y bloqueen cabeceras de anulación no autorizadas antes de reenviar el tráfico al servidor de origen.
