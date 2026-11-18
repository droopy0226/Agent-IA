---
name: Análisis y mapeo de puntos de entrada
description: Mapeo y análisis de puntos de entrada e inyección en aplicaciones web mediante la inspección de solicitudes y respuestas HTTP, identificación de parámetros (GET, POST, ocultos), análisis de cabeceras, cookies y códigos de estado.
---

Procedimiento Paso a Paso

Paso 1: Configuración del Entorno de Intercepción y Navegación

Configura una herramienta de proxy de intercepción (como OWASP ZAP o Burp Suite) para capturar y registrar el tráfico HTTP/HTTPS entre el navegador y la aplicación objetivo.

Configurar el Proxy de Intercepción:
Asegúrate de registrar todo el tráfico del navegador y deshabilitar filtros que puedan omitir recursos estáticos o llamadas API REST/WebSocket.

Navegación Interactiva Exhaustiva:
Recorre minuciosamente todas las secciones, formularios, procesos paso a paso y flujos autenticados y no autenticados de la aplicación.

Paso 2: Análisis e Identificación de Parámetros en Solicitudes

Examina cada solicitud capturada en el proxy para categorizar los parámetros enviados al servidor.

Parámetros en la Cadena de Consulta (Método GET):Identifica los pares clave-valor pasados en la URL tras el signo ? y separados por &, ; u otros delimitadores.

HTTP

GET /tienda/productos?categoria=electronica&sort=asc&id=102 HTTP/1.1
Host: ejemplo.com

Parámetros en el Cuerpo del Mensaje (Método POST / PUT):

Revisa los datos transmitidos en el cuerpo (application/x-www-form-urlencoded, multipart/form-data o application/json).

HTTP

POST /checkout/procesar HTTP/1.1
Host: ejemplo.com
Content-Type: application/x-www-form-urlencoded

item_id=45&cantidad=2&precio_unitario=15000&descuento_aplicado=0

Identificación de Campos Ocultos (Hidden Fields):

Presta especial atención a los parámetros POST que no se muestran en el formulario HTML pero se envían en el cuerpo (ejemplo: precio_unitario, rol_usuario, es_admin).

Paso 3: Inspección de Cabeceras Personalizadas y Métodos HTTP No Estándar

Registra cabeceras adicionales y verifica la presencia de métodos RESTful que puedan exponer funcionalidades no documentadas.

Cabeceras de Solicitud Especiales:

Identifica cabeceras como X-Forwarded-For, X-Original-URL, Client-IP o cabeceras de depuración como Debug: true.

Identificación de Métodos HTTP:

Verifica el uso de métodos distintos a GET/POST (PUT, DELETE, PATCH, OPTIONS):

Bash

curl -i -X OPTIONS https://ejemplo.com/api/v1/usuarios

Paso 4: Análisis de Respuestas, Cookies y Comportamiento del Servidor

Evalúa las respuestas devueltas por la aplicación ante solicitudes no modificadas para detectar patrones de infraestructura o errores.

Identificación de Cookies y Sesión:

Observa dónde y cuándo el servidor emite o modifica cookies mediante la cabecera Set-Cookie.

Análisis de Códigos de Estado y Redirecciones:

Registra respuestas con estado 3xx (redirecciones), 403 Forbidden (mecanismos de control de acceso) y 500 Internal Server Error (errores no controlados del backend).

Detección de Componentes de Infraestructura:

Examina cabeceras como Server, X-Powered-By o Via (por ejemplo, Server: BIG-IP) que revelan la presencia de balanceadores de carga, WAFs o proxies inversos.

Paso 5: Elaboración de la Matriz de Mapeo de Puntos de EntradaConsolida toda la información recolectada en un documento estructurado (hoja de cálculo o matriz de auditoría) para planificar la fase de pruebas de vulnerabilidades.
ID SolicitudRuta / EndpointMétodoParámetros Interesantes / OcultosAutenticadoTipo de ContenidoNotas / Infraestructura#12/tienda/cartPOSTitem_id, precio_unitario (Oculto)SíForm-dataParámetro precio_unitario alterable#25/api/v1/userGETid, debug (Cabecera)SíJSONResponde Server: BIG-IP#41/admin/configPUTrole, statusNoJSONRetorna 403 Forbidden

Mitigación y Recomendaciones

Nunca Confiar en Datos del Cliente: Todos los parámetros recibidos (incluidos campos ocultos, cookies y cabeceras) deben ser validados y sanitizados rigurosamente en el lado del servidor.

Evitar Transferir Estado Sensible en Campos Ocultos: Atributos críticos como precios, roles de usuario, permisos o flags de estado deben ser gestionados exclusivamente en la sesión del servidor o en base de datos.

Normalización de Respuestas de Error: Configurar el servidor para devolver páginas de error genéricas y evitar la divulgación de trazas de pila o información de componentes de infraestructura en las respuestas HTTP.



