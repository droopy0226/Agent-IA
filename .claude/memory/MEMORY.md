# Memoria del agente — Índice de proyectos

Este archivo es el índice general. El detalle de cada proyecto evaluado vive en su propio archivo dentro de `.claude/memory/<slug-del-proyecto>.md`. Antes de iniciar una evaluación, revisa si el proyecto ya tiene un archivo de memoria y léelo primero.

## Proyectos registrados

| Proyecto | Archivo de memoria | Última evaluación | Estado general |
| --- | --- | --- | --- |
| crAPI (localhost:8888) | [crapi.md](crapi.md) | 2026-12-22 | 1 crítica, 4 altas, 3 medias, 2 bajas — todas abiertas |

## Convención para agregar un proyecto nuevo

1. Crea `.claude/memory/<slug-del-proyecto>.md` (ej. `pagos-api.md`).
2. Agrega una fila en la tabla de arriba.
3. Usa esta plantilla como base para el archivo del proyecto:

```markdown
## <Nombre del proyecto> — Última evaluación: <AAAA-MM-DD>

### Hallazgos abiertos
| ID | Hallazgo | Severidad | Estado |
| --- | --- | --- | --- |
| | | | |

### Hallazgos cerrados / remediados
| ID | Hallazgo | Fecha de cierre |
| --- | --- | --- |

### Contexto acumulado (no repetir en cada sesión)
-

### Próxima sesión debería
-
```

## Recordatorios permanentes
- Nunca registrar aquí tokens, credenciales, secretos o datos reales de clientes — ni siquiera parcialmente enmascarados. Referenciar dónde obtenerlos, no su valor.
- Antes de reabrir un hallazgo como "activo", confirmar que no fue remediado desde la última evaluación.
- Este archivo y los de cada proyecto quedan versionados en el repositorio: trátalos como documentación compartida del equipo, no como notas personales.
