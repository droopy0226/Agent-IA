---
name: Evaluación de oracle de relleno
description: Detección y evaluación de vulnerabilidades de Padding Oracle en esquemas de cifrado por bloques (CBC, PKCS#7), análisis de respuestas y excepciones (BadPaddingException), inversión de bits (Bit-Flipping) y verificación de mecanismos de integridad (HMAC/AEAD).
---

Procedimiento Paso a Paso
Paso 1: Identificación de Candidatos a Cifrado de Bloques
Localiza parámetros o cookies almacenados en el cliente que contengan cadenas binarias codificadas.

Revisión de Parámetros Codificados:
Identifica valores codificados en Base64 o Hexadecimal en cookies de sesión, tokens o parámetros de URL.

Análisis de Múltiplos de Tamaño de Bloque:
Decodifica la cadena y verifica si su longitud es un múltiplo exacto de tamaños de bloque habituales (8 bytes para DES/3DES o 16 bytes para AES).

Ejemplo: Una cadena en Base64 que decodifica a 16 bytes o 32 bytes (incluyendo el Vector de Inicialización - IV) sugiere el uso de cifrado por bloques.

Paso 2: Análisis de Respuesta mediante Inversión de Bits (Bit-Flipping)
Sondea el comportamiento de la aplicación modificando bits en el texto cifrado para evaluar si la respuesta distingue entre errores de relleno y errores de lógica.

Inversión de Bits en Bloques Específicos:

Modifica el último byte del penúltimo bloque del texto cifrado (o el último byte del IV si solo hay un bloque).

Vuelve a codificar el parámetro enviado al servidor y observa la respuesta.

Evaluación de Respuestas Diferenciales:
Compara los tres estados fundamentales que puede devolver la aplicación:

Estado 1 (Correcto): El texto cifrado descifra correctamente y la aplicación procesa la solicitud.

Estado 2 (Error de Lógica/Formato): El texto descifrado tiene un relleno válido, pero los datos resultantes están alterados, lo que genera un error en la lógica de negocio o una excepción de la aplicación.

Estado 3 (Error de Relleno): El descifrado falla porque la sintaxis de relleno PKCS#7 es inválida.

Fuga de Excepciones Típicas:
Identifica mensajes o clases de excepción explícitas en las respuestas:

Java: javax.crypto.BadPaddingException

.NET: System.Security.Cryptography.CryptographicException: Padding is invalid and cannot be removed.

Paso 3: Identificación de Canales Laterales (Timing Attacks)
Si la aplicación no devuelve mensajes de error explícitos, evalúa si existen diferencias sutiles de tiempo o comportamiento en las respuestas.

Pruebas de Tiempo: Mide las variaciones en el tiempo de procesamiento entre solicitudes con relleno válido e inválido (el fallo en la verificación del relleno suele responder más rápido que una solicitud que pasa a procesar los datos descifrados).

Análisis de Códigos de Estado: Observa si el servidor responde con códigos HTTP distintos (por ejemplo, 500 Internal Server Error ante errores de relleno frente a 400 Bad Request o 403 Forbidden ante datos no válidos).

Paso 4: Revisión de la Autenticación de Mensajes (Caja Gris)
Revisa la implementación del código fuente para asegurar que la integridad sea comprobada antes de intentar el descifrado.

Verificación de Autenticación de Cifrado:
Confirma que el sistema utilice un modo de cifrado autenticado (AEAD) como AES-GCM o AES-CCM.

Uso de MAC (Encrypt-then-MAC):
Si se utiliza un modo no autenticado como CBC, confirma que la aplicación aplique un HMAC sobre el texto cifrado utilizando una construcción Encrypt-then-MAC, validando la firma HMAC antes de realizar cualquier operación de descifrado.

Mitigación y Recomendaciones
Migrar a Cifrado Autenticado (AEAD): Reemplazar modos de operación no autenticados (como CBC) por modos AEAD estandarizados como AES-GCM o ChaCha20-Poly1305.

Aplicar Encrypt-then-MAC: Si el uso de CBC es indispensable, calcular y verificar un código de autenticación de mensaje (HMAC) sobre el texto cifrado completo utilizando una clave independiente antes de descifrar.

Manejo Uniforme de Errores Criptográficos: Configurar la aplicación para que cualquier falla durante el procesamiento de un mensaje cifrado (error de firma, error de formato o error de relleno) devuelva una respuesta idéntica y genérica (por ejemplo, un error neutro 400 Bad Request), sin revelar el motivo exacto de la falla ni introducir diferencias de tiempo procesal.


