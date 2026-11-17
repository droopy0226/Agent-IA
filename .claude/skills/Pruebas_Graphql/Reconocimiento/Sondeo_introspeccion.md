---
name: Sonda de introspección de GraphQL
description: Su objetivo es realizar sondeos livianos (lightweight probing) para determinar en las primeras fases de un análisis de seguridad si el servidor mantiene la introspección activa, permitiendo evaluar de forma inmediata el nivel de exposición del esquema de la API antes de realizar auditorías más profundas.
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Enviar una consulta reducida para listar la clave primaria de tipos del sistema sin cargar la red con respuestas pesadas,

- Usar la consulta de tipo {"query": "{ __typename }"} para validar primero la sintaxis del motor GraphQL antes de probar la introspección completa.
