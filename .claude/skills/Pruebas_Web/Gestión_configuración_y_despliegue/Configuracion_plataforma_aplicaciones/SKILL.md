---
name: Revisión de la configuración el endurecimiento y el despliegue
description: Evaluación y endurecimiento de configuraciones en despliegues de producción, abarcando la eliminación de archivos de muestra, desactivación de modos de depuración, gestión de registros (logging), seguridad en imágenes de contenedores, funciones serverless y configuraciones de frameworks (Django, Spring Boot, Express, etc.).
---

Procedimiento Paso a Paso

Paso 1: Detección de Archivos de Muestra, Consolas de API y Depuración

Identifica recursos sobrantes del proceso de desarrollo que revelen la arquitectura o permitan la ejecución de acciones no autorizadas.

Búsqueda de Consolas de API y Documentación:

Verifica si interfaces de prueba o esquemas de API están expuestos públicamente:

Swagger UI / OpenAPI: /swagger-ui, /v2/api-docs, /openapi.json

GraphQL: Consultas de introspección ({ __schema { types { name } } }) o GraphQL Playground.

Puntos Finales de Depuración y Diagnóstico:

Spring Boot Actuator: Revisa la accesibilidad de /actuator/env, /actuator/heapdump o /actuator/mappings.

Depurador Werkzeug (Flask): Un depurador accesible en producción debe catalogarse como vulnerabilidad de Ejecución Remota de Código (RCE).

Provocar Errores Deliberados:

Envía solicitudes mal formadas para comprobar si la aplicación devuelve un error genérico o una página detallada con trazas de pila (stack trace).

Paso 2: Auditoría de Gestión de Registros (Logging)

Evalúa el subsistema de registro para evitar la filtración de datos sensibles y garantizar la utilidad para análisis forense.

Inspección de Datos Sensibles en Registros:

Comprueba que los logs no almacenen en texto plano:

Contraseñas o tokens de autenticación/API.

Identificadores de sesión o números de tarjetas de crédito.

Control de Acceso y Centralización:

Verifica que los archivos de registro locales y las plataformas de agregación (SIEM, CloudWatch, Datadog) tengan permisos de lectura restringidos al personal autorizado.

Paso 3: Auditoría de Seguridad en Imágenes de Contenedores (Caja Gris)

Revisa las capas de la imagen y los permisos de ejecución del contenedor.

Inspección de Secretos en capas de compilación:

Examina el historial de capas de la imagen en busca de secretos expuestos en tiempo de compilación:

Bash

docker history --no-trunc <nombre_imagen>

Verificación de Usuarios No-Root:

Confirma que la imagen no especifique el usuario root (0) por defecto:

Bash

docker inspect --format '{{.Config.User}}' <nombre_imagen>

Paso 4: Revisión de Entornos Ejecución Sin Servidor (Serverless)

Audita la configuración de funciones AWS Lambda, Azure Functions o GCP Cloud Run.

Roles y Permisos IAM Excesivos:

Revisa las políticas adjuntas al rol de ejecución de la función para asegurar el principio de mínimo privilegio:

Bash

aws iam get-role-policy --role-name <nombre_rol> --policy-name <nombre_politica>

Variables de Entorno para Secretos:

Verifica que las credenciales no estén configuradas como texto plano en las variables de entorno de la función, recomendando el uso de gestores de secretos (Secrets Manager o Parameter Store).

Paso 5: Verificación de Endurecimiento Específico por Framework

Framework	Parámetro / Variable Representativa	Estado Inseguro	Estado Esperado en Producción
DjangoDEBUG / ALLOWED_HOSTSDEBUG = True / ALLOWED_HOSTS = ['*']DEBUG = False / Dominios específicos
FlaskFLASK_DEBUG / debugFLASK_DEBUG=1FLASK_DEBUG=0 / debug=False
Ruby on RailsRAILS_ENVdevelopmentRAILS_ENV=production
Spring Bootserver.error.include-stacktracealwaysnever
Express / NodeNODE_ENVSin definir / developmentNODE_ENV=production

Mitigación y Recomendaciones

Automatizar el Análisis de Imágenes (DevSecOps): Integrar escáneres de contenedores (Trivy, Grype) en el pipeline de CI/CD para bloquear imágenes con vulnerabilidades conocidas o herramientas de desarrollo sobrantes.
Implementar Gestión Centralizada de Secretos: Almacenar claves API, certificados y credenciales de base de datos en soluciones dedicadas (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault).
Mapeo Riguroso de Entornos de Despliegue: Asegurar que las variables de entorno de producción sean administradas a través de secretos o paneles de control de la orquestación (Kubernetes ConfigMap/Secrets, variables de entorno de PaaS), y no dependan de archivos estáticos incluidos en el código fuente (.env).
