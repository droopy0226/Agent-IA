---
name: Auditoría de permisos en sistemas de archivos y almacenamiento en la nube
description: Auditoría de permisos de archivos no autorizados en el SO host, imágenes de contenedores, montajes de volumen de Kubernetes (securityContext) y listas de control de acceso (ACL/IAM) en depósitos de almacenamiento en la nube.
---

Procedimiento Paso a Paso

Paso 1: Auditoría de Permisos en el Sistema Operativo Host
Examina los permisos octales y de propiedad (UID/GID) en las rutas críticas del servidor.

Rutas Críticas a Inspeccionar:

Archivos web (/var/www/html), configuraciones (/etc/), secretos/claves (~/.ssh/, /etc/ssl/private/).

Archivos de registro (/var/log/), ejecutables (/usr/local/bin/), bases de datos y directorios temporales (/tmp).

Comandos de Verificación:
Mapea los permisos mediante namei o ls:

Bash
namei -l /ruta/al/archivo_o_directorio
Criterio: Los archivos de secretos o llaves privadas deben mantener un permiso estricto 600 (solo lectura/escritura para el propietario) o 400.

Paso 2: Auditoría en Imágenes y Contenedores en Ejecución
Las imágenes de contenedores suelen incluir archivos propiedad de root o con permisos de escritura globales (chmod -R 777) para solucionar errores de construcción.

Inspección de Capas e Historial:
Inspecciona la compilación en busca de permisos laxos o secretos incrustados:

Bash
docker history --no-trunc <nombre_imagen>
Búsqueda de Archivos de Escritura Global (World-Writable):
Dentro del contenedor en ejecución, busca archivos con permisos o+w fuera de las rutas temporales:

Bash
find / -perm -0002 -type f 2>/dev/null
Verificación de Usuario en Ejecución:
Comprueba si el contenedor se ejecuta como root (UID 0):

Bash
docker inspect --format '{{.Config.User}}' <nombre_imagen>
Nota: Un proceso root dentro del contenedor combinado con un volumen del host montado con acceso de escritura representa una ruta crítica para la escalada de privilegios hacia el sistema host.

Paso 3: Revisión de Montajes y securityContext en Kubernetes
Evalúa las especificaciones de Pods y Deployments para garantizar la aplicación del principio de mínimo privilegio.

Auditoría de Montaje de Secretos:
Revisa los volúmenes de Secret y ConfigMap. Si no se define defaultMode, Kubernetes aplica 0644 por defecto (lectura global dentro del Pod). Asegura que se defina un modo estricto:

YAML
volumes:
  - name: secret-volume
    secret:
      secretName: mi-secreto
      defaultMode: 0400

Lista de Verificación de securityContext:
Campo / Configuración	Estado Inseguro	Configuración Recomendada (Endurecida)
runAsNonRootSin configurar (root por defecto)runAsNonRoot: true con runAsUser distinto de 0.
readOnlyRootFilesystemfalse (sistema de archivos escribible)readOnlyRootFilesystem: true (montar carpetas de trabajo como volúmenes temporales).
allowPrivilegeEscalationtrueallowPrivilegeEscalation: falsecapabilitiesConserva todas las capacidades Linux por defecto
capabilities.drop: ["ALL"] agregando únicamente las requeridas via add.


Verificación de Permisos Efectivos del Pod:
Valida el alcance de la identidad asociada al token de la cuenta de servicio (Service Account Token):

Bash
kubectl auth can-i --list --as=system:serviceaccount:<namespace>:<serviceaccount>
Paso 4: Auditoría de ACLs e IAM en Almacenamiento en la Nube
Verifica que las políticas de los depósitos (buckets/containers) no concedan acceso público accidental a secretos o copias de seguridad.

AWS S3:
Inspecciona las ACLs, políticas del bucket y el bloqueo de acceso público:

Bash
aws s3api get-bucket-acl --bucket <nombre_bucket>
aws s3api get-bucket-policy --bucket <nombre_bucket>
Azure Blob Storage:
Verifica el nivel de acceso del contenedor (Private, Blob o Container):

Bash
az storage container show-permission --name <contenedor> --account-name <cuenta>
GCP Cloud Storage:
Comprueba las vinculaciones de IAM para entidades anónimas o globales (allUsers / allAuthenticatedUsers):

Bash
gsutil iam get gs://<nombre_bucket>
Mitigación y Recomendaciones
Principio de Mínimo Privilegio (Least Privilege): Configurar permisos octales estrictos (600 para archivos sensibles, 700 para directorios protegidos) restringidos exclusivamente a la cuenta de servicio requerida.

Implementar Pod Security Standards (Restricted): Exigir políticas a nivel de clúster en Kubernetes que fuercen runAsNonRoot: true, readOnlyRootFilesystem: true y la supresión de capacidades Linux.

Habilitar Bloqueo de Acceso Público en la Nube: Activar la directiva Block Public Access a nivel global en la cuenta de AWS S3 / Azure / GCP para evitar que políticas permisivas expongan datos de almacenamiento a Internet.


