---
name: Identificación de servidores web
description: Guía paso a paso para la identificación de tecnologías de servidor web (fingerprinting), determinando tipo, software y versión mediante inspección de cabeceras, análisis de respuestas y detección de vulnerabilidades conocidas.
---

#Instrucciones


Procedimiento Paso a Paso:

Paso 1: Captura de Encabezados (Banner Grabbing Activo)

Realiza solicitudes de inspección directa para obtener los encabezados HTTP emitidos por el servidor.

Solicitud de Encabezados (HTTP HEAD):
Envía una petición de tipo HEAD o GET para examinar el encabezado Server y subcabeceras asociadas (por ejemplo, X-Powered-By).

Bash

curl -I https://ejemplo.com

Análisis de Respuestas:

Revisa los valores retornados en la cabecera:

Server: Apache/2.4.41 (Ubuntu)

Server: nginx/1.18.0

X-Powered-By: PHP/7.4.3

Paso 2: Análisis de Respuestas a Solicitudes Mal Formadas

Muchos servidores ocultan o modifican el encabezado Server, pero revelan su identidad a través del comportamiento ante errores HTTP.

Provocar Páginas de Error Personalizadas/Defecto:

Envía solicitudes HTTP con métodos no estándar o URIs inexistentes:

Bash

curl -i -X INVALIDMETHOD https://ejemplo.com/pagina-inexistente-12345

Identificar la Estructura de Error:

Inspecciona el código de estado (400 Bad Request, 404 Not Found, 501 Not Implemented) y el formato HTML retornado.

Servidores como Apache, Nginx o IIS tienen firmas estéticas e hipervínculos por defecto característicos en sus páginas de error estándar.

Paso 3: Escaneo Automatizado y Comparación de Comportamiento

Cuando los métodos manuales se encuentran restringidos o enmascarados, utiliza herramientas especializadas que analizan múltiples firmas (orden de cabeceras, cookies específicas, comportamiento TCP/HTTP).

Ejecutar Herramientas de Fingerprinting:

WhatWeb: Identifica tecnologías web, sistemas CMS y versiones de servidor.

Bash

whatweb https://ejemplo.com

Nmap (Detección de Servicios):

Bash

nmap -sV -p 80,443 ejemplo.com

Paso 4: Correlación con Vulnerabilidades Conocidas

Una vez obtenido el tipo y versión del servidor:

Consulta la versión obtenida en bases de datos públicas de vulnerabilidades (como NVD o Exploit-DB).

Determina si la versión identificada cuenta con parches pendientes o riesgos de seguridad conocidos.

Recomendaciones y Mitigación (Uso Defensivo)

Ocultar Banners: Configurar los servidores para omitir o minimizar la información emitida en la cabecera Server (por ejemplo, ServerTokens Prod en Apache o server_tokens off; en Nginx).

Personalizar Páginas de Error: Reemplazar las páginas de error predeterminadas para no revelar detalles internos del software ni versiones del sistema operativo.
