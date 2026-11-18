---
name: Mapeo de la arquitectura de la aplicación y la cobertura de código
description: Mapeo de la arquitectura de la aplicación web y evaluación de la cobertura de código mediante rastreo automatizado (ZAP, Katana, Burp), análisis de flujo de datos, rutas de ejecución y flujos dinámicos basados en JavaScript.
---

Procedimiento Paso a Paso

Paso 1: Selección del Enfoque de Análisis de Cobertura

Acuerda y define con el propietario de la aplicación las metodologías de prueba a implementar según los componentes de mayor riesgo:

Pruebas de Rutas (Combinatorio / Valores Límite): Mapeo exhaustivo de las ramas de decisión (if/else, condicionales) evaluando parámetros límite.

Análisis de Flujo de Datos (Taint Analysis): Seguimiento del ciclo de vida de los datos desde que son ingresados por el usuario hasta su procesamiento, almacenamiento o salida en el servidor/cliente.

Pruebas de Condición de Carrera (Race Conditions): Evaluación de la consistencia de datos cuando múltiples solicitudes concurrentes modifican el mismo recurso (ejemplo: transferencias monetarias o canje de cupones).

Paso 2: Rastreo Automatizado en Aplicaciones Dinámicas y SPAsLas herramientas tradicionales que solo leen etiquetas <a href> omiten contenido generado dinámicamente o controlado por librerías JavaScript (React, Angular, Vue).

Rastreo Headless de JavaScript (Katana):

Ejecuta herramientas capaces de interpretar el DOM y ejecutar JavaScript para descubrir eventos y rutas en el cliente:

Bash

katana -u https://ejemplo.com -headless -depth 5 -jc -o endpoints_descubiertos.txt

Uso de ZAP Client Spider o Burp Suite Crawler:

Inicia la función de Client Spider en OWASP ZAP o la función de rastreo dinámico en Burp Suite indicando las URL semilla (seeds).

Paso 3: Mapeo Manual de Flujos Complejos y Multipasos

Dado que los rastreadores automatizados no pueden completar flujos con lógica condicional, formularios de varios pasos o autenticación compleja por sí solos, complementa el escaneo con exploración manual a través del proxy de intercepción.

Tratamiento de Flujos Multipasos:

Recorre manualmente flujos como procesos de compra, embudos de registro o paneles administrativos mientras el proxy registra las peticiones HTTP.

Mapeo de Rutas Protegidas:

Autentícate con diferentes roles (ejemplo: usuario estándar vs. administrador) para habilitar el rastreo en secciones que requieren sesión activa.

Paso 4: Documentación y Registro de CoberturaConsolida las rutas descubiertas en una matriz de cobertura para auditoría y validación con el cliente.

ID RutaEndpoint / URLMétodoMétodo de DescubrimientoEstado de AutenticaciónTipo de Análisis AplicadoCobertura / Estado#01/api/v1/checkoutPOSTManual (Proxy)AutenticadoFlujo de Datos / Race ConditionProbado (Sin hallazgos)#02/dashboard/#/settingsGETKatana (Headless)AutenticadoAnálisis de Rutas JSProbado (Vulnerable a XSS)#03/transfer/processPOSTManual (Proxy)AutenticadoRace ConditionPendiente de validación

Mitigación y Recomendaciones

Desactivar Entornos de Pruebas / Rutas Muertas: Eliminar del código de producción endpoints de depuración, rutas no utilizadas y comentarios de código que expongan rutas internas.

Implementar Controles de Acceso Centralizados: Asegurar que cada ruta o endpoint descubierto requiera validación de permisos explícita en el backend, sin confiar en que una ruta no esté enlazada en el HTML.
