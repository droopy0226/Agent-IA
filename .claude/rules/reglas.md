version: "2.0"

proposito: >
  Configuración en YAML consumible por scripts o herramientas de automatización.
  No duplica contenido normativo en prosa: los marcos de referencia, los criterios
  de severidad, la estructura de hallazgos y las convenciones de trabajo del
  agente están definidos en AGENTS.md, que es la fuente de verdad para Claude.
  Este archivo contiene únicamente los valores estructurados que AGENTS.md no
  expresa en prosa (comandos de referencia y restricciones técnicas puntuales).

niveles_severidad:
  # Ver AGENTS.md, sección 4, para la definición de cada nivel.
  - critica
  - alta
  - media
  - baja

flujo_de_ingesta:
  # Ver AGENTS.md, sección 2, para el detalle de cada insumo requerido.
  especificaciones_api:
    formatos: ["OpenAPI", "Swagger UI", "GraphQL Schema"]
  artefactos_ejecucion:
    formatos: ["Postman Collections", "Insomnia", "Comandos cURL"]
  autenticacion_y_autorizacion:
    mecanismos: ["JWT", "Bearer Tokens", "API Keys", "Cookies de sesión", "OAuth2/OIDC"]

comandos_y_herramientas:
  automatizacion_api: "Python (requests, httpx, pytest)"
  ejecucion_colecciones: "newman run <coleccion.json> -e <entorno.json>"
  validacion_openapi: "npx @openapitools/openapi-generator-cli validate -i <spec.json>"
  verificacion_manual: "curl -i -v"

restricciones_tecnicas:
  - "No asumir controles de autorización ausentes sin verificar el código o la especificación."
  - "Validar tanto el flujo correcto (happy path) como los casos de falla."
  - "Proporcionar código sintácticamente correcto en las remediaciones."
