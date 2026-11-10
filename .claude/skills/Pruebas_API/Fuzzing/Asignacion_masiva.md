---
name: Auditoria de asignación masiva de API
description: El agente analiza contratos de API, intercepta peticiones de creación y actualización de recursos, e inyecta parámetros no documentados o privilegiados para evaluar si los marcos de trabajo subyacentes mapean propiedades internas directamente a la base de datos sin una validación estricta de DTOs (Data Transfer Objects).
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Agrega pares clave-valor arbitrarios con nombres de atributos privilegiados comunes o deducidos en la raíz del JSON.
- Explora estructuras anidadas (ej.: `{"user": {"profile": {"is_vip": true}}}`) y vectores de arreglos/listas.
- Aplica el vector de prueba a través de todos los verbos HTTP de modificación (`POST`, `PUT`, `PATCH`), prestando especial atención a endpoints de actualización parcial (`PATCH`).
