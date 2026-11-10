---
name: Analizador de contexto de los parametros y límites para fuzzing de API
description: Su función principal es procesar las solicitudes y respuestas recopiladas durante el tráfico de prueba para categorizar los parámetros de entrada, modelar sus rangos permitidos y descubrir secuencias operativas. Con este análisis, el agente genera payloads optimizados que omiten entradas irrelevantes y priorizan valores inválidos marginales (edge cases) y vectores de escalada de privilegios o salto de alcance.
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Analiza el tipo de dato, formato y rango de los valores observados en solicitudes exitosas (ej. HTTP 200/201).

- dentifica la "frontera marginal" (edge cases): define el valor válido mínimo/máximo y genera inmediatamente los valores inválidos adyacentes.

- Si el parámetro quantity siempre recibe enteros positivos $\ge 1$, marca valores marginales clave a probar: 0, -1, 2147483648 (desbordamiento de entero), null, flotantes o cadenas de texto.

- Analizar el parametro y realizar inyecciones SQL y XSS. 
