---
name: gql-validacion-entradas
description: Su objetivo principal es evaluar cómo la API valida, sanitiza y mapea los argumentos proporcionados por el usuario hacia servicios de backend (bases de datos, APIs REST o comandos del sistema). Ayuda a identificar y mitigar riesgos de inyección de código, inyección de consultas y Denegación de Servicio (DoS) causados por datos no confiables.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Analizar la transmisión de argumentos de GraphQL hacia consultas a bases de datos (SQL, NoSQL, ORM) o llamadas HTTP a microservicios.

- Verificar si los identificadores, filtros o parámetros de entrada se concatenan de forma insegura en consultas o si se utilizan consultas preparadas/consultas parametrizadas.

- Evaluar si el esquema confía únicamente en tipos escalares nativos demasiado amplios (como String o ID) sin restringir la estructura, longitud, formato o rango de los datos recibidos.


