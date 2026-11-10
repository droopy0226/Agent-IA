---
name: Descubrimiento de puntos finales GraphQL
description: Su propósito principal es analizar aplicaciones web, parámetros de red y archivos estáticos para descubrir puntos finales (endpoints) de GraphQL expuestos de forma intencional o accidental. Al centralizar todas las consultas en un único punto final, su localización exacta es el requisito crítico previo para ejecutar análisis de introspección, fuzzing y evaluaciones de seguridad en GraphQL.
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Probar y auditar las rutas habituales donde se suelen exponer los servicios GraphQL:

/graphql

/api

/api/graphql

/v1/graphql

/v2/graphql

/query

/graphiql

/graphql/api

/graphql/graphql

/explorer

- Escanear archivos .js del cliente, mapas de código (source maps) y respuestas HTML buscando referencias a palabras clave como:

query, mutation, subscription

Librerías cliente (apollo-client, relay, urql)

Cadenas de conexión hacia endpoints GraphQL.

- Identificar solicitudes POST (o GET) cuyo cuerpo contenga estructuras JSON con el campo "query": "..." o encabezados con Content-Type: application/json dirigidos a rutas no estandarizadas.


- Para validar si un punto final encontrado es efectivamente GraphQL, el agente debe enviar una consulta de introspección básica o una consulta malformada intencionalmente para evaluar la respuesta:

Consulta estándar: {"query": "{ __typename }"}

Un punto final GraphQL responderá típicamente con un código 200 OK y una estructura de datos JSON como {"data": {"__typename": "Query"}} o un mensaje de error característico como GET not supported o syntax error.
