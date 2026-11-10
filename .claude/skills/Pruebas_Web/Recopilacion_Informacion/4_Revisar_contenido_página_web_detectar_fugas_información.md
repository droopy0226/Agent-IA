---
name: Pruebas de divulgación de información en el lado del cliente
description: Evalúa e identifica fugas de información sensible en el frontend mediante el análisis de comentarios HTML, código JavaScript, archivos Source Maps (.map), cuerpos de respuesta de redirección (HTTP 3XX) y metadatos en archivos descargables.
---

Búsqueda de Comentarios HTML e Inline:
Inspecciona las respuestas en busca de bloques de comentarios (<!-- ... -->) o notas de depuración:

Bash
curl -s https://ejemplo.com/ | grep -iE '<!--|//|/\*'
Análisis de Respuestas de Redirección HTTP (3XX):
Captura y examina las respuestas HTTP con códigos de estado 301, 302 o 307 evitando seguir la redirección automáticamente, para verificar si el cuerpo de la respuesta expone contenido protegido antes de la redirección del navegador:

Bash
curl -i --no-location https://ejemplo.com/panel-privado
Paso 2: Recopilación y Análisis de Código JavaScript
Extrae y analiza todos los archivos .js servidos en el frontend para localizar variables sensibles y rutas no anunciadas.

Extraer URLs de Archivos JavaScript:
Identifica scripts embebidos en etiquetas <script> y referencias a archivos .js externos:

Bash
curl -s https://ejemplo.com/ | grep -oP '(?<=src=")[^"]+\.js'
Inspección de Claves API, Credenciales y Rutas Sensibles:
Escanea los archivos .js recopilados en busca de patrones comunes de credenciales, claves sin restricción (ejemplo: Google Maps, AWS Keys), direcciones IP internas y rutas administrativas ocultas:

Bash
grep -iE 'api[_-]?key|secret|token|password|auth|admin|192\.168\.|10\.' main.js
Paso 3: Identificación y Reconstrucción de Source Maps
Verifica si la aplicación incluye archivos .map en producción que permitan mapear el código minificado u ofuscado directamente a su versión de desarrollo original.

Detección Directa de Archivos .map:
Añade la extensión .map a las rutas de los archivos JavaScript externos identificados (ejemplo: /static/js/main.chunk.js.map) o busca la directiva //# sourceMappingURL= al final de los archivos .js:

Bash
curl -i https://ejemplo.com/static/js/main.chunk.js.map
Extracción y Lectura de Fuentes Originales:
Si el mapa de origen está presente, utiliza herramientas de extracción (como unwebpack-sourcemap o la pestaña Sources de las Developer Tools del navegador) para reconstruir la estructura de carpetas y archivos .js/.tsx/.vue originales.

Paso 4: Análisis de Metadatos en Archivos Descargables
Las aplicaciones web generan frecuentemente reportes o facturas en formatos como PDF o documentos de oficina que contienen metadatos embebidos durante su creación.

Descargar Archivos Generados por la Aplicación:
Obtén copias de archivos de prueba (PDF, XLSX, DOCX) generados por el backend.

Inspeccionar Metadatos del Documento:
Utiliza herramientas de análisis de metadatos para identificar el software, bibliotecas y versiones del backend (Producer, Creator, Application):

Bash
exiftool informe_descargado.pdf

Mitigación y Recomendaciones
Depuración y Limpieza en Pipeline CI/CD: Implementar linters y tareas de compilación que eliminen comentarios HTML y código de depuración antes del despliegue a producción.

Desactivar Generación de Source Maps en Producción: Configurar las herramientas de empaquetado (Webpack, Vite, Turbopack) para desactivar la salida de archivos .map en entornos de producción (GENERATE_SOURCEMAP=false).

Gestión Segura de Claves API: Almacenar credenciales y secretos exclusivamente en el entorno backend y utilizar proxies para consumir servicios de terceros, restringiendo el alcance de las claves expuestas en el frontend.

Sanear Respuestas y Archivos Generados: Asegurar que las respuestas de redirección HTTP no devuelvan datos sensibles en el cuerpo de la respuesta y configurar los generadores de archivos para limpiar metadatos de versión y sistema operativo.
