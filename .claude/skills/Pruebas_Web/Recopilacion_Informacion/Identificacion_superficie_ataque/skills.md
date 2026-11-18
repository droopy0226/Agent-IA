---
name: Detección de la superficie de ataque web
description: Identificación y mapeo de la superficie de ataque web mediante enumeración DNS, descubrimiento de hosts virtuales, inspección de puertos no estándar, registros CT y fuzzeo de rutas base.
---

Paso 1: Reconocimiento DNS y Descubrimiento de Subdominios
Identifica la relación entre la dirección IP objetivo y los múltiples nombres de dominio o subdominios vinculados.

Resolución Inversa de IP (Reverse DNS / PTR):
Consulta los registros PTR para mapear nombres de dominio apuntando a la IP asignada:

Bash
dig -x 192.168.1.100 +short
Enumeración Pasiva de Subdominios:
Utiliza fuentes públicas OSINT (como SecurityTrails, VirusTotal o Amass) para encontrar subdominios registrados:

Bash
amass enum -passive -d ejemplo.com
Enumeración Activa / Fuerza Bruta DNS:
Emplea listas de palabras para descubrir subdominios no listados públicamente:

Bash
ffuf -u http://FUZZ.ejemplo.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt
Paso 2: Análisis de Certificados Digitales (Certificate Transparency)
Los registros de Transparencia de Certificados (CT) permiten descubrir nombres de host y subdominios que han solicitado certificados TLS/SSL válidos.

Consultar Registros CT Públicos (crt.sh):
Realiza una búsqueda en la API pública de crt.sh para extraer nombres alternativos de sujeto (Subject Alternative Names - SAN):

Bash
curl -s "https://crt.sh/?q=%25.ejemplo.com&output=json" | jq -r '.[].name_value' | sort -u
Paso 3: Fuzzing de Hosts Virtuales (VHost Fuzzing)
Cuando el servidor muestra una página por defecto o un mensaje de "No hay ningún servidor web configurado" al acceder directamente vía IP, inyecta la cabecera HTTP Host con diferentes nombres de dominio para descubrir Virtual Hosts.

Inyección de Cabecera Host HTTP/1.1:
Prueba combinaciones de nombres de subdominio evaluando la variación en la longitud de la respuesta HTTP:

Bash
ffuf -u http://192.168.1.100 -H "Host: FUZZ.ejemplo.com" -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -fs [longitud_respuesta_por_defecto]
Paso 4: Escaneo de Puertos TCP No Estándar
Las aplicaciones web pueden ser desplegadas en puertos arbitrarios fuera de los habituales 80 y 443 (por ejemplo, entornos de administración en puertos 8080, 8443 o 20000).

Escanear Rango Completo de Puertos:
Ejecuta un escaneo de servicios para detectar servidores HTTP/HTTPS activos en puertos altos:

Bash
nmap -sV -p 1-65535 --open 192.168.1.100
Paso 5: Descubrimiento de Rutas Base No Publicadas
Las aplicaciones web pueden coexistir en un mismo nombre de host diferenciándose únicamente por el segmento inicial de la URL (ejemplo: /app1, /app2, /helpdesk).

Fuzzing de Directorios y Rutas Raíz:
Lanza una búsqueda de directorios en el nivel raíz del host identificado para mapear las entradas base de cada aplicación:

Bash
gobuster dir -u https://www.ejemplo.com -w /usr/share/seclists/Discovery/Web-Content/common.txt
Mitigación y Recomendaciones
Mantener un Inventario de Activos Actualizado: Registrar de forma rigurosa todos los subdominios, vhosts y puertos en uso para evitar dejar interfaces desatendidas.

Restringir Hosts Virtuales No Utilizados: Desactivar bloques de configuración de vhosts obsoletos y asegurar que el Virtual Host predeterminado del servidor no revele información del sistema.

Segmentación de Red: Desplegar interfaces administrativas o servicios internos tras una red VPN o control de acceso estricto, evitando su exposición en puertos abiertos a Internet.
