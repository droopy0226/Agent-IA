---
name: api-consumo-recursos
description: Su objetivo es identificar, evaluar y auditar la presencia y efectividad de límites de recursos (rate limiting, resource quotas y execution caps) en las arquitecturas de API. El agente escanea endpoints para prever riesgos de denegación de servicio (DoS), agotamiento de infraestructura (memoria, CPU, archivos) y sobrecostos financieros asociados a servicios de terceros (SMS, correo, biometría).
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Verificar si procesos de larga duración son cancelados tras superar un umbral seguro.

- Evaluar el comportamiento de la API ante payloads masivos o estructuras anidadas (ej. JSON bomb).

- Analizar el manejo de sockets y conexiones persistentes simultáneas.

- Probar el comportamiento del servidor ante solicitudes concurrentes intensivas.

- Validar si el Content-Length y el payload multipart están restringidos antes del procesamiento.

- Comprobar si se permiten múltiples operaciones pesadas encapsuladas en un solo request (ej. consultas masivas en GraphQL o arrays de comandos en REST).

- Validar si existen límites máximos para parámetros como limit, pageSize o per_page en endpoints de consulta.

- Evaluar las protecciones en endpoints que activan servicios integrados con coste por uso (comunicaciones SMS/Email, validaciones biométricas, geolocalización).
