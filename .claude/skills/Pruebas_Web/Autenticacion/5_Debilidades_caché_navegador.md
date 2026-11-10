---
name: Pruebas de exposición de la caché y el historial del navegador
description: Auditoría y evaluación de la exposición de datos confidenciales en la caché e historial del navegador (Browser Cache and History Leakage), verificación de directivas HTTP Cache-Control (no-store), pruebas del botón "Atrás" tras el cierre de sesión e inspección de cachés en navegadores de escritorio y móviles.
---

Procedimiento Paso a Paso
Paso 1: Pruebas del Historial del Navegador y Botón "Atrás"
Evalúa si la información confidencial previamente visualizada en la sesión es accesible una vez finalizada la autenticación.

Flujo de Prueba de Cierre de Sesión:

Inicia sesión en la aplicación y navega por secciones que expongan datos confidenciales (direcciones, tarjetas de crédito, números de identificación, configuraciones de cuenta).

Ejecute el cierre de sesión (Logout) para invalidar la sesión en el servidor.

Presiona el botón Atrás del navegador inmediatamente después del cierre de sesión.

Criterio de Evaluación:

Vulnerable: El navegador rinde las páginas anteriores cargadas desde el historial mostrando la información confidencial sin solicitar autenticación nuevamente.

Seguro: El navegador intenta revalidar la solicitud con el servidor, detecta la falta de sesión activa y redirige al formulario de inicio de sesión o muestra una página de error de acceso.

Paso 2: Auditoría de Cabeceras HTTP de Control de Caché
Inspecciona los encabezados HTTP devueltos por la aplicación en todas las respuestas que contengan información sensible mediante un proxy de intercepción (Burp Suite, ZAP) o cURL.


Revisión de Cabeceras en Respuestas Sensibles:
Captura la respuesta HTTP del servidor para rutas que sirvan datos dinámicos o protegidos:

HTTP
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Cache-Control: no-store

Matriz de Directivas Recomendadas:

Directiva HTTP	Estado de Protección	Comentario
Cache-Control: no-store	Requerido / Seguro	Instruye al navegador a no guardar la respuesta en ninguna caché ni en el historial del disco.
Cache-Control: no-cache	Incompleto	Obliga a revalidar con el servidor, pero permite almacenar la respuesta en la caché local.
Cache-Control: private	Incompleto	Evita que proxies intermedios/CDN almacenen la respuesta, pero la guarda en la caché del usuario.
Expires / max-age=0	Secundario / Heredado	Innecesario en navegadores modernos cuando no-store está presente de forma explícita.

Paso 3: Inspección Directa de la Caché del Navegador en Disco
Inspecciona la ubicación del sistema de archivos donde el navegador almacena las copias en caché para confirmar si los archivos o respuestas HTML/JSON se escribieron en disco.

Rutas de Almacenamiento por Sistema Operativo:

Mozilla Firefox:

Unix/Linux: ~/.cache/mozilla/firefox/

Windows: C:\Users\<usuario>\AppData\Local\Mozilla\Firefox\Profiles\<profile-id>\Cache2\

Herramienta interna: Navega a about:cache para inspeccionar las entradas almacenadas.

Google Chrome:

Unix/Linux: ~/.cache/google-chrome/

Windows: C:\Users\<usuario>\AppData\Local\Google\Chrome\User Data\Default\Cache

Microsoft Edge / Internet Explorer:

Windows: C:\Users\<usuario>\AppData\Local\Microsoft\Windows\INetCache\

Verificación de Archivos Almacenados:
Busca cadenas de texto sensibles (números de tarjeta, correos, tokens) directamente dentro de los archivos binarios o de texto guardados en la carpeta de caché.

Paso 4: Pruebas Específicas para Navegadores Móviles
Los navegadores en dispositivos móviles a menudo implementan comportamientos de almacenamiento agresivos para optimizar el consumo de datos y batería.

Emulación de Agente de Usuario Móvil (User-Agent):
Configura ZAP, Burp Suite o las Herramientas para Desarrolladores del navegador (Device Mode) para enviar una cadena User-Agent de navegador móvil (Android / iOS):

HTTP
User-Agent: Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1
Evaluación Diferencial:
Verifica si la aplicación responde con directivas de caché alternativas o menos restrictivas al detectar un cliente móvil y confirma que la cabecera Cache-Control: no-store se mantenga uniforme.

Mitigación y Recomendaciones
Emisión Global de Directivas no-store: Configurar el servidor web, API Gateway o marco de desarrollo para aplicar automáticamente el encabezado Cache-Control: no-store en todas las respuestas que devuelvan información sensible o autenticada.

Forzar Cifrado TLS/HTTPS: Entregar la totalidad de la aplicación sobre HTTPS para garantizar el aislamiento de la capa de transporte y asegurar que los navegadores apliquen políticas de seguridad estrictas respecto al almacenamiento en caché.

Limpieza de Estado del Cliente en Logout: Utilizar scripts en el lado del cliente (si aplica en arquitecturas SPA) para limpiar el estado de la vista o forzar la recarga desde el servidor (window.location.replace) al detectar el cierre de sesión.

