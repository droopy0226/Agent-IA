---
name: web-recon-fingerprint-framework
description: Identificación y fingerprinting de marcos de trabajo (frameworks) y CMS (WordPress, Laravel, Drupal, Express, Next.js, etc.) mediante el análisis de cabeceras HTTP, cookies de sesión, firmas HTML, estructura de directorios y herramientas de escaneo como WhatWeb.
---


Procedimiento Paso a Paso

Paso 1: Inspección de Cabeceras HTTP y Cookies de Sesión

Analiza las respuestas devueltas por el servidor para identificar firmas explícitas expuestas en las cabeceras HTTP o en los nombres de las cookies de sesión creadas.

Revisión de Cabeceras de Respuesta (X-Powered-By / Server):

Bash

curl -I https://ejemplo.com

Análisis de Cookies de Sesión Típicas:

Revisa las cabeceras Set-Cookie para identificar los identificadores característicos de cada framework:

Framework / CMS	Nombres de Cookie Típicos
WordPress	wordpress_logged_in_*, wp-settings-*
Laravel		laravel_session
Django		sessionid, csrftoken
Express.js (Node)	connect.sid
ASP.NET Core	.AspNetCore.Session, .AspNetCore.Antiforgery.*
Drupal		SESS*, SSESS*
phpBB		phpbb3_*
CakePHP		CAKEPHP
TYPO3		fe_typo_user

Paso 2: Análisis de Marcadores en el Código Fuente HTML

Examina el documento HTML servido en busca de metaetiquetas generator, atributos específicos en elementos del DOM o scripts incrustados.

Metaetiquetas de Generador y Atributos de Framework:

Inspecciona las etiquetas <meta name="generator"> o atributos raíz del DOM:

WordPress: <meta name="generator" content="WordPress X.X" />

Joomla: <meta name="generator" content="Joomla! - Open Source Content Management" />

Drupal: <meta name="Generator" content="Drupal X ([https://drupal.org](https://drupal.org))" />

Angular: Atributo ng-version="X.X.X" en el elemento raíz.

Next.js: Etiqueta <script id="__NEXT_DATA__" type="application/json">

Nuxt: <div id="__nuxt"> o variables globales window.__NUXT__

Búsqueda de Rutas de Estilos y Scripts:

Inspecciona las rutas de archivos CSS y JS cargados en las etiquetas <link> y <script>:

Rutas que contienen /wp-content/themes/ o /wp-includes/ indican WordPress.

Rutas bajo /_nuxt/ corresponden a Nuxt.js.

Enlaces a zkau/ o comentarios <!-- ZK --> corresponden al framework ZK.

Paso 3: Identificación mediante Estructuras de Archivos y Errores

Verifica la presencia de rutas predeterminadas y observa cómo responde el servidor ante solicitudes no encontradas o mal formadas.

Petición de Archivos de Configuración o Directorios Estándar:

Presencia de /wp-login.php o /wp-admin/ -> WordPress

Presencia de /user/login con formularios formateados -> Drupal

Rutas terminadas en .aspx o .do -> ASP.NET / Java Struts

Provocar Páginas de Error:

Provoca un error 404 o 500 para analizar las trazas de pila o rutas expuestas (ejemplo: errores PHP que revelan referencias a functions.php o wp-content).

Paso 4: Fingerprinting Automatizado con WhatWebAprovecha herramientas avanzadas de reconocimiento que comparan múltiples firmas (expresiones regulares, hashes MD5 y patrones HTML) en una sola pasada.

Ejecutar Fingerprinting Pasivo y Activo:

Bash

whatweb -a 3 https://ejemplo.com

Interpretación de Resultados:

La herramienta devolverá un desglose detallado indicando CMS, lenguajes del lado del servidor (PHP, Python, Node.js), bibliotecas JS (jQuery, htmx) y versiones detectadas.

Mitigación y Recomendaciones

Eliminar Cabeceras y Metaetiquetas Reveladoras: Configurar el servidor y la aplicación para suprimir la cabecera X-Powered-By y remover la etiqueta <meta name="generator">.

Personalizar Cookies de Sesión: Renombrar los identificadores predeterminados de las cookies de sesión (por ejemplo, cambiar laravel_session o connect.sid por nombres neutros como app_session).

Personalizar Rutas Predeterminadas: Modificar o proteger las rutas de administración predeterminadas (/wp-admin, /admin) y restringir el acceso a archivos estáticos o de documentación del framework en producción.
