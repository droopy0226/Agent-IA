---
name: Pruebas de seguridad de almacenamiento de objetos en la nube
description: Auditoría y evaluación de seguridad en servicios de almacenamiento en la nube (AWS S3, Azure Blob Storage, GCP Cloud Storage) abarcando pruebas de acceso no autenticado (List, Get, Put), desconfiguración de políticas ACL e IAM, análisis de URLs firmadas (Pre-Signed/SAS) y auditoría de control de versiones y ciclo de vida de objetos.
---

Procedimiento Paso a Paso

Paso 1: Identificación y Sondaje de Acceso Público

Sondea los depósitos identificados en el reconocimiento (a través de etiquetas <img>, paquetes JavaScript, respuestas de API o inspección de infraestructura) realizando las tres comprobaciones clave: listado, lectura y escritura.

Amazon S3

Formatos de URL: 
https://<bucket>.s3.<region>[.amazonaws.com/](https://.amazonaws.com/)<key> o https://s3.<region>[.amazonaws.com/](https://.amazonaws.com/)<bucket>/<key>

Operación	Pruebas de Caja Negra (cURL)	Auditoría de Caja Gris (AWS CLI)
Listar	curl -s "https://<bucket>[.s3.amazonaws.com/](https://.s3.amazonaws.com/)"	aws s3 ls s3://<bucket>
Obtener	curl -s "https://<bucket>[.s3.amazonaws.com/](https://.s3.amazonaws.com/)<key>"	aws s3 cp s3://<bucket>/<key> -
Escribir	curl -X PUT -d "test" "https://<bucket>[.s3.amazonaws.com/test.txt](https://.s3.amazonaws.com/test.txt)"	aws s3 cp test.txt s3://<bucket>/test.txt

Criterio: Un listado público exitoso devuelve un cuerpo XML con la etiqueta <ListBucketResult>. Una escritura fallida o bloqueada devuelve la etiqueta <Error><Code>AccessDenied</Code></Error>.

Azure Blob Storage
Formato de URL: 
https://<account-name>.blob.core.windows.net/<container-name>/<blob-name>
Operación	Pruebas de Caja Negra (cURL)	Auditoría de Caja Gris (Azure CLI)
Listar	curl -s "https://<account>.blob.core.windows.net/<container>?restype=container&comp=list"	az storage blob list --container-name <container>
Obtener	curl -s "https://<account>.blob.core.windows.net/<container>/<blob>"	az storage blob download --container-name <container> --name <blob>
Escribir	curl -X PUT -d "test" -H "x-ms-blob-type: BlockBlob" "https://<account>.blob.core.windows.net/<container>/test.txt"	az storage blob upload --container-name <container> --name test.txt

Criterio: Una respuesta HTTP 200 OK con la etiqueta XML <EnumerationResults> en el listado indica que el nivel de acceso es Container (público total), en lugar de Private o Blob.

Google Cloud Storage (GCS)

Formato de URL: [https://storage.googleapis.com/](https://storage.googleapis.com/)<bucket-name>/<object-name>

Operación	Pruebas de Caja Negra (cURL)	Auditoría de Caja Gris (gsutil)
Listar	curl -s "[https://storage.googleapis.com/storage/v1/b/](https://storage.googleapis.com/storage/v1/b/)<bucket>/o"gsutil ls gs://<bucket>
Obtener	curl -s "[https://storage.googleapis.com/](https://storage.googleapis.com/)<bucket>/<object>"gsutil cat gs://<bucket>/<object>
Escribir	curl -X POST --data-binary @test.txt "[https://storage.googleapis.com/upload/storage/v1/b/](https://storage.googleapis.com/upload/storage/v1/b/)<bucket>/o?uploadType=media&name=test.txt"gsutil cp test.txt gs://<bucket>/test.txt

Criterio: Un listado JSON con código 200 OK revela la exposición pública a través de vinculaciones IAM con allUsers o allAuthenticatedUsers.

Auditoría de Políticas de ACL e IAM (Caja Gris)
Verifica que las políticas configuradas apliquen el principio de mínimo privilegio y que los mecanismos de bloqueo de acceso público estén activos.

AWS S3:

Confirma la habilitación de S3 Block Public Access a nivel de cuenta y bucket.

Revisa si las ACLs o políticas contienen asignaciones a AllUsers o AuthenticatedUsers (cualquier cuenta de AWS), o si aceptan comodines ("Principal": "*"):

Bash
aws s3api get-bucket-acl --bucket <nombre_bucket>
aws s3api get-bucket-policy --bucket <nombre_bucket>
Azure Blob Storage:

Verifica el nivel de acceso del contenedor mediante az storage container show-permission.

Revisa las políticas de acceso compartido (SAS) y asignaciones de roles RBAC (Storage Blob Data Reader/Contributor).

Google Cloud Storage:

Consulta las vinculaciones IAM buscando allUsers o allAuthenticatedUsers:

Bash
gsutil iam get gs://<nombre_bucket>
Paso 3: Evaluación de URLs Firmadas / Pre-Firmadas
Audita la generación de enlaces temporales de acceso (Pre-Signed URLs, Azure SAS Tokens, GCS Signed URLs).

Tiempo de Expiración: Confirma que el parámetro de expiración (X-Amz-Expires, se=, X-Goog-Expires) esté limitado al mínimo tiempo necesario (minutos u horas) y no a días o años.

Limitación de Ámbito (Scope): Verifica que la firma restrinja el método HTTP (GET, PUT) y la clave de objeto específica, evitando tokens SAS con alcance a nivel de toda la cuenta de almacenamiento.

Resistencia a la Manipulación: Intenta modificar la ruta del recurso objetivo o los parámetros en la URL firmada manteniendo la firma intacta; la solicitud debe ser rechazada inmediatamente por el proveedor cloud.

Paso 4: Auditoría de Control de Versiones y Reglas de Ciclo de Vida
Garantiza que la eliminación de datos sensibles en la aplicación se refleje de manera efectiva en todas las versiones del almacenamiento.

Inspecionar Versiones Antiguas de Objetos:
Si un objeto sensible ha sido actualizado, rotado o "eliminado", consulta si sus versiones previas continúan siendo accesibles:

AWS S3: aws s3api list-object-versions --bucket <nombre_bucket>

GCS: gsutil ls -a gs://<nombre_bucket>/<objeto>

Azure Blobs: az storage blob list --container-name <contenedor> --include v

Políticas de Ciclo de Vida y Replicación:
Verifica si las reglas de ciclo de vida mueven datos a capas de archivo (Glacier, Archive Storage) o réplicas entre regiones, y confirma que dichas ubicaciones conserven las mismas restricciones de seguridad e IAM que el depósito de origen.

Mitigación y Recomendaciones
Habilitar Bloqueo de Acceso Público: Activar las políticas globales de bloqueo de acceso público (S3 Block Public Access, restricción de acceso anónimo en Azure Blob y GCP).

Evitar la Confusión con AuthenticatedUsers: No utilizar clases de identidad globales como AuthenticatedUsers o allAuthenticatedUsers asumiendo que representan "usuarios autenticados de mi aplicación"; estas entidades permiten el acceso a cualquier usuario con una cuenta activa en dicho proveedor cloud.

Generación Dinámica y Breve de URLs Firmadas: Generar URLs pre-firmadas por solicitud individual, con tiempos de expiración extremadamente cortos y restringidas únicamente al método y objeto requeridos.

Borrado Definitivo de Versiones: Configurar las canalizaciones de borrado de datos para incluir la eliminación explícita de identificadores de versión (VersionId) en depósitos donde el control de versiones esté activo.


