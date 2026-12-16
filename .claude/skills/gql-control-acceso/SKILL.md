---
name: gql-control-acceso
description: Su objetivo es evaluar la implementación de políticas de autorización tanto a nivel de campo (Field-Level Authorization) como de objeto (Object-Level Authorization), previniendo vulnerabilidades críticas como BOLA (Broken Object Level Authorization), BFLA (Broken Function Level Authorization) e IDOR. Además, guía el endurecimiento (hardening) de entornos de producción mediante la restricción de herramientas de introspección e interfaces de exploración como GraphiQL.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Verificar que las comprobaciones de seguridad se apliquen de forma consistente tanto en los objetos o entidades individuales (nodos) como en las conexiones o relaciones entre ellos (bordes).

- Asegurar que un usuario no pueda saltarse el control de acceso de un recurso consultándolo a través de una relación GraphQL secundaria (ej. no poder acceder directamente a /user/123, pero sí a través de /organization/1/users/123).

- Evaluar que cada resolver de consulta o mutación valide si el usuario autenticado tiene permisos explícitos para operar sobre el ID o registro solicitado.

- Recomendar la integración de middleware de RBAC (Control de Acceso Basado en Roles) o ABAC (Control de Acceso Basado en Atributos) en los resolvers.
