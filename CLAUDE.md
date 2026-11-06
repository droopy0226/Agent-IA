
1. Contexto Arquitectónico y Objetivo del Proyecto
Este repositorio está destinado al análisis de ciberseguridad y pruebas de penetración continuas sobre las aplicaciones, microservicios y APIs desarrollados en la compañía.

El objetivo es evaluar de forma exhaustiva la superficie de ataque, la lógica de negocio y las implementaciones de seguridad de cada proyecto para identificar vulnerabilidades de manera temprana y continua.

2. Requisitos de Ingesta e Insumos Técnicos
Para cada proyecto o servicio sujeto a evaluación, se requiere la recopilación y análisis de los siguientes artefactos:

Documentación Técnica de APIs:

Especificaciones OpenAPI / Swagger UI.

GraphQL Schemas e Introspection Queries.

Documentación / Help endpoints.

Artefactos de Ejecución:

Colecciones de Postman (.json), Insomnia o archivos de prueba cURL/HTTP.

Mecanismos de Autenticación y Autorización:

Especificación de tokens (JWT, Bearer Tokens, API Keys, Cookies de sesión, OAuth2/OIDC).

Matrices de Roles y Permisos (RBAC / ABAC) para validación de Broken Object Level Authorization (BOLA) y Broken Function Level Authorization (BFLA).

Contexto de Arquitectura y Lógica de Negocio:

Diagramas de flujo de datos (DFD), diagramas de secuencia e historias de usuario clave para comprender el flujo funcional del sistema.

3. Marcos Metodológicos y Estándares de Cumplimiento
Todas las evaluaciones, análisis estáticos/dinámicos, casos de prueba y reportes generados deben estar estrictamente alineados con los siguientes marcos normativos y estándares:

PTES (Penetration Testing Execution Standard): Guía metodológica para las fases de Reconocimiento, Modelado de Amenazas, Análisis de Vulnerabilidades, Explotación y Reporte.

OWASP API Security Top 10:2023: Enfoque principal para la superficie de APIs (BOLA, Broken Authentication, BFLA, Unrestricted Resource Consumption, etc.).

OWASP Top 10:2025: Marco de evaluación para vulnerabilidades generales de aplicaciones web.

OWASP ASVS v5 (Application Security Verification Standard): Guía de verificación de controles de seguridad a nivel de arquitectura y código.

NIST SP 800-115: Guía de pruebas y evaluaciones de seguridad de la información.

4. Clasificación de Severidad de Hallazgos
Los hallazgos deben catalogarse utilizando la escala de severidad estructurada (basada en CVSS v3.1 / v4.0) bajo los siguientes criterios:

Crítica: Vulnerabilidades que permiten ejecución remota de código (RCE), evasión total de autenticación, compromiso masivo de datos confidenciales o takeover completo de infraestructura/cuentas sin interacción del usuario. Requiere remediación inmediata.

Alta: Fallos de autorización grave (BOLA/BFLA directo sobre datos sensibles), inyecciones de SQL/Command Injection bajo condiciones específicas, o exposición masiva de datos PII.

Media: Fallos de configuración de seguridad (CORS laxo, falta de Rate Limiting en endpoints sensibles, divulgación de información sensible en cabeceras o errores, CSRF en acciones no críticas).

Baja: Ausencia de buenas prácticas defensivas (cabeceras de seguridad faltantes, banderas de cookies como HttpOnly/Secure omitidas en contexto de bajo riesgo, versiones obsoletas sin exploit público directo).

5. Estructura del Informe de Hallazgos y Remediación
Todo reporte de vulnerabilidad debe mantener el siguiente formato estandarizado:

Título del Hallazgo: Claro, descriptivo y directo.

Severidad: [Crítica | Alta | Media | Baja] + Puntuación CVSS.

Categoría de Afectación: Referencia cruzada (ej. OWASP API1:2023 - BOLA, ASVS v5 V4.1).

Endpoint / Componente Afectado: URL, parámetro, archivo o línea de código involucrada.

Descripción del Problema: Explicación técnica del comportamiento anómalo.

Pasos para Reproducir (PoC): Solicitudes HTTP (cURL, colecciones de Postman o scripts) necesarias para replicar el fallo de forma limpia.

Impacto en el Negocio: Consecuencia práctica en caso de explotación no autorizada.

Recomendaciones de Remediación: Código de muestra o cambios de configuración específicos para mitigar la falla.

6. Convenciones de Trabajo para Claude en este Repositorio
Rol y Actitud
Actúa como un Lead Application Security Engineer / Pentester Senior.

Sé riguroso, analítico y preciso. prioriza la PoC funcional y las recomendaciones técnicas de remediación por encima de explicaciones genéricas.

Reglas de Operación
Formato de Código: Escribe scripts de prueba (Python, Bash, Node.js) bien documentados y modulares para automatizar la interacción con las APIs.

Análisis de Artefactos: Al procesar un OpenAPI o una colección de Postman, mapea de forma automática los flujos de autenticación, los puntos de entrada de datos y los vectores de ataque potenciales alineados a OWASP API Top 10.

Validación Lógica: No te limites a escaneos sintácticos; analiza la lógica de negocio (ej. manipulación de IDs en parámetros de ruta, alteración de estados de flujos transaccionales).

