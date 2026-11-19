---
name: Política de contraseñas y evaluación de calidad
description: Evaluación y prueba de la solidez de las políticas de contraseñas, abarcando longitud, complejidad, resistencia a diccionarios de contraseñas comunes (SecLists), historial y reutilización, patrones basados en datos del usuario y validación de credenciales alternativas (PIN, SSN, preguntas de seguridad).
---

Procedimiento Paso a Paso

Paso 1: Auditoría de Longitud, Complejidad y Conjunto de Caracteres

Prueba los límites de entrada en los formularios de registro, actualización y restablecimiento de contraseña.

Evaluación de Longitud Mínima y Máxima:

Intentar definir contraseñas de menos de 8 a 12 caracteres (el estándar moderno NIST SP 800-63B recomienda un mínimo de 8 caracteres, siendo preferible $\ge 12$).

Verificar la longitud máxima permitida enviando contraseñas largas ($\ge 64$ o $128$ caracteres, o cadenas compuestas por frases de paso / passphrases). Riesgo: Limitar la longitud máxima a valores bajos (ej. 16 caracteres) o truncar silenciosamente la contraseña degrada severamente la entropía.

Soporte de Caracteres y Conjuntos:

Probar el uso de espacios, emojis, caracteres Unicode y símbolos especiales (!@#$%^&*()_+-=[]{}|;:',.<>?/).

Confirmar que la aplicación no prohíba arbitrariamente el uso de caracteres especiales ni fuerce reglas de complejidad rígidas que induzcan a patrones predecibles (como iniciar con mayúscula y terminar en 1!).

Paso 2: Evaluación de Contraseñas Comunes y Datos del Usuario

Verifica si el sistema bloquea contraseñas conocidas o derivadas de la identidad del usuario.

Prueba con Diccionarios de Contraseñas Filtradas:

Intenta registrar o cambiar la contraseña a valores incluidos en listas de credenciales populares (ejemplo: SecLists Top 10,000 Passwords):

Plaintext

123456, password, qwerty, Password1!, admin123, Letmein123

Validación de Datos Contextuales del Usuario:

Intenta configurar una contraseña que contenga o coincida con:

Nombre de usuario (username), nombre o apellido.

Correo electrónico o dominio de la organización.

Fecha de nacimiento o número de documento proporcionado en el registro.Criterio: El backend debe rechazar peticiones donde la contraseña contenga directamente la identidad o datos personales del usuario.

Paso 3: Auditoría del Historial y Frecuencia de Cambio de Contraseñas

Sondea si las restricciones sobre la reutilización de claves pueden ser eludidas.

Prueba de Reutilización Directa:

Intenta cambiar la contraseña actual a una de las últimas 5 a 8 contraseñas utilizadas previamente por la cuenta.

Evasión del Historial por Cambios Rápidos (History Bypass):

Si la aplicación guarda un historial de las últimas 5 contraseñas pero no restringe la frecuencia de cambio, realiza 5 cambios de contraseña consecutivos e inmediatos.

En el 6.º cambio, intenta volver a configurar la contraseña inicial.Criterio: La aplicación debe aplicar un tiempo de espera mínimo entre cambios o mantener un historial amplio que no pueda purgarse en una sola sesión de forma automatizada.

Revisión de Expiración Periódica:

Verifica si la aplicación fuerza la caducidad periódica de contraseñas (ej. cada 90 días).Nota de Estándar: Guías como NIST SP 800-63B y NCSC desaconsejan la expiración periódica obligatoria sin evidencia de compromiso, ya que lleva a los usuarios a modificar claves mediante patrones predecibles (Spring2024! $\rightarrow$ Summer2024!).

Paso 4: Evaluación de Credenciales Alternativas Débiles

Analiza la seguridad de los factores secundarios o alternativos de autenticación suministrados por el usuario.

Análisis de PINs y Código Numeric:

Si la aplicación utiliza PINs (ej. de 4 o 6 dígitos) como único factor o para autorizar transacciones, verifica si se bloquean secuencias obvias (0000, 1234, 1111, año de nacimiento).

Evaluación de Preguntas de Seguridad (Security Questions):

Comprueba si las respuestas a preguntas secretas ("¿Nombre de tu primera mascota?", "Ciudad de nacimiento") son fácilmente obtenibles mediante ingeniería social o fuentes OSINT.

Verifica si las respuestas son sensibles a mayúsculas/minúsculas o si admiten respuestas cortas sujetas a fuerza bruta.

Identificadores Estáticos (SSN, DNI, Fecha de Nacimiento):

Confirmar que el sistema nunca utilice números de identificación pública, fechas de nacimiento o números de seguro social como credencial única de autenticación.

Mitigación y Recomendaciones

Adoptar Guías NIST SP 800-63B:

Permitir contraseñas de al menos 8 a 64+ caracteres (favoreciendo el uso de passphrases).

Comprobar las contraseñas elegidas contra listas de claves comprometidas (compromised password dictionaries).

Eliminar reglas de complejidad rígidas (ej. exigir al menos un número y un símbolo) si se implementa validación contra diccionarios.

Eliminar la caducidad periódica obligatoria de contraseñas a menos que exista un mandato regulatorio específico (ej. PCI DSS).

Validación Contextual: Rechazar contraseñas que contengan el nombre de usuario, correo o fragmentos de la información personal del perfil.

Reemplazar Preguntas de Seguridad: Sustituir el uso de preguntas secretas por mecanismos MFA basados en estándares (TOTP, WebAuthn/FIDO2).
