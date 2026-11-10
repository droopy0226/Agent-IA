---
name: Descubriendo la documentación de la API
description: En una prueba de penetración (pentesting), la fase de Descubrimiento de la Documentación de la API es un paso crítico del reconocimiento. Su objetivo principal es encontrar especificaciones técnicas, esquemas o mapas de las APIs expuestas por un objetivo para identificar endpoints, parámetros, métodos HTTP permitidos y mecanismos de autenticación sin tener que adivinarlos a ciegas.
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Busca coleeciones publicas en Postman (site:postman.com "nombre_empresa").

- Revisa repositorios públicos en GitHub/GitLab buscando archivos como swagger.json, openapi.yaml, o colecciones de Postman de los desarrolladores.

- Utiliza motores de búsqueda con dorks específicos: site:objetivo.com filetype:json "swagger", site:objetivo.com inurl:api-docs.

- Lanza herramientas de brute force de rutas (ffuf, Gobuster, Feroxbuster) usando diccionarios enfocados en APIs (como api-endpoints.txt o swagger.txt de SecLists).

- Prueba manualmente la adición de prefijos comunes a la raíz del dominio o del subdominio de API (/api, /v1, /v2):

- Navega por la aplicación web utilizando un proxy como Burp Suite o OWASP ZAP.

- Filtra las respuestas buscando archivos JavaScript (.js) y usa expresiones regulares o herramientas como LinkFinder o JSMiner para extraer URLs que apunten a esquemas JSON.

- Si la documentación da un error 403 Forbidden o 401 Unauthorized, prueba cambiar el verbo HTTP (POST o HEAD en lugar de GET).

- Intenta acceder a través de subdominios de desarrollo o pruebas (dev-api.objetivo.com, staging.objetivo.com, test.objetivo.com).

