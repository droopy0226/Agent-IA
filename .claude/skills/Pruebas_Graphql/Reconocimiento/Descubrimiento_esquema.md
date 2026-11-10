---
name: Inspector de esquemas GraphQL
description: Su propósito es mapear completamente la arquitectura de la API (tipos, consultas, mutaciones, suscripciones, campos y directivas) para comprender su funcionamiento interno e identificar la exposición indebida de datos sensibles, descripciones internas o funcionalidades no documentadas en entornos de producción.
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Enviar la consulta estándar __schema para extraer la totalidad de los datos del esquema (incluyendo queryType, mutationType, subscriptionType, types, directives).

- Si la consulta completa es bloqueada por filtros de tamaño o profundidad, ejecutar consultas modulares centradas en tipos específicos (__type(name: "...")) o en campos clave.

- Analizar si el entorno soporta la generación de representaciones visuales del esquema (formato SDL - Schema Definition Language) para facilitar el mapeo de relaciones entre objetos.
