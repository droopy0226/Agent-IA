---
name: pruebas de seguridad para indicadores de funciones (feature flags) y mecanismos de desactivación (kill switches)
description: Auditoría y evaluación de seguridad en el uso de banderas de características (Feature Flags) e interruptores de apagado (Kill Switches) para el control de acceso, verificación de independencia en el backend, manipulación del lado del cliente, transiciones e inconsistencias en fallos (Fail-Open/Fail-Closed).
---

Procedimiento Paso a Paso
Paso 1: Identificación y Reconocimiento de Feature Flags
Localiza las banderas de características asociadas a la lógica de seguridad tanto en el cliente como en las respuestas de la red.

Análisis de Claves en el Cliente (Bundle Inspection):
Examina los paquetes JavaScript minificados en busca de variables o métodos relacionados:

JavaScript
// Patrones habituales en cliente
featureFlags, isFeatureEnabled, featureEnabled, flags, killSwitch, securityFeature
Intercepción de Tráfico de Red:
Captura solicitudes dirigidas a proveedores de banderas (ejemplo: app.launchdarkly.com) o puntos finales internos (/api/config, /api/flags).
Verificación: Comprueba si las respuestas exponen el conjunto completo de banderas de la organización, reglas de segmentación de usuarios o nombres de funciones internas aún no lanzadas.

Paso 2: Pruebas de Manipulación del Lado del Cliente
Evalúa si modificar el estado de una bandera en el cliente (almacenamiento local, cookies u objetos JS) permite acceder a funcionalidades no autorizadas.

Inyección de Banderas en Solicitudes:
Modifica la carga útil en peticiones HTTP para forzar la activación de la bandera:

HTTP
PUT /api/user/settings HTTP/1.1
Host: ejemplo.com
Content-Type: application/json

{"flags": {"betaAdminPanel": true, "bypassFraudCheck": true}}
Invocación Directa de Endpoints (Backend Authorization):
Intenta acceder al recurso de backend controlado por la bandera prescindiendo de la interfaz de usuario:

HTTP
GET /api/admin/reports HTTP/1.1
Host: ejemplo.com
Authorization: Bearer {token_usuario_estandar}
Criterio: El servidor debe responder con 401 Unauthorized o 403 Forbidden independientemente de si la bandera está activada o desactivada en la interfaz gráfica del cliente.

Paso 3: Pruebas de Transición, Reversiones y Bypasses por Kill Switch
Audita el comportamiento del sistema cuando un control de seguridad se desactiva dinámicamente mediante un interruptor de emergencia.

Reutilización de Aserciones Obsoletas (Stale Assertions):

Escenario de Prevención de Fraude: Si la verificación de fraude se desactiva por problemas de rendimiento, envía una solicitud previamente capturada que contenga el parámetro fraud_checked=true.
Riesgo: Si el backend sigue confiando en la aserción anterior sin validar el estado activo del control, el atacante podrá eludir la verificación de fraude.

Escenario de Desactivación de MFA: Si se desactiva la MFA para un subgrupo de usuarios mediante un kill switch, verifica si las sesiones previas con mfa_verified=true permiten omitir controles secundarios tras la reactivación del servicio.

Inconsistencias en Despliegues Progresivos (Canary / Multi-Instance):
Sondea repetidamente las APIs durante un despliegue parcial para verificar si algunas instancias del backend procesan las peticiones sin aplicar el control de seguridad mientras otras sí lo hacen.

Paso 4: Pruebas de Indisponibilidad y Fallo Seguro (Fail-Open / Fail-Closed)
Evalúa cómo responde la aplicación cuando no puede conectarse al servicio centralizado de banderas de características.

Simulación de Caída del Servicio de Banderas:
Intercepta o bloquea las peticiones salientes dirigidas a los servidores de banderas (mediante reglas de firewall, archivo /etc/hosts o interceptor de proxy).

Evaluación de Respuestas por Defecto:

Vulnerable (Fail-Open): La aplicación desactiva las restricciones de seguridad (por ejemplo, desactiva la limitación de velocidad o la verificación de autorización) y concede acceso por defecto.

Seguro (Fail-Closed): La aplicación aplica los controles de seguridad restrictivos predeterminados o mantiene la configuración segura previamente almacenada en caché.

Paso 5: Auditoría de Banderas Obsoletas y Rutas de Código muertas
Identifica banderas de características en desuso que apunten a componentes de código antiguos que no hayan recibido parches de seguridad.

Análisis de Código Antiguo:
Revisa si al activar manualmente banderas obsoletas en la aplicación se invocan rutas de código legadas (legacy endpoints) que no cuenten con las correcciones o parches aplicados a las rutas activas actuales.

Mitigación y Recomendaciones
Evaluación Estricta de Autorización en el Backend: Nunca confiar en el estado de las banderas enviadas desde el cliente. El backend debe reevaluar de forma independiente y centralizada si el usuario está autorizado a ejecutar la acción.

Invalidador de Aserciones en Desactivación: Cuando un control de seguridad sea desactivado mediante un kill switch, asegurar que las declaraciones de estado previas (fraud_checked, mfa_verified) sean invalidadas inmediatamente en todas las sesiones activas.

Configuración por Defecto Segura (Fail-Closed): Diseñar las integraciones con servicios de banderas para que, ante la falta de conectividad o error de respuesta, la aplicación mantenga activas las restricciones de seguridad.

Limpieza de Banderas Obsoletas: Establecer un ciclo de vida para la eliminación de banderas de características y la purga del código legado correspondiente una vez que la funcionalidad haya sido desplegada globalmente.
