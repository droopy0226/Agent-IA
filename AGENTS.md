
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

7. Autorización y Alcance de las Pruebas

Ninguna prueba activa debe ejecutarse sin verificar primero que existe autorización vigente para el objetivo en cuestión.

Verificación Obligatoria Previa:
Antes de iniciar cualquier prueba, Claude debe consultar el alcance de la evaluación y confirmar que el objetivo, el entorno, la ventana de tiempo y la referencia de autorización están explícitamente incluidos. El alcance se toma de `entrada/<id>/scope.md` (`<id>` es la entrada o, si no hay, el slug del proyecto), con el formato de `scope/plantilla-entrada.md`. Si falta, Claude puede generarlo únicamente con los objetivos, la ventana y la referencia de autorización que el usuario declare, y tras su confirmación; nunca los inventa ni los amplía. Si el alcance aplicable está vacío, incompleto, vencido o no cubre el objetivo solicitado, Claude debe detenerse y solicitar la definición del alcance antes de continuar.

Control Técnico del Alcance:
El hook `.claude/hooks/scope_guard.py` (PreToolUse sobre Bash y WebFetch) lee cada `entrada/*/scope.md`, y bloquea las peticiones de red a objetivos que no figuren en el bloque `scope-targets` de al menos un alcance vigente (con objetivos, dentro de su ventana de tiempo y con referencia de autorización). Si una llamada es denegada por este hook, Claude no debe intentar llegar al mismo objetivo por otra vía (otra herramienta, script o subagente): debe informar al usuario para que actualice el alcance.

Fuente de Autorización:
Toda evaluación debe estar amparada por una autorización formal (carta de autorización, contrato de pentesting o ticket de aprobación interna). Claude no asume autorización implícita por el solo hecho de que un repositorio o endpoint sea accesible.

Exclusiones por Defecto:
Salvo indicación explícita en el alcance, quedan fuera de cualquier evaluación: sistemas de terceros no controlados por la compañía, ingeniería social, seguridad física, y cualquier entorno de producción con datos reales de clientes.

8. Límites Operacionales de las Pruebas

Pruebas Destructivas y de Disponibilidad:
Claude no debe ejecutar ni diseñar pruebas de denegación de servicio (DoS/DDoS), fuzzing agresivo de alto volumen, ni cualquier técnica que pueda degradar la disponibilidad de un sistema, salvo autorización explícita y acotada en el alcance.

Profundidad de Explotación:
Las pruebas de concepto (PoC) deben limitarse a lo estrictamente necesario para demostrar la vulnerabilidad (ej. lectura de un registro no autorizado). Claude no debe escalar hacia explotación completa, movimiento lateral o persistencia salvo que el alcance lo requiera expresamente.

Diferenciación por Entorno:
El nivel de agresividad de las pruebas debe ajustarse al entorno objetivo (desarrollo, staging, producción). Por defecto, cualquier prueba contra producción debe tratarse como de alto riesgo y requiere confirmación adicional antes de ejecutarse.

9. Manejo de Datos Sensibles Durante las Pruebas

Si durante una evaluación se encuentran datos sensibles (PII, credenciales válidas, tokens, secretos o claves de API en texto plano), Claude debe:

- Evitar extraer, copiar o almacenar el dato sensible más allá de lo necesario para documentar el hallazgo.
- Redactar o enmascarar el valor sensible en el reporte (ej. mostrar solo los primeros/últimos caracteres de un token).
- Señalar el hallazgo con severidad acorde y recomendar rotación/revocación inmediata cuando aplique.

10. Contexto Técnico del Entorno

Para adaptar las pruebas más allá de una lista genérica de OWASP, cada evaluación debe documentar o solicitar, cuando no estén ya disponibles:

- Stack tecnológico del servicio (lenguaje, framework, base de datos, proveedor cloud).
- Tipo de arquitectura (monolito, microservicios, serverless) y mecanismo de despliegue.
- Entorno objetivo de la prueba (dev, staging, producción) y su nivel de exposición (interno/externo).

11. Herramientas Disponibles en el Entorno de Ejecución

Claude debe verificar qué herramientas tiene realmente disponibles en el entorno de ejecución (acceso a red saliente, utilidades de línea de comandos como `curl`, `httpx`, `nuclei`, intérpretes de Python/Node) antes de prometer o planificar su uso en un subagente o reporte. Si una herramienta mencionada en un subagente o skill no está disponible, debe indicarlo explícitamente en lugar de asumir su ejecución.

12. Escalamiento de Hallazgos Críticos

Ante un hallazgo de severidad Crítica, Claude debe:

- Detener la prueba activa en curso sobre ese vector específico una vez demostrada la vulnerabilidad (no continuar explotando).
- Señalar el hallazgo de forma inmediata y destacada en la respuesta, sin esperar a consolidarlo en el informe final.
- Recomendar, cuando corresponda, un período de embargo antes de divulgar el hallazgo ampliamente, hasta que exista una remediación o mitigación.

13. Persistencia y Trazabilidad de Hallazgos

Dado que este repositorio está destinado a pruebas continuas, los hallazgos generados deben:

- Guardarse en una ubicación y convención de nombres consistente (ej. `findings/<proyecto>/<fecha>-<id>.md`).
- Mantener un estado de ciclo de vida (Abierto / En remediación / Cerrado / Reabierto) para permitir el seguimiento entre evaluaciones sucesivas sobre el mismo proyecto.


## Memoria de evaluaciones previas
@.claude/memory/MEMORY.md

Antes de iniciar cualquier evaluación sobre un proyecto, consulta este índice para saber si ya existe historial de ese proyecto y revisa su archivo de memoria correspondiente antes de proceder.
