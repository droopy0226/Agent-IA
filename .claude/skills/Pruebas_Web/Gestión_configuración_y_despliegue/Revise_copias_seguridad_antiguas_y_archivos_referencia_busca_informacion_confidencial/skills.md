---
name: Detección de archivos sin referencias y de respaldo
description: Localización y análisis de archivos antiguos, copias de seguridad (.bak, .old, .env), código fuente expuesto, artefactos en almacenamiento en la nube (S3, Azure Blobs) y nombres de archivo heredados (8.3) para prevenir la divulgación de credenciales y rutas internas.
---


Procedimiento Paso a Paso

Paso 1: Fuzzing de Extensiones y Listas de Palabras Sensibles

Lanza escaneos automatizados combinando nombres de archivos conocidos con extensiones de copia de seguridad y archivos de configuración crítica.

Pruebas de Extensiones por Categórica:

Analiza las respuestas devueltas para cada categoría clave:

Categórica	Ejemplos de Extensiones / Archivos	Riesgo / Manejo
Secretos / Configuración.env, .pem, .key, .tfstate, .tfvars, .htpasswd, config.jsonCrítico: Nunca deben ser accesibles públicamente.
Copias de Seguridad / Archivos.bak, .old, .orig, .swp, ~, .zip, .tar.gz, .7zAlto: Revelan código fuente completo o componentes desactualizados.
Artefactos de Datos.db, .sqlite, .sqlite3, .parquet, .csv, .ipynbVariable: Requiere inspección manual para confirmar credenciales o datos sensibles.
Código Fuente Original.java, .py, .phps, .cs, docker-compose.yml

Detección Automatizada:
Utiliza herramientas de fuzzing como ffuf o gobuster utilizando listas de extensiones personalizadas derivadas de las páginas activas identificadas (login.php -> login.php.bak, login.php~, login.old):

Bash
ffuf -u https://ejemplo.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/raft-large-files.txt
Paso 2: Análisis de Nombres de Archivo Heredados en Windows (8.3 Short Names)
En servidores IIS / Windows con generación de nombres 8.3 habilitada, archivos con nombres largos o protegidos pueden ser accesibles a través de su equivalente abreviado.

Identificación de Accesibilidad 8.3:
Sondea el servidor para comprobar si responde de forma diferencial a patrones de nombres cortos (FILE~1.PHT o CONFIG~1.INC).

Bash
curl -i "https://ejemplo.com/secret_config_backup.inc~1"
curl -i "https://ejemplo.com/SECRE~1.INC"
Validación:
Confirma si la resolución abreviada permite descargar el archivo como texto plano saltándose la regla del controlador (handler) del nombre largo.

Paso 3: Análisis de Pistas en Código Fuente, Comentarios y robots.txt
Inspecciona recursos publicados para inferir la existencia de rutas, páginas no enlazadas o formularios deshabilitados.

Revisión de Comentarios y Scripts Frontend:
Busca referencias a endpoints de administración o archivos de carga deshabilitados en comentarios HTML (<!-- <a href="upload.jsp"> -->) o en variables JavaScript (if (isAdmin) menu.add(...)).

Inspección de /robots.txt y Desindexación:
Revisa las directivas Disallow: en el archivo robots.txt para identificar carpetas restringidas (/Admin, /backup, /include, /uploads).

Paso 4: Detección de Artefactos Olvidados en Almacenamiento en la Nube
Identifica depósitos de almacenamiento de objetos asociados al objetivo que contengan copias de seguridad o datos de despliegue.

Enumeración de Buckets / Contenedores:
Utiliza convenciones de nombres basadas en la organización (empresa-backup, empresa-assets, empresa-dev, app-uploads) o referencias encontradas en paquetes JS y registros DNS.

Bash
cloud_enum -k empresa_objetivo
Inspección de Objetos:
Comprueba si existen archivos .tfstate, exportaciones de bases de datos (.sql) o binarios de CI/CD que sean legibles públicamente de manera directa.

Paso 5: Verificación Manual y Confirmación del Hallazgo
Para evitar falsos positivos (páginas de error genéricas 200 OK), aplica la siguiente lista de verificación antes de reportar un resultado:

Confirmación de Contenido: Verifica que la respuesta HTTP no sea una página 404/ Error personalizada estilizada con código de respuesta 200.

Sensibilidad del Dato: Descarga y lee el contenido para verificar la presencia explícita de credenciales, cadenas de conexión, trazas de código o datos personales.

Mitigación y Recomendaciones
Desactivar la Generación de Nombres 8.3: Configurar el registro de Windows para deshabilitar la creación de nombres de archivo cortos en el sistema de archivos NTFS (fsutil behavior set disable8dot3 1).

Restricción de Extensiones Sensibles: Configurar las reglas del servidor web/proxy inverso para denegar explícitamente el acceso a extensiones de copia de seguridad y archivos ocultos (.env, .git, .bak, .old, .*).

Limpieza en Pipelines de Despliegue (CI/CD): Asegurar que las tareas de despliegue eliminen carpetas temporales, artefactos de compilación y archivos .env antes de publicar la versión en producción.

Políticas de Acceso Estrictas en Almacenamiento Nube: Aplicar bloqueos de acceso público (Block Public Access) en depósitos S3 / Blob Storage y restringir las lecturas mediante políticas IAM o URL firmadas con tiempo de expiración corto.
