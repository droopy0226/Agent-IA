---
name: gql-rate-limit
description: Su objetivo es evaluar si los controles de seguridad del servidor o del API Gateway están configurados únicamente a nivel de transporte HTTP (contando peticiones individuales) o si evalúan el volumen real de operaciones internas ejecutadas mediante el uso de alias e inyección de consultas múltiples (batching) en un solo mensaje. Además, proporciona las directrices defensivas para implementar análisis de costo de consulta y profundidad.
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Analizar la respuesta del servidor al enviar múltiples instancias de la misma consulta o mutación dentro del mismo documento JSON mediante el uso de alias (ej. alias1: checkDiscount(code: "A"), alias2: checkDiscount(code: "B")).

- Verificar si los mecanismos de protección (como WAF o API Gateways) cuentan únicamente solicitudes HTTP entrantes en lugar del número real de resolver o mutaciones ejecutadas internamente por la consulta.

- Identificar si las consultas agrupadas permiten la ejecución en paralelo de operaciones intensivas de CPU, consultas a base de datos o intentos masivos sobre lógica de negocio sensible (ej. fuerza bruta de códigos de descuento, credenciales o PINs).


