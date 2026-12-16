---
name: gql-csrf
description: Su objetivo es evaluar si la API procesa solicitudes originadas desde dominios cruzados mediante cookies de sesión o autenticación basada en navegador, y asesorar sobre el endurecimiento de controles como la validación estricta de encabezados Content-Type, políticas CORS y atributos de cookies como SameSite.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Identificar si la API gestiona la sesión mediante cookies enviadas automáticamente por el navegador sin mecanismos adicionales de validación (como tokens anti-CSRF o encabezados personalizados).

- Verificar si el servidor procesa mutaciones enviadas a través de métodos o tipos de contenido que no requieren solicitud pre-flight (CORS Preflight), tales como:

Consultas GET con parámetros en la URL.

Solicitudes POST con Content-Type: application/x-www-form-urlencoded o text/plain.

- Evaluar la configuración de los encabezados Access-Control-Allow-Origin y Access-Control-Allow-Credentials para detectar la permisión indebida de solicitudes con credenciales desde orígenes no confiables.


