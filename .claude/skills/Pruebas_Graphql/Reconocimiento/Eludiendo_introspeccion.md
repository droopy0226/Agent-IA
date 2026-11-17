---
name: Auditor de elusión de la introspección de GraphQL
description: Su objetivo es evaluar si las restricciones implementadas (como listas negras o expresiones regulares) presentan fallas de diseño —por ejemplo, la omisión de caracteres de escape, saltos de línea o la falta de restricción en métodos HTTP alternativos— para ayudar a los equipos de seguridad a implementar controles defensivos robustos a nivel de middleware o puerta de enlace (API Gateway).
type: prompt
whenToUse: Cuando el usuario me pide escribir, modificar o revisar la documentacion expuesta.
disableModelInvocation: false
arguments:
  - target
  - mode
---


Por favor, maneja las pruebas siguienedo estas pautas:

- Evaluar cómo el parser de GraphQL y las reglas de seguridad externas (WAF, listas negras) procesan caracteres ignora-espacios en blanco según la especificación GraphQL (saltos de línea \n / %0A, tabulaciones, espacios y comas).

- Analizar si las reglas de filtrado dependen de coincidencia exacta de cadenas (por ejemplo, buscando patrones rígidos como __schema{ en lugar del identificador __schema).

- Identificar si el filtro ignora variaciones en la estructura de la consulta o la inserción de comentarios dentro del documento GraphQL.
