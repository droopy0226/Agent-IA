# Hallazgos

Registro de hallazgos de todas las evaluaciones, con seguimiento de su ciclo de vida entre sesiones (CLAUDE.md §5 y §13).

## Estructura

```
findings/
├── README.md                  # este archivo
├── _plantilla.md              # plantilla de hallazgo: cópiala, no la edites
└── <proyecto>/                # mismo slug que .claude/memory/<proyecto>.md
    └── <AAAA-MM-DD>-<ID>.md   # fecha de detección + ID del hallazgo
```

Ejemplo: `findings/crapi/2026-12-16-CRAPI-001.md`.

## Convenciones

- **ID:** `<PROYECTO>-<NNN>`, en mayúsculas y con numeración correlativa por proyecto (`CRAPI-001`, `CRAPI-002`…). Un ID no se reutiliza nunca, aunque el hallazgo se cierre.
- **Nombre del archivo:** la fecha es la de **detección** y no cambia. Las verificaciones posteriores se registran en `fecha_ultima_verificacion` y en el historial.
- **Un hallazgo por archivo.** Si se repite en varios endpoints con la misma causa raíz, se documenta en un solo hallazgo con todos los endpoints afectados.
- **Datos sensibles:** tokens, credenciales y PII se enmascaran antes de escribirlos (CLAUDE.md §9). Nunca se guardan respuestas completas con datos reales.

## Ciclo de vida

| Estado | Cuándo |
| --- | --- |
| Abierto | Hallazgo confirmado y reportado |
| En remediación | El equipo responsable confirmó que trabaja en la corrección |
| Cerrado | Se volvió a ejecutar la PoC y el fallo ya no se reproduce |
| Reabierto | Un hallazgo cerrado vuelve a reproducirse |

En cada cambio de estado:
1. Actualiza `estado` (y `fecha_cierre` si se cierra) en el encabezado del archivo.
2. Añade una fila a la tabla **Historial de estado**.
3. Actualiza la tabla del proyecto en `.claude/memory/<proyecto>.md`.

Antes de marcar un hallazgo como Reabierto, confirma que no fue remediado y vuelto a introducir por otra causa; en ese caso, abre un ID nuevo y referencia el anterior.
