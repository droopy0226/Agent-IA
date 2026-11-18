---
name: Pruebas de filtración de información en metadatos
description: Evalúa e identifica fugas de información, rutas ocultas y funcionalidades ofuscadas en aplicaciones web mediante el análisis de archivos de metadatos (robots.txt, sitemap.xml y etiquetas META).
---

Paso 1: Análisis del Archivo robots.txt
El archivo robots.txt implementa el Protocolo de Exclusión de Robots (RFC 9309) para indicarle a los rastreadores qué directorios o recursos no deben indexar. Estas restricciones con frecuencia revelan la ubicación de componentes internos o sensibles.

Obtener el archivo desde la raíz del dominio:

Bash
curl -s https://ejemplo.com/robots.txt
Analizar las directivas Disallow:
Examina las reglas de exclusión para identificar subdirectorios no enlazados públicamente:

Plaintext
User-agent: *
Disallow: /admin/
Disallow: /backup/
Sitemap: https://ejemplo.com/sitemap.xml
Paso 2: Análisis del Mapa del Sitio (sitemap.xml)
Los mapas del sitio son archivos XML diseñados para informar a los motores de búsqueda sobre las páginas disponibles y la estructura de la aplicación.

Descargar el archivo de mapa del sitio:

Bash
curl -s https://ejemplo.com/sitemap.xml
Extraer URLs para mapear la aplicación:
Analiza el contenido XML para consolidar una lista detallada de rutas accesibles:

Bash
curl -s https://ejemplo.com/sitemap.xml | grep -oP '(?<=<loc>).*?(?=</loc>)'
Paso 3: Inspección de Etiquetas <META> HTML
Las etiquetas <META> dentro de la sección <HEAD> de los documentos HTML contienen directivas de indexación y metainformación sobre las tecnologías utilizadas.

Verificar la etiqueta de Robots:
Comprueba si existen directivas explícitas de indexación (INDEX, FOLLOW, NOINDEX, NOFOLLOW):

Bash
curl -s https://ejemplo.com/pagina | grep -i '<meta name="robots"'
Revisar etiquetas meta informativas:
Inspecciona cabeceras HTML en busca de metadatos sobre creadores, tecnologías, integraciones de redes sociales o herramientas de desarrollo:

Bash
curl -s https://ejemplo.com/ | grep -iE 'generator|author|description|og:'
Paso 4: Búsqueda Avanzada y Uso de Dorks
Completa el análisis utilizando motores de búsqueda para localizar metadatos indexados previamente o recursos ocultos.

Ejecutar consultas orientadas (Google Dorks):

Búsqueda de mapas de sitio: site:ejemplo.com filetype:xml inurl:sitemap

Búsqueda de archivos robots: site:ejemplo.com inurl:robots.txt

Búsqueda de rutas específicas: site:ejemplo.com inurl:admin

Recomendaciones de Mitigación

No confiar en la privacidad por oscuridad: El archivo robots.txt no es un mecanismo de control de acceso. Las rutas sensibles deben protegerse mediante autenticación y autorización efectivas.

Limpiar metadatos innecesarios: Elimina etiquetas meta informativas que revelen detalles internos de desarrollo o versiones de software utilizadas en la aplicación.
