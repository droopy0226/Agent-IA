---
name: Evaluación de preguntas de seguridad
description: Evaluación y auditoría de la seguridad en esquemas de preguntas y respuestas secretas (pregeneradas y autogeneradas), análisis de adivinación contextual (OSINT/redes sociales), ataques de fuerza bruta sobre respuestas y políticas de bloqueo en flujos de recuperación de credenciales.
---

Procedimiento Paso a Paso
Paso 1: Auditoría de Preguntas Pregeneradas
Mapea el catálogo de preguntas predeterminadas disponible en el proceso de registro o restablecimiento de contraseña y clasifícalas según su categoría de riesgo.

Categorización de Riesgo en Preguntas:

Categoría de Pregunta	Ejemplo de Pregunta	Vector de Ataque / Vulnerabilidad	
Información Familiar / Personal	"¿Apellido de soltera de tu madre?", "¿Fecha de nacimiento?"	Conocido por familiares/amigos; consultable en registros públicos o OSINT.
Respuestas de Bajo Espacio de Búsqueda	"¿Tu color favorito?", "¿Marca de tu primer coche?"	Lista finita reducida susceptible a adivinación estadística / fuerza bruta.
Información Expuesta en Redes Sociales	"¿Película o equipo de deporte favorito?", "¿Nombre de tu mascota?"	Recuperable mediante perfiles públicos (LinkedIn, Facebook, Instagram).
Nombres Propios Comunes	"¿Nombre de tu profesor de secundaria?"	Vulnerable a diccionarios de nombres propios locales (SecLists).

Evaluación de Selección de Pregunta:Comprueba si la aplicación permite al usuario elegir qué pregunta responder durante la recuperación. Si el atacante puede seleccionar la pregunta a responder, el esquema se degrada al nivel de la pregunta más débil del catálogo.

Paso 2: Auditoría de Preguntas Autogeneradas por el Usuario

Evalúa si la aplicación permite al usuario definir libremente sus propias preguntas de seguridad sin aplicar reglas de validación en el servidor.

Prueba de Creación de Preguntas Triviales:

Intenta configurar preguntas y respuestas autogeneradas con patrones inseguros:

Preguntas matemáticas simples: "¿Cuánto es 1+1?" $\rightarrow$ "2".
Preguntas circulares: "¿Cuál es mi usuario?" $\rightarrow$ "admin".
Divulgación directa: "Mi clave es S3curIty" $\rightarrow$ "S3curIty".

Enumeración de Preguntas Autogeneradas (Caja Negra / Gris):

Si la aplicación permite enumerar nombres de usuario en el flujo de recuperación de contraseña, prueba enviar distintos usuarios para obtener sus preguntas personalizadas.Criterio: La exposición pública de preguntas autogeneradas débiles facilita la adivinación inmediata de las respuestas sin requerir interacción con la víctima.

Paso 3: Pruebas de Fuerza Bruta y Control de Intentos sobre Respuestas

Sondea los endpoints que procesan las respuestas de las preguntas de seguridad para verificar si aplican limitación de tasa (Rate Limiting) o bloqueo.

Prueba de Intentos Ilimitados:

Envía solicitudes sucesivas con respuestas incorrectas hacia el punto final de validación (usando Burp Intruder o ffuf):
HTTP
POST /recovery/verify-answer HTTP/1.1
Host: ejemplo.com
Content-Type: application/x-www-form-urlencoded
username=victima&question_id=3&answer=FUZZ

Evaluación de Respuestas Múltiples:
Verifica cuántas preguntas requiere responder la aplicación de forma simultánea. Si solo requiere 1 respuesta correcta de un conjunto de 3, prueba fuerza bruta de forma independiente sobre la pregunta con menor entropía.

Análisis de Impacto en Denegación de Servicio (DoS):
Evalúa si provocar deliberadamente un bloqueo por intentos fallidos en las preguntas secretas inhabilita el acceso del usuario legítimo a toda la cuenta o únicamente al flujo de recuperación.

Mitigación y Recomendaciones

Desprecar las Preguntas de Seguridad para Recuperación: 

Reemplazar el uso de preguntas y respuestas secretas por métodos de recuperación modernos y seguros (enlaces de restablecimiento temporales vía correo/SMS, tokens TOTP o códigos de respaldo de un solo uso).

Forzar Validación Múltiple Obligatoria: Si se conservan preguntas de seguridad, requerir la respuesta correcta de todas las preguntas configuradas (no solo una de ellas) y evitar que el usuario elija cuál responder durante la recuperación.

Limitación Estricta de Intentos (Rate Limiting): Bloquear el endpoint de recuperación tras un máximo de 3 a 5 intentos fallidos acumulados por cuenta e IP, requiriendo intervención por un canal alternativo para desbloquear el proceso.

Normalización Criptográfica de Respuestas: Si se almacenan respuestas en base de datos, aplicar funciones de hash con sal (Bcrypt, PBKDF2) y normalizar el texto (convertir a minúsculas, eliminar espacios en blanco redundantes) antes de calcular el hash para evitar almacenar texto plano.
