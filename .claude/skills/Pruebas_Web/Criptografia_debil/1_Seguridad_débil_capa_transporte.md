---
name: Revisión de la seguridad de TLS/SSL y certificados
description: Evaluación y auditoría de la seguridad en Transport Layer Security (TLS/SSL), identificando cifrados obsoletos, vulnerabilidades de implementación, validez de certificados digitales, estándares criptográficos clásicos y preparación para criptografía Post-Cuántica (PQC).
---

Procedimiento Paso a Paso
Paso 1: Auditoría de Protocolos y Cifrados en el Servidor
Sondea las versiones de protocolo compatibles y las suites de cifrado soportadas utilizando herramientas de análisis SSL/TLS.

Evaluación de Protocolos Obsoletos:
Comprueba que el servidor no acepte protocolos obsoletos o vulnerables:

SSLv2 / SSLv3: Vulnerables a DROWN y POODLE.

TLS 1.0 / TLS 1.1: Deprecados según la RFC 8996 (vulnerables a BEAST, Lucky 13).

Estándar Recomendado: Desplegar exclusivamente TLS 1.2 y TLS 1.3 (preferido por su soporte nativo para cifrados poscuánticos y menor latencia en el protocolo de enlace).

Identificación de Suites de Cifrado Débiles:
Asegura la desactivación de:

Cifrados EXPORT (FREAK), NULL o anónimos.

Cifrados basados en RC4 (NOMORE) o en modo CBC (BEAST/Lucky13).

Claves DHE cortas (< 2048 bits, vulnerables a LOGJAM) y compresión TLS (CRIME).

Escaneo Automatizado:

Bash
testssl.sh --fast https://ejemplo.com
# O mediante sslscan
sslscan ejemplo.com:443
Paso 2: Auditoría de Certificados Digitales y Criptografía
Parámetros de Criptografía Clásica:

Fuerza del cifrado simétrico: Mínimo 128 bits.

Firmas clásicas: RSA de al menos 3072 bits o ECDSA con curva P-256 combinados con SHA-256 o superior.

Intercambio de claves clásico: ECDHE con curvas P-256 o X25519 como mínimo.

Evaluación de Criptografía Post-Cuántica (PQC):
Verifica la adopción gradual de estándares NIST / FIPS para resistencia cuántica:

Firmas Post-Cuánticas: Al menos ML-DSA-44 (FIPS-204) o superior.

Intercambio de claves Post-Cuántico: Al menos ML-KEM-512 (FIPS-203) o esquemas híbridos en transición como X25519 + ML-KEM-768.

Verificación de Validez y Estructura del Certificado:

Caducidad y Período de Vigencia: Confirmar que el certificado no esté vencido y que su vigencia no supere los 398 días (para certificados emitidos tras el 1 de septiembre de 2020).

Autoridad de Certificación (CA): Firmado por una CA pública confiable (o CA interna corporativa validada para sistemas internos).

Subject Alternative Name (SAN): El nombre de host utilizado debe coincidir explícitamente con los campos SAN. Los navegadores modernos ignoran el campo Common Name (CN).

Riesgo de Certificados Comodín (Wildcard): Evaluar el alcance de certificados *.ejemplo.com para evitar la exposición cruzada entre entornos de diferente criticidad (dev/prod).

Paso 3: Identificación de Vulnerabilidades de Implementación
Verifica que los motores TLS y bibliotecas de cifrado del servidor no contengan vulnerabilidades conocidas históricas sin parchear:

OpenSSL: Heartbleed (CVE-2014-0160), PRNG predecible (CVE-2008-0166), renegociación insegura (CVE-2009-3555).

F5 / Appliance WAF: TLS POODLE (CVE-2014-8730).

Microsoft Schannel: Denegación de servicio / RCE (CVE-2014-6321 / MS14-066).

Paso 4: Auditoría de Contenido Mixto y Redirección
Verifica la interacción de la aplicación con la capa de transporte segura.

Contenido Activo Mixto (Mixed Active Content):
Inspecciona el código fuente en busca de scripts (.js) o hojas de estilo (.css) cargados mediante URLs no cifradas (http://).
Criterio: Los navegadores bloquean el contenido activo mixto por defecto, pero su presencia indica enlaces no migrados que deben corregirse a nivel de código.

Redirección HTTP a HTTPS y Precarga:
Confirmar que las peticiones sobre http:// devuelvan una redirección 301 o 308 hacia https://, y que el sitio esté inscrito en la lista de precarga HSTS (HSTS Preload List) para prevenir ataques de degradación con sslstrip.

Mitigación y Recomendaciones
Desplegar Configuración Recomendada (Mozilla TLS Guidelines): Configurar el servidor web utilizando perfiles Intermediate o Modern de Mozilla TLS, deshabilitando versiones anteriores a TLS 1.2.

Automatizar la Renovación de Certificados: Implementar protocolos ACME (como Let's Encrypt o administradores de certificados de nube) para gestionar renovaciones automáticas dentro de los límites de vigencia permitidos.

Migración a Esquemas Híbridos PQC: Preparar la infraestructura de red habilitando soporte para algoritmos de intercambio de claves híbridos (X25519+ML-KEM-768) en balanceadores de carga y CDN.
