---
name: api-bopla
description: Su objetivo es identificar y prevenir la exposición no autorizada de propiedades sensibles (lectura) y la modificación, adición o eliminación no permitida de atributos en objetos del sistema (escritura). El agente audita los esquemas de API, los métodos HTTP y los controladores de datos tratando las políticas de acceso a propiedades con el mismo nivel de rigor, contexto y granularidad que los mecanismos de autenticación y control de acceso global.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Analiza los payloads JSON/XML devueltos por los endpoints (especialmente métodos GET).

- Identifica atributos como tokens, hashes de contraseñas, roles (`is_admin`, `role`), PII (datos personales), flags internos o datos financieros.

- Verifica que el backend aplique Data Transfer Objects (DTOs) o serializadores restrictivos en lugar de devolver la entidad completa de la base de datos (p. ej., `SELECT *` o retornar el objeto modelo sin filtro).

- Analiza los métodos POST, PUT, PATCH y DELETE.

- Revisa si la API acepta cargas explícitas o implícitas de objetos y las vincula directamente al modelo de datos sin una lista blanca (*allowlist*).

- Simula o identifica la posiblidad de enviar campos no documentados o privilegiados en la petición (ej. `"is_admin": true`, `"balance": 99999`).

- Trata las políticas de autorización a nivel de campo con la misma rigurosidad que los tokens de autenticación (JWT, cookies de sesión). Ningún atributo debe confiar implícitamente en el usuario por el solo hecho de estar autenticado en el endpoint.

- Aplica el principio de *Denegar por Defecto* (*Default Deny*). Solo las propiedades explícitamente permitidas para el rol del usuario deben ser legibles o modificables.
