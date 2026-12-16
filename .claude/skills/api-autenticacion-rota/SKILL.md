---
name: api-autenticacion-rota
description: Esta categoría agrupa los fallos de diseño o implementación que permiten a un atacante suplantar la identidad de otros usuarios legítimos o comprometer tokens y credenciales.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Permite el relleno de credenciales, donde el atacante utiliza la fuerza bruta con una lista de nombres de usuario y contraseñas válidos.

- Permite a los atacantes realizar un ataque de fuerza bruta contra la misma cuenta de usuario, sin presentar ningún mecanismo de captcha o bloqueo de cuenta.

- Permite contraseñas débiles.

- Envía detalles de autenticación confidenciales, como tokens de autenticación y contraseñas, en la URL.

- Permite a los usuarios cambiar su dirección de correo electrónico, su contraseña actual o realizar cualquier otra operación confidencial sin solicitar confirmación de contraseña.

- No valida la autenticidad de los tokens.

- Acepta tokens JWT sin firmar/con firma débil ( {"alg":"none"})

- No valida la fecha de caducidad del JWT.

- Utiliza contraseñas en texto plano, sin cifrar o con un hash débil.

- Utiliza claves de cifrado débiles.

Además, un microservicio es vulnerable si:

- Otros microservicios pueden acceder a él sin autenticación.

- Utiliza tokens débiles o predecibles para aplicar la autenticación.
