---
name: Pruebas de confusión de rutas y engaño de caché
description: Evaluación y detección de discrepancias en el procesamiento de rutas (Path Confusion) entre capas perimetrales (CDN, WAF, Reverse Proxy) y aplicaciones de origen, abarcando variaciones en barras diagonales finales, mayúsculas/minúsculas, normalización, codificación porcentual y vulnerabilidades de Web Cache Deception.
---

Procedimiento Paso a Paso
Paso 1: Pruebas de Variación de Ruta (Caja Negra)
Selecciona un endpoint de referencia protegido o dinámico (por ejemplo, /user/dashboard) y compara la respuesta del servidor (código de estado, cuerpo y cabeceras de caché) al enviar variantes sintácticas.

Prueba de Barra Diagonal Final (Trailing Slash):
Comprueba si las reglas de control de acceso o de almacenamiento en caché se aplican de manera asimétrica al incluir o remover la barra final:

Ruta base: GET /user/dashboard

Variante: GET /user/dashboard/

Sensibilidad a Mayúsculas y Minúsculas (Case Sensitivity):
Evalúa si la capa perimetral (CDN/WAF) o el backend normalizan los caracteres de forma inconsistente:

Ruta base: GET /user/dashboard

Variantes: GET /User/Dashboard, GET /USER/DASHBOARD

Normalización y Repetición de Separadores:
Sondea la interpretación de barras repetidas o segmentos nulos dentro del mismo ámbito:

Variantes: GET /user//dashboard, GET /user/./dashboard

Codificación Porcentual (Percent-Encoding):
Prueba el envío de separadores o caracteres codificados para verificar si la verificación de seguridad ocurre antes o después de la decodificación HTTP:

Variantes: GET /user%2Fdashboard, GET /user/dashboard%2F..%2Fdashboard

Criterio de hallazgo: Existe una vulnerabilidad cuando alguna de las variantes permite acceder al recurso evadiendo la autenticación, ejecuta un controlador distinto o responde con cabeceras de almacenamiento en caché que no se presentan en la ruta canónica.

Paso 2: Evaluación de Engaño de Caché Web (Web Cache Deception)
Aprovecha la discrepancia donde la CDN interpreta la solicitud como un recurso estático almacenable, mientras que la aplicación backend procesa la solicitud y devuelve contenido dinámico sensible del usuario.

Inyección de Sufijos Estáticos:
Solicita una ruta privada o protegida añadiendo un segmento con extensión estática típica (como .js, .css, .png):

HTTP
GET /user/dashboard/nonexistent.js HTTP/1.1
Host: ejemplo.com
Análisis del Comportamiento en la Caché:

Comportamiento del Origen: Si el servidor backend ignora la extensión arbitraria .js y devuelve la información privada del panel del usuario con un código 200 OK.

Comportamiento de la CDN: Si el componente de caché evalúa únicamente la extensión final (.js) y almacena públicamente la respuesta (Cache-Control: public, cabeceras X-Cache: HIT).
Impacto: Un tercero no autenticado que solicite posteriormente la misma URL pública obtendrá la copia en caché que contiene los datos privados de la víctima.

Paso 3: Revisión de Patrones de Enrutamiento en Código Fuente (Caja Blanca)
Audita los archivos de definición de rutas de la aplicación para identificar expresiones regulares o reglas de coincidencia ambiguas.

Inspección de Expresiones Regulares en Enrutadores (Ejemplo en Django):
Revisa los archivos de configuración de URLs (urls.py o equivalentes en Express, Rails, Spring):

Python
# Configuración insegura en Django urls.py:
from django.urls import re_path
from . import views

urlpatterns = [
    # La expresión regular no delimita el final de la cadena ($) de forma estricta:
    re_path(r'.*^dashboard', views.path_confusion, name='index'),
]
Análisis del Riesgo en el Enrutamiento:
La falta de anclajes estrictos (como ^ y $) o el uso de comodines permisivos permite que solicitudes como /dashboard/estatico.js sean procesadas por la vista path_confusion, facilitando la explotación de Web Cache Deception si la aplicación se despliega tras una CDN.

Mitigación y Recomendaciones
Normalización Unificada de Rutas: Asegurar que todos los componentes de la arquitectura (CDN, WAF, Reverse Proxy y servidores de aplicaciones) apliquen el mismo estándar de normalización de URLs (decodificación, eliminación de barras redundantes y tratamiento de mayúsculas/minúsculas) antes de evaluar reglas de seguridad o almacenamiento.

Configuración Estricta de Claves de Caché (Cache Keys): Configurar las reglas de la CDN o proxy para que las decisiones de almacenamiento no dependan únicamente de la extensión del archivo en la URL, sino de las cabeceras Cache-Control explícitas devueltas por el origen.

Cabeceras de Control de Caché Explícitas: Asegurar que todos los endpoints que sirvan datos dinámicos, sensibles o autenticados incluyan explícitamente la cabecera:

HTTP
Cache-Control: no-store, private
Delimitación Estricta en Expresiones Regulares: Definir patrones de enrutamiento con delimitadores de inicio y fin explícitos (ejemplo: ^/user/dashboard$) para impedir la coincidencia de sufijos o prefijos arbitrarios.


