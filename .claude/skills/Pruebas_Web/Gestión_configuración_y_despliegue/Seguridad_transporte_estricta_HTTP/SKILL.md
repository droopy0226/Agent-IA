---
name: Pruebas y auditoría de seguridad HSTS
description: Auditoría y evaluación del encabezado HTTP Strict Transport Security (HSTS), directivas (max-age, includeSubDomains, preload), protección contra la brecha de la primera visita (TOFU), mitigación de ataques SSL Stripping y preparación para la lista de precarga.
---

Procedimiento Paso a Paso
Paso 1: Inspección del Encabezado HSTS y Directivas
Inspecciona la respuesta HTTP enviada exclusivamente sobre el canal HTTPS cifrado.

Obtener el Encabezado mediante cURL:

Bash
curl -s -D- https://ejemplo.com | grep -i "strict-transport-security"
Respuesta de ejemplo óptima para precarga:

HTTP
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
Evaluación de Directivas:

max-age: Debe ser de al menos 31536000 segundos (1 año). Si el dominio está o se enviará a la lista de precarga, debe ser de al menos 63072000 segundos (2 años). Valores sustancialmente menores o max-age=0 representan una configuración deficiente (salvo que sea un proceso de revocación intencional).

includeSubDomains: Aplica la política HSTS a todos los subdominios actuales y futuros.

preload: Indica la intención del propietario del dominio de incluirlo en la lista de precarga distribuida estáticamente en los navegadores.

Paso 2: Verificación de la Ruta de Redirección Inicial (HTTP a HTTPS)
Dado que los navegadores solo almacenan HSTS tras procesar el encabezado por primera vez sobre HTTPS, la primera visita (o visitas tras la expiración de la política) puede realizarse sobre HTTP en texto plano.

Sondeo de la Redirección HTTP Inicial:

Bash
curl -s -D- http://ejemplo.com | head -n 10
Validación de Comportamiento:

Código de Estado: Debe devolver una redirección inmediata (301 Moved Permanently o 308 Permanent Redirect) hacia el equivalente https://.

Omisión de HSTS en HTTP: La especificación RFC 6797 dictamina que los navegadores deben ignorar el encabezado HSTS si se envía sobre HTTP sin cifrar; el encabezado debe ser reafirmado en la respuesta HTTPS resultante.

Paso 3: Validación de Subdominios y Contenido Mixto
Analiza la infraestructura asociada al dominio base para evitar la caída de servicios que no soporten HTTPS.

Auditoría de Subdominios (includeSubDomains):
Verifica aleatoriamente subdominios secundarios (ejemplo: mail.ejemplo.com, dev.ejemplo.com, vpn.ejemplo.com).
Criterio: Si un subdominio no cuenta con un certificado TLS válido o no soporta HTTPS, quedará inaccesible para los usuarios que hayan almacenado la política HSTS del dominio raíz.

Interacción con Enlaces y Contenido Mixto:
HSTS fuerza la actualización a HTTPS para la navegación del mismo origen, pero no reescribe automáticamente referencias explícitas a dominios de origen cruzado en el marcado ([http://terceros.com/](http://terceros.com/)...). Revisa el código fuente para asegurar que todas las referencias absolutas utilicen HTTPS.

Paso 4: Comprobación del Estado de Precarga (HSTS Preload List)
La directiva preload en la respuesta HTTP no aplica protección por sí misma en el navegador; el dominio debe figurar registrado en la lista global de hstspreload.org.

Consultar el Estado en la API de Preload:

Bash
curl -s "https://hstspreload.org/api/v2/status?domain=ejemplo.com"
Requisitos Prerequisito para el Envío:

Certificado HTTPS válido en el dominio base y subdominio www (si existe registro DNS).

Redirección de HTTP a HTTPS en el dominio base.

Encabezado HSTS con max-age >= 31536000, e inclusión explícita de includeSubDomains y preload.

Mitigación y Recomendaciones
Despliegue Gradual de max-age: Al implementar HSTS por primera vez, incrementa el valor de max-age de forma escalonada (ejemplo: de 5 minutos 300, a 1 semana 604800, a 1 año 31536000) para validar que ningún subdominio o servicio crítico sea interrumpido.

Configuración en el Borde (CDN / Reverse Proxy): En arquitecturas con CDN o balanceador de carga, asegura que el encabezado HSTS sea inyectado en la capa que finaliza la conexión TLS hacia el usuario final.

Aprobar el Envío a Precarga a Nivel Organizacional: Debido a que la inclusión en la lista de precarga toma meses en revertirse, la solicitud formal en hstspreload.org debe autorizarse explícitamente y nunca ejecutarse sin consentimiento durante una evaluación de seguridad.
