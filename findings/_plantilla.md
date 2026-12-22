---
id: <PROYECTO>-<NNN>                # ej. CRAPI-001; no se reutiliza aunque el hallazgo se cierre
proyecto: <slug-del-proyecto>       # igual que la carpeta findings/<slug>/ y .claude/memory/<slug>.md
titulo: <Título claro y directo>
severidad: <Crítica | Alta | Media | Baja>
cvss_version: <3.1 | 4.0>
cvss_puntuacion: <0.0–10.0>
cvss_vector: <CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N>
estado: Abierto                     # Abierto | En remediación | Cerrado | Reabierto
entorno: <Desarrollo | Staging | Producción>
fecha_deteccion: <AAAA-MM-DD>
fecha_ultima_verificacion: <AAAA-MM-DD>
fecha_cierre:                       # solo si estado = Cerrado
autorizacion: <referencia del ticket/carta indicada en el alcance (entrada/<id>/scope.md o scope/scope.md)>
---

# <ID> — <Título del hallazgo>

**Severidad:** <Crítica | Alta | Media | Baja> — CVSS <versión> <puntuación> (`<vector>`)

**Categoría de afectación:**
- <OWASP API1:2023 — Broken Object Level Authorization>
- <OWASP Top 10:2025 — A01 Broken Access Control>
- <ASVS v5 — V8.x.x>
- <CWE-639>

**Endpoint / componente afectado:**
- `<MÉTODO> <URL o ruta>` — parámetro `<nombre>` (<ruta | query | cuerpo | cabecera>)
- <archivo:línea, si se revisó código>

## Descripción del problema

<Explicación técnica del comportamiento anómalo: qué control falta o falla, por qué es explotable y bajo qué precondiciones (rol, autenticación, estado del flujo).>

## Pasos para reproducir (PoC)

> Mínimo necesario para demostrar el fallo (AGENTS.md §8). Tokens, credenciales y PII enmascarados (AGENTS.md §9): `eyJhbG…X9fQ`.

1. <Precondición: usuario A (rol X) y usuario B (rol Y) autenticados.>
2. <Solicitud que demuestra el fallo:>

```bash
curl -i -X GET 'https://<host>/<ruta>/<id-de-B>' \
  -H 'Authorization: Bearer <token-de-A-enmascarado>'
```

3. <Respuesta observada (recortada) y por qué demuestra el fallo:>

```http
HTTP/1.1 200 OK
...
```

**Resultado esperado:** <ej. 403 Forbidden / 404 Not Found>
**Resultado obtenido:** <ej. 200 OK con los datos del usuario B>

## Impacto en el negocio

<Consecuencia práctica si se explota: datos o usuarios afectados, alcance (uno, varios, todos), impacto financiero, regulatorio (p. ej. Ley 1581 de 2012 de protección de datos) o reputacional.>

## Recomendaciones de remediación

<Cambio concreto con código o configuración sintácticamente correctos en el stack del servicio.>

```<lenguaje>
// ejemplo de corrección
```

**Verificación de la corrección:** <cómo comprobar que quedó resuelto; reutilizar la PoC esperando el resultado correcto.>

## Referencias

- <OWASP / CWE / documentación del framework>

## Historial de estado

| Fecha | Estado | Detalle | Responsable |
| --- | --- | --- | --- |
| <AAAA-MM-DD> | Abierto | Hallazgo detectado y reportado | <evaluador> |
