---
name: Evaluación de toma de control de subdominios
description: Evaluación y prueba de vulnerabilidades de apropiación de subdominios (Subdomain Takeover) mediante la identificación de registros DNS colgantes (CNAME, NS, MX, S3, Azure, GitHub Pages), fingerprinting automatizado (Subzy, Nuclei), validación manual y análisis de impacto cruzado (Cookies, CORS, OAuth, CSP).
---

Procedimiento Paso a Paso
Paso 1: Enumeración y Filtrado de Subdominios
Utiliza herramientas de reconocimiento pasivo y activo para recopilar subdominios y filtrar aquellos con registros delegados a terceros.

Enumeración de Subdominios:

Bash
subfinder -d victim.com -o subdomains.txt
Filtrado de Registros Delegados (CNAME, NS, MX):
Filtra los subdominios para conservar exclusivamente aquellos que apuntan a alias o servidores de nombres externos:

Bash
dnsx -l subdomains.txt -cname -resp -o resolved.txt
Verificación de Registros Comodín (Wildcard DNS):
Verifica la presencia de registros CNAME comodín enviando consultas sobre subdominios aleatorios inexistentes:

Bash
dig CNAME cadena-aleatoria-inexistente.victim.com
Criterio: Si un registro CNAME comodín apunta a un servicio vulnerable (ej. *.victim.com CNAME objetivo-paas.com), reclamar el recurso otorga control sobre un número ilimitado de subdominios.

Paso 2: Detección Automatizada Basada en Huellas Digitales (Fingerprinting)
Compara las respuestas HTTP de los subdominios resolutores con firmas conocidas de recursos no reclamados (mantenidas en proyectos como can-i-take-over-xyz).

Escaneo Inicial Rápido con Subzy:

Bash
subzy run --targets subdomains.txt
Validación de Precisión con Plantillas de Nuclei:

Bash
nuclei -l subdomains.txt -t takeovers/
Ejemplo de Firma Detectada (GitHub Pages 404):

HTTP
HTTP/1.1 404 Not Found
...
<p>There isn't a GitHub Pages site here.</p>
Paso 3: Validación Manual
Evita reportar falsos positivos confirmando la resolución DNS y el estado del servicio de forma manual.

Confirmar la Resolución CNAME:

Bash
dig CNAME subdominio.victim.com
Inspeccionar la Respuesta HTTP:
Confirma que el cuerpo o cabeceras devueltas por el servidor coincidan con la firma de recurso no reclamado registrada en can-i-take-over-xyz:

Bash
curl -i http://subdominio.victim.com
Auditoría de Registros Delegados NS (Alto Impacto):
Si el subdominio utiliza una delegación NS hacia un servidor de nombres externo desaprovisionado, verifica si el dominio del servidor de nombres devuelto está libre para registro comercial:

Bash
dig NS subdominio.victim.com
Impacto: Si el dominio del servidor de nombres delegado está vencido o disponible para registro, el atacante puede registrar dicho dominio y tomar control total de la zona DNS delegada.

Paso 4: Matriz de Firmas Específicas en Proveedores Cloud
Proveedor / Servicio	Registro Típico / Condición	Respuesta / Signo de Exposición
AWS S3CNAME a bucket.s3.amazonaws.comRespuesta NoSuchBucket (bucket no existe en AWS).
AzureCNAME a App Services / CDN / Traffic ManagerMensaje de recurso desaprovisionado en Azure.
GitHub PagesCNAME a organizacion.github.ioThere isn't a GitHub Pages site here.
HerokuCNAME a app.herokuapp.comNo such app en la respuesta HTTP.
Vercel / NetlifyCNAME a *.vercel.app o *.netlify.appDominio de proyecto renombrado o eliminado.

Paso 5: Evaluación de Impacto Cruzado sobre la Aplicación Principal
Determina si la apropiación del subdominio permite comprometer componentes de seguridad o sesiones del dominio raíz (victim.com).

Lectura / Inyección de Cookies Secundarias:
Verifica si la aplicación principal emite cookies de sesión con el atributo Domain=.victim.com. De ser así, el subdominio comprometido puede leer o sobreescribir cookies de sesión.

Políticas CORS Permisivas:
Comprueba si la API principal responde con cabeceras Access-Control-Allow-Origin que acepten subdominios comodín (*.victim.com), lo que permitiría realizar solicitudes autenticadas de origen cruzado desde el subdominio atacado.

Redirecciones OAuth y Políticas CSP:

Verifica si los servidores de autorización OAuth aceptan URLs de redirección (redirect_uri) alojadas en el subdominio comprometido.

Revisa si la política Content-Security-Policy de la aplicación autoriza *.victim.com como origen confiable para la ejecución de scripts (script-src).

Mitigación y Recomendaciones
Desaprovisionamiento Seguro de Registros DNS: Establecer un procedimiento estricto en el pipeline de infraestructura para eliminar las entradas DNS (CNAME, NS, MX) inmediatamente antes o al mismo tiempo que se elimine el recurso hospedado en el proveedor de la nube.

Verificación de Propiedad de Dominio: Utilizar proveedores SaaS/PaaS que exijan la validación de propiedad de subdominio mediante registros de verificación TXT antes de permitir la vinculación de un dominio personalizado.

Monitoreo Continuo de Registros Colgantes: Implementar escaneos periódicos automatizados sobre la zona DNS de la organización para detectar alias que apunten a direcciones no resolutivas (NXDOMAIN) o códigos de error 404 de proveedores cloud.
