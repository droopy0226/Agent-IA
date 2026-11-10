---
name: Revisión de la seguridad de la infraestructura y de los contenedores en la nube
description: Evaluación y revisión de la seguridad en la infraestructura subyacente de aplicaciones web, abarcando servidores, bases de datos, herramientas administrativas, configuraciones en la nube (NSG, VPC) y orquestación de contenedores (Kubernetes NetworkPolicy, Mesh).
---

Procedimiento Paso a Paso
Paso 1: Auditoría de Vulnerabilidades Conocidas en Servidores
Evalúa la presencia de software desactualizado o parches faltantes en los servicios directamente expuestos.

Revisión de Versiones e Información de Parches:

Si se realiza una auditoría de caja gris, solicita la lista de parches y versiones exactas del sistema operativo y servidor web (dpkg -l, rpm -qa o apt list --installed).

Correlaciona las versiones identificadas con las bases de datos de vulnerabilidades conocidas (NVD / CVE).

Evaluación de Exposición Directa:
Comprueba si los componentes no destinados al público (bases de datos, herramientas de administración interna) están inaccesibles desde el exterior.

Paso 2: Revisión de Reglas de Red en la Nube (Security Groups / NSG / VPC)
Verifica que los controles de acceso a nivel de red no permitan tráfico no autorizado hacia la infraestructura.

Prueba de Caja Negra:
Escanea las direcciones IP públicas del objetivo para detectar servicios que no deberían responder externamente (ejemplo: puertos 22 SSH, 3389 RDP, 3306 MySQL, 5432 PostgreSQL).

Revisión de Caja Gris (Auditoría de Configuración):

AWS: Ejecuta aws ec2 describe-security-groups para identificar reglas de entrada con origen 0.0.0.0/0 en puertos sensibles.

Azure: Ejecuta az network nsg rule list --nsg-name <nsg> para verificar la ausencia de reglas universales de entrada (AllowAnyCustomInbound).

GCP: Ejecuta gcloud compute firewall-rules list para validar las políticas de red.

Aislamiento de Subredes:
Revisa las tablas de enrutamiento (aws ec2 describe-route-tables) para asegurar que la capa de backend resida en subredes privadas sin ruta directa a una puerta de enlace a Internet (Internet Gateway).

Paso 3: Validación de Configuración de Origin Shielding (CDN / Balanceadores)
Asegúrate de que los servidores backend no puedan ser alcanzados directamente omitiendo la CDN o el WAF.

Prueba de Direct Origin Access:
Intenta conectarte directamente a la dirección IP pública del servidor de origen utilizando la IP o nombres descubiertos en registros históricos DNS/CT.

Verificación de Restricción de Origen (Caja Gris):
Confirma que los grupos de seguridad del servidor de origen restrinjan el tráfico de entrada únicamente a los rangos de IP autorizados de la CDN o que requieran una cabecera/secreto de verificación de origen.

Paso 4: Auditoría de Seguridad en Malla de Servicios y Kubernetes
Evalúa el aislamiento entre cargas de trabajo y la aplicación de políticas de red dentro del clúster.

Malla de Servicios (ejemplo: Istio):
Revisa las políticas de autorización y el modo de cifrado mutuo mTLS:

Bash
kubectl get authorizationpolicy --all-namespaces
kubectl get peerauthentication --all-namespaces -o yaml
Criterio: Identifica políticas permisivas (ALLOW-ALL) o un modo mTLS ausente (PERMISSIVE) en servicios críticos.

Políticas de Red de Kubernetes (NetworkPolicy):
Verifica si el complemento CNI (Calico, Cilium, Flannel) soporta y aplica políticas de aislamiento, y confirma que los espacios de nombres tengan reglas por defecto:

Bash
kubectl get networkpolicy --all-namespaces
kubectl describe networkpolicy <nombre> -n <namespace>
Criterio: Un intento de conexión dentro del clúster desde un pod no autorizado hacia una base de datos confirma la falta de aislamiento a nivel de red interna.

Mitigación y Recomendaciones
Principio de Mínimo Privilegio en Red: Configurar grupos de seguridad y reglas de firewall restringiendo las direcciones IP de origen al rango estricto necesario.

Implementar Denegación por Defecto (Default Deny): En entornos de Kubernetes y VPC, configurar políticas que denieguen todo el tráfico de red de entrada y salida por defecto, permitiendo únicamente los flujos explícitamente requeridos.

Gestión de Ciclo de Vida y Parches: Establecer un proceso continuo de actualización para componentes de infraestructura y migrar sistemas operativos o plataformas que hayan alcanzado el fin de su ciclo de vida (End of Life - EOL).
