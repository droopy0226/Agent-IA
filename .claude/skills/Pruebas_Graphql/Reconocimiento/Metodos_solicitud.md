
---
name: Analizador de métodos y tipos de contenido
description: Su objetivo es evaluar cómo una interfaz GraphQL procesa diferentes métodos de solicitud (GET, POST) y tipos de contenido (application/json, x-www-form-urlencoded, multipart/form-data). Ayuda a identificar vectores de ries>
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Prueba Estándar (POST + application/json):

Verificar si el endpoint responde adecuadamente al formato estándar recomendado.

- Evaluar si el servidor acepta consultas GraphQL enviadas mediante parámetros de URL (?query={...}).

- Prueba de POST con x-www-form-urlencoded:

Probar el envío de la consulta como formulario web codificado (query={...}).
