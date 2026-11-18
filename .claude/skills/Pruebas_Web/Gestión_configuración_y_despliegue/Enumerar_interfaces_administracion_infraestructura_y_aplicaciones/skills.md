---
name: Descubrimiento de interfaces de administración y revisión de seguridad
description: Identificación, descubrimiento y auditoría de seguridad en interfaces administrativas, consolas Cloud, paneles de orquestación de contenedores (Kubernetes), puertas de enlace de API, herramientas de CI/CD (Jenkins, GitLab) y puntos finales de gestión (Spring Boot Actuator).
---

Procedimiento Paso a Paso

Paso 1: Enumeración y Descubrimiento de Interfaces Administrativas
Aplica técnicas pasivas y activas para localizar consolas de administración expuestas.

Fuzzing de Rutas y Páginas Estándar:
Utiliza listas de palabras especializadas para descubrir rutas administrativas comunes por framework:

Rutas genéricas / PHP: /admin, /administrator, /phpmyadmin, /login.php, /dbadmin

WordPress: /wp-admin/, /wp-login.php

Joomla: /administrator/index.php

Tomcat: /manager/html, /host-manager/html

Bash
ffuf -u https://ejemplo.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt
Revisión de Puertos Alternativos y Cabeceras:
Verifica puertos de administración habituales fuera de los puertos web estándar (ejemplo: 8080, 8443, 9000, 8001).

Análisis de Parámetros y Variables Ocultas:
Inspecciona formularios HTML y cookies en busca de indicadores de rol o banderas de depuración:

HTML
<input type="hidden" name="admin" value="0">
HTTP
Cookie: session_cookie; useradmin=0
Paso 2: Auditoría de Paneles de Orquestación y Nube
Revisa la exposición de consolas de gestión de infraestructura y contenedores.

Kubernetes Dashboard y API Kubelet:

Verifica si la API del panel de control de Kubernetes o los puertos Kubelet están expuestos públicamente:

Dashboard: /api/v1/namespaces/kubernetes-dashboard/

Kubelet API: Puertos 10250 (autenticado) y 10255 (solo lectura, anónimo).

etcd: Puertos 2379 / 2380 (el acceso sin autenticar expone todos los secretos del clúster).

Plataformas de Contenedores (Portainer, Rancher):
Comprueba si los paneles de control de contenedores permiten el registro inicial sin autenticación previa o si mantienen credenciales predeterminadas.

Paso 3: Identificación de Puntos Finales de Gestión y API Gateways
Evalúa los componentes de diagnóstico del framework y las interfaces de administración de la puerta de enlace de API.

Spring Boot Actuator y Diagnósticos:
Verifica la accesibilidad de endpoints de gestión en producción:

/actuator/env (exposición de variables de entorno y secretos).

/actuator/heapdump (volcado de memoria con credenciales de sesión).

/actuator/loggers (modificación dinámica de niveles de registro).

API Gateways (Kong, Apigee, Tyk):
Comprueba si la API de administración de la puerta de enlace (ejemplo: Kong Admin API en el puerto 8001) es accesible externamente sin autenticación.

Paso 4: Auditoría de Consolas de CI/CD
Las herramientas de integración y despliegue continuo (Jenkins, GitLab CI, TeamCity, Argo CD) contienen credenciales de despliegue y capacidad de ejecución arbitraria.

Rutas Habituales de CI/CD:
Sondea accesos a Jenkins (/login, /script), GitLab Admin Area o Argo CD.

Verificación de la Consola de Scripts:
Confirma si la consola de ejecución de scripts (ejemplo: /script en Jenkins) o la creación de tareas requieren autenticación estricta con MFA.

Paso 5: Verificación de Credenciales Predeterminadas y Exposición de Red
Para cualquier interfaz descubierta, aplica las siguientes verificaciones básicas:

Comprobación de Credenciales Predeterminadas Documentadas:
Prueba combinaciones conocidas de usuario y contraseña proporcionadas por el fabricante para esa versión específica (ejemplo: admin:admin, admin:password, root:root).

Validación de Restricción de Red (Caja Gris):
Confirma que las páginas de administración internas estén restringidas por lista blanca de IP, VPN o autenticación de doble factor (MFA), impidiendo el acceso directo desde la Internet pública.

Uso Obligatorio de Cifrado TLS:
Asegúrate de que la interfaz de administración fuerce el uso de HTTPS y no acepte credenciales enviadas en texto plano sobre HTTP (puerto 80).

Mitigación y Recomendaciones
Aislamiento de Red: Mover todas las interfaces administrativas, consolas de CI/CD, panales de Kubernetes y endpoints de gestióndetrás de una red privada (VPN) o utilizar un modelo de acceso Zero Trust (ZTNA).

Deshabilitar o Proteger Endpoints de Diagnóstico: Restringir el alcance de Spring Boot Actuator (management.endpoints.web.exposure.include) y bloquear el acceso externo a las APIs de administración de API Gateways.

Cambio Obligatorio de Credenciales Predeterminadas: Configurar directivas que fuercen el cambio de contraseñas por defecto en el primer inicio de sesión y deshabilitar cuentas anónimas o de invitado.

Autenticación Multi-Factor (MFA): Requerir MFA de forma obligatoria para cualquier acceso a interfaces administrativas o consolas de infraestructura en la nube.

