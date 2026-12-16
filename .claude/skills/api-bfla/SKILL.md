---
name: api-bfla
description: Su objetivo principal es analizar minuciosamente los mecanismos de control de acceso mediante el mapeo de roles, la permutación de verbos HTTP y la auditoría profunda de endpoints, garantizando que ningún usuario ejecute funciones priviligiadas sin la debida validación.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Mapear todos los roles existentes (ej. Invitado, Usuario Estándar, Operador, Administrador, Grupo X, Grupo Y) y sus correspondientes privilegios esperados.

- Probar si usuarios pertenecientes a un grupo determinado (Grupo X) pueden ejecutar funciones reservadas exclusivamente para otro grupo (Grupo Y).

- Nunca asumir la función de un endpoint únicamente por su URL. No confiar en que las funciones administrativas estén bajo /api/admin o /admins.

- Inspeccionar endpoints regulares (ej. /api/users, /api/reports) en busca de parámetros, acciones o funciones administrativas ocultas expuestas bajo rutas convencionales (ej. /api/v1/users/export_all).

- Intentar el acceso y ejecución por parte de usuarios sin privilegios a rutas administrativas identificadas, evaluando si el backend valida la sesión/rol o solo se apoya en la ocultación en el cliente (Security through obscurity).

- Si GET /api/v1/users/123 está permitido para lectura, verificar si enviar POST, PUT, PATCH o DELETE a esa misma URL ejecuta acciones sensibles no autorizadas sin la correspondiente validación de rol.

- Probar si parámetros de consulta o en el cuerpo de la petición (ej. ?action=delete, {"role": "admin"}) modifican el comportamiento funcional sin pasar por controles de autorización.
