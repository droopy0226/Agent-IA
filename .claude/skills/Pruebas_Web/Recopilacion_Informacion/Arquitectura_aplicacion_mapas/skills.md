---
name: Mapeo de la arquitectura de aplicaciones web
description: Mapeo y análisis de la arquitectura de aplicaciones web, identificando componentes como PaaS, Serverless, Microservicios, Buckets de almacenamiento, Bases de Datos, Mecanismos de Autenticación, Proxies Inversos, Balanceadores de Carga, CDNs y WAFs.
---

Procedimiento Paso a Paso
Paso 1: Identificación del Modelo de Alojamiento y Arquitectura
Analiza los nombres de dominio, estructuras de URL y patrones de respuesta para determinar el entorno de ejecución.

Detección de Entornos PaaS / Serverless / Cloud:
Revisa los registros DNS CNAME y dominios predeterminados:

Azure App Services: *.azurewebsites.net

AWS S3 Buckets / Static Hosting: BUCKET.s3.amazonaws.com o [s3.REGION.amazonaws.com/BUCKET](https://s3.REGION.amazonaws.com/BUCKET)

Azure Blob Storage: ACCOUNT.blob.core.windows.net

Detección de Microservicios:
Inspecciona las llamadas a APIs desde la consola de desarrollador del navegador. La presencia de múltiples firmas tecnológicas en cabeceras de respuesta o la variación en los formatos de error según la ruta (/api/v1/users vs /api/v1/payments) sugiere una arquitectura basada en microservicios enrutados por una API Gateway.

Paso 2: Análisis de Mecanismos de Autenticación y Bases de Datos
Determina los sistemas de verificación de identidad e infiere el motor de base de datos subyacente.

Identificación de Autenticación:

HTTP Basic: Encabezado WWW-Authenticate: Basic (diálogo emergente del navegador).

NTLM / Active Directory: Encabezado WWW-Authenticate: NTLM o solicitud de credenciales con formato DOMINIO\usuario.

OAuth / OIDC / SAML (SSO): Redirecciones a proveedores de identidad externos (/oauth/authorize, /saml/sso).

Inferencia / Identificación de Base de Datos:

Escanea puertos estándar de bases de datos si el servidor está expuesto directamente (MySQL: 3306, PostgreSQL: 5432, MSSQL: 1433, MongoDB: 27017).

Genera errores controlados enviando caracteres especiales (', ", \):

Errores de sintaxis T-SQL -> Microsoft SQL Server

Errores de sintaxis PL/SQL -> Oracle

Errores pg_query() -> PostgreSQL

Paso 3: Identificación de Proxies Inversos, Balanceadores y CDNs
Determina la presencia de capas intermedias de red examinando las cabeceras HTTP y el comportamiento ante múltiples solicitudes.

Detección de CDN (Cloudflare, Akamai, Fastly):
Realiza una consulta WHOIS/DNS sobre la dirección IP pública del dominio:

Bash
whois $(dig +short ejemplo.com | tail -n1)
Detección de Balanceadores de Carga y Proxies Inversos:

Analiza variaciones en la cabecera Server o la presencia de cookies persistentes de balanceo (ejemplo: BIGipServer para F5 BIG-IP).

Comprueba discrepancias entre el servidor frontend y la aplicación backend (ejemplo: Server: nginx respondiendo sobre una aplicación ASP.NET).

Paso 4: Detección de Componentes de Seguridad (WAF e IPS)
Evalúa la presencia de mecanismos de filtrado activo de tráfico web y red.

Detección de WAF (Web Application Firewall):
Envía parámetros con vectores de prueba conocidos para observar si son bloqueados con respuestas 403 Forbidden o páginas de bloqueo personalizadas:

Bash
curl -i "https://ejemplo.com/?foo=' UNION SELECT 1--"
curl -i "https://ejemplo.com/?bar=<script>alert(1)</script>"
Detección de Firewall de Red / IPS:

Realiza un escaneo SYN con Nmap. Un estado filtered (sin respuesta TCP RST) sugiere la presencia de un firewall de red.

La pérdida repentina de conectividad desde tu dirección IP tras un escaneo rápido indica la activación de un IPS (Network Intrusion Prevention System).

Mitigación y Recomendaciones
Controles de Acceso en Origen (Origin Shielding): Configurar los servidores backend para aceptar tráfico exclusivamente proveniente de las direcciones IP de la CDN o WAF, impidiendo el acceso directo a la infraestructura interna.

Normalización y Ocultamiento de Cabeceras: Omitir o estandarizar cabeceras de respuesta (Server, X-Powered-By, cookies de balanceador) para dificultar el reconocimiento pasivo.

Aislamiento de Recursos de Terceros: Validar y restringir los scripts externos mediante políticas de seguridad de contenido (CSP - Content Security Policy) e Integridad de Subrecursos (SRI).
