---
name: Evaluación de la gestión inadecuada de errores
description: Auditoría y evaluación del manejo de errores en servidores web, aplicaciones y microservicios, analizando la divulgación de trazados de pila (stack traces), información de la infraestructura interna, mensajes de excepciones no controladas y técnicas de fuzzeo de entradas para provocar condiciones de error.
---

Procedimiento Paso a Paso

Paso 1: Pruebas de Provocación de Errores en Servidores Web
Sondea las respuestas predeterminadas del servidor web (Nginx, Apache, IIS) ante violaciones del protocolo HTTP.

Recursos Inexistentes y Restringidos:

Solicita rutas inexistentes aleatorias para verificar páginas de error 404 personalizadas frente a las predeterminadas del motor del servidor.

Solicita acceso a directorios conocidos sin archivo índice para evaluar la respuesta del servidor (errores 403, páginas en blanco o listas de directorio).

Violación de Estándares HTTP (RFC):

Envía peticiones con URIs extremadamente largas para provocar errores 414 URI Too Long.

Modifica los nombres de las cabeceras HTTP o la versión del protocolo (HTTP/0.9 o HTTP/3.0 mal formados) para observar la respuesta del servidor web subyacente.

Paso 2: Pruebas de Inyección de Entradas Inesperadas en la Aplicación
Identifica todos los puntos de entrada de datos (parámetros GET/POST, cuerpos JSON/XML, cabeceras) y envía tipos de datos que violen el esquema esperado.

Incompatibilidad de Tipos (Type Mismatch):

Envía cadenas de texto en parámetros que esperan valores enteros (id=abc).

Suministra arreglos u objetos JSON en campos que esperan valores escalares ("user": ["admin"]).

Inyección de Sintaxis Mal Formada:

Envía cuerpos JSON con corchetes o comillas sin cerrar ({"data": "test").

Inyecta secuencias de caracteres especiales (\0, \r\n, %00, ', ", <>) en parámetros de consulta o cabeceras.

Valores Límite y Cargas Excesivas:

Introduce textos de gran longitud (long strings) en campos con límites de caracteres estrechos para provocar excepciones de desbordamiento o agotamiento de memoria.

Paso 3: Análisis y Categorización de las Respuestas de Error
Examina minuciosamente la carga útil y las cabeceras de respuesta obtenidas.

Identificación de Trazados de Pila (Stack Traces):
Verifica si la respuesta incluye nombres de clases, métodos, archivos fuente y números de línea (ejemplo: excepciones Java java.lang.NullPointerException, Python Traceback (most recent call last), .NET System.NullReferenceException).

Identificación de Componentes de Infraestructura:
Busca referencias a nombres de bases de datos, controladores (drivers SQL), rutas del sistema de archivos local (C:\inetpub\... o /var/www/...) o nombres de microservicios internos.

Mapeo de Respuestas Ocultas:
Analiza si los errores son devueltos con códigos de estado engañosos, como un código 200 OK con un cuerpo de mensaje que indica falla, o mediante redirecciones 302 Found.

Mitigación y Recomendaciones
Manejadores Globales de Excepciones: Configurar controladores globales de errores a nivel de aplicación (Global Exception Handlers) para capturar cualquier excepción no controlada y devolver respuestas genéricas y uniformes al usuario final.

Desactivar Páginas de Depuración en Producción: Asegurar que los modos de depuración (DEBUG=False, NODE_ENV=production) estén activos y que los servidores web muestren páginas de error personalizadas y neutras.

Registro Centralizado y Seguro: Registrar los detalles técnicos completos de los errores (trazas de pila, estado del sistema) exclusivamente en archivos de registro internos con acceso restringido, evitando que dicha información se devuelva en las respuestas HTTP hacia el cliente.
