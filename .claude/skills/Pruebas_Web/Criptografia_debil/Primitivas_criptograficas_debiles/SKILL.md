---
name: Revisión de la criptografía débil y la gestión de claves
description: Identificación y evaluación de algoritmos criptográficos débiles o en desuso (MD5, SHA-1, RC4, DES, RSA-1024), modos de operación inseguros (ECB), vectores de inicialización (IV) estáticos o predecibles, derivación de claves deficiente (PBKDF2 con iteraciones insuficientes) y búsqueda de claves incrustadas en código.
---

Procedimiento Paso a Paso

Paso 1: Matriz de Requisitos Criptográficos Mínimos

Valida los algoritmos y longitudes de clave utilizados contra la siguiente tabla de referencia:

Función Criptográfica	Estándar Mínimo Seguro	Algoritmos / Parámetros Inseguros (A Rechazar)
Cifrado Simétrico	AES-128 o AES-256 (Modos GCM, CCM o CBC con HMAC).	DES, 3DES (2TDEA), RC4, RC2, Blowfish, Modo ECB.
Generación de IVsCSPRNG impredecible (SecureRandom), único por cada operación.IVs estáticos, reutilizados, o generados con java.util.Random.	
Cifrado Asimétrico	ECC (Curve25519, Secp256r1) o RSA $\ge$ 2048 bits (con OAEP).RSA < 2048 bits, RSA con relleno PKCS#1 v1.5 sin verificar.
Firma Digital	ECDSA (256 bits), Ed25519, RSA-PSS $\ge$ 2048 bits.SHA1withRSA, MD5withRSA, DSA < 2048 bits.
Hash de Mensaje / Integridad	SHA-256, SHA-384, SHA-512, HMAC-SHA2.MD4, MD5, SHA-1, CRC32.
Hash de Contraseñas	Argon2id, Bcrypt, Scrypt o PBKDF2-HMAC-SHA256 ($\ge$ 600,000 iteraciones en OWASP / $\ge$ 10,000 FIPS).MD5 puro, SHA-1, PBKDF2WithHmacMD5, iteraciones < 10,000.
Intercambio de Claves	ECDH / X25519 $\ge$ 256 bits, Diffie-Hellman $\ge$ 2048 bits.DH < 2048 bits, esquemas sin Forward Secrecy.

Revisión de Código Fuente - Algoritmos y Modos de Cifrado
Audita las llamadas a API criptográficas (ejemplo en Java/Android/NET) para detectar instanciaciones inseguras.

Búsqueda de Algoritmos Débiles y Modo ECB:
Busca cadenas de texto que instancien algoritmos en desuso o el modo ECB:

Java
// INSEGURO: Uso de DES y modo CBC/ECB sin autenticación
Cipher c1 = Cipher.getInstance("DES/CBC/PKCS5Padding");
Cipher c2 = Cipher.getInstance("AES/ECB/PKCS5Padding"); // Prohibido: Revela patrones
Configuración Segura:

Java
// SEGURO: AES en modo GCM (Autenticado - AEAD)
Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
Auditoría de Generación de Vectores de Inicialización (IV):
Comprueba que el IV no sea fijo ni utilice clases pseudoaleatorias débiles:

Java
// INSEGURO: Generador no seguro o IV constante
Random random = new Random(); // Inseguro
byte[] iv = new byte[16];
random.nextBytes(iv);

// SEGURO: Generador criptográficamente fuerte (CSPRNG)
SecureRandom secureRandom = new SecureRandom();
byte[] newIv = new byte[12]; // 12 bytes para AES-GCM
secureRandom.nextBytes(newIv);
GCMParameterSpec spec = new GCMParameterSpec(128, newIv);
Invocaciones de Funciones Hash y Firma:
Identifica la creación de resúmenes (digests) o firmas basados en SHA-1 o MD5:

Java
// INSEGURO
MessageDigest md = MessageDigest.getInstance("MD5");
Signature sig = Signature.getInstance("SHA1withRSA");
Paso 3: Auditoría de Funciones de Derivación de Claves (PBKDF2 / Hash de Contraseñas)
Verifica la implementación de algoritmos de hashing orientados a contraseñas.

Revisión de Parámetros de PBKDF2:

Asegúrate de que el pseudo-random function (PRF) no sea MD5 ni SHA-1.

Verifica que el contador de iteraciones cumpla con las recomendaciones actuales y que el salt sea generado aleatoriamente por cada usuario.

Java
// INSEGURO: HMAC-MD5 y pocas iteraciones
PBEKeySpec spec = new PBEKeySpec(password, salt, 1000, 256);
SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacMD5");

// SEGURO: HMAC-SHA256 con iteraciones suficientes y SecureRandom salt
byte[] salt = new byte[16];
new SecureRandom().nextBytes(salt);
PBEKeySpec spec = new PBEKeySpec(password, salt, 600000, 256);
SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
Paso 4: Búsqueda de Claves y Secretos Incrustados (Hardcoded Keys)
Realiza escaneos sobre el repositorio de código fuente para localizar claves privadas, tokens o contraseñas asignadas directamente en variables.

Expresiones de Búsqueda por Palabras Clave de Claves y Secretos:

Bash
grep -r -E -i "public_key|private_key|secret_key|shared_secret|api_key|passwd|password|crypto|base64" ./src/
Identificación de Asignaciones de Claves Simétricas en Código:

Java
// INSEGURO: Clave secreta fija en el código
byte[] keyBytes = "ClaveSecreta1234".getBytes();
SecretKeySpec skey = new SecretKeySpec(keyBytes, "AES");
Mitigación y Recomendaciones
Migrar a Cifrado Autenticado (AEAD): Utilizar AES-GCM o ChaCha20-Poly1305 para cifrado simétrico, descartando definitivamente los modos ECB y CBC sin MAC.

Usar Fuentes de Aleatoriedad Criptográfica (CSPRNG): Sustituir todas las llamadas a java.util.Random o equivalentes por SecureRandom (Java), crypto/rand (Go), o crypto.getRandomValues() (JS).

Aumentar el Trabajo en Hash de Contraseñas: Reemplazar funciones de hash tradicionales por Argon2id, Bcrypt o PBKDF2-HMAC-SHA256 con un mínimo de 600,000 iteraciones (o según las capacidades de la infraestructura).

Gestión Extern de Claves: Extraer todas las claves privadas y secretos fuera del código fuente, almacenándolos en un administrador de claves especializado (AWS KMS, Azure Key Vault, HashiCorp Vault).
