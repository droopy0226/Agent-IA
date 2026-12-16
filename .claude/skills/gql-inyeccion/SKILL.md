---
name: gql-inyeccion
description: Su foco de análisis abarca desde inyecciones en la capa de datos (SQLi / NoSQLi) y comandos del sistema operativo (Command Injection), hasta vulnerabilidades de red e integración interna como la Falsificación de Solicitudes del Lado del Servidor (SSRF) y contrabando de solicitudes HTTP (CRLF Injection / Request Smuggling).
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Analizar la construcción de consultas dinámicas en los resolvers.

- Evaluar el paso de argumentos de tipo JSON o filtros complejos en bases de datos NoSQL (ej. inyección de operadores como $where, $gt o $regex en MongoDB).

- Identificar argumentos que interactúen con llamadas de consola, ejecución de scripts de servidor o utilidades de procesamiento de archivos (ej. conversión de imágenes o generación de reportes).

- Auditar campos o argumentos que acepten URLs, Webhooks o direcciones IP externas para realizar peticiones HTTP de backend.

- Evaluar si la API permite el acceso no autorizado a interfaces administrativas internas (como endpoints de metadatos en la nube 169.254.169.254 o puertos locales localhost).

- Analizar el comportamiento del servidor cuando los argumentos contienen caracteres de control HTTP (\r\n o %0D%0A).

- Evaluar cómo el API Gateway y el servidor backend procesan encabezados duplicados, delimitaciones de cuerpo o desincronizaciones entre Content-Length y Transfer-Encoding.
