# Alcance de la entrada <id>

<!--
Plantilla del alcance por entrada. El sitio web la escribe como entrada/<id>/scope.md
al registrar una entrada. El hook .claude/hooks/scope_guard.py solo la tiene en cuenta
si cumple las tres condiciones siguientes (si falta una, el alcance no está vigente y
todas las peticiones de red a sus objetivos se deniegan):
  1. El bloque scope-targets tiene al menos un objetivo, uno por línea:
       api-staging.miempresa.com    host exacto
       *.staging.miempresa.com      subdominios (no incluye el dominio base)
       localhost:8888               host y puerto concretos
       10.20.0.0/24                 IP o rango CIDR
     Las líneas con # son comentarios.
  2. Hoy está entre "Fecha de inicio" y "Fecha de fin" (formato AAAA-MM-DD, inclusivas).
  3. "Documento/ticket de autorización" tiene una referencia real (no vacía ni <…>).
Este archivo (scope/plantilla-entrada.md) no lo lee el hook.
-->

## Objetivos autorizados
- <host, URL base o rango, con una breve descripción>

```scope-targets
<host[:puerto]>
```

## Entornos permitidos
- [ ] Desarrollo
- [ ] Staging / QA
- [ ] Producción (requiere autorización explícita adicional por cada evaluación)

## Exclusiones explícitas
- Sistemas de terceros no controlados por la compañía.
- Ingeniería social y seguridad física.
- Pruebas de denegación de servicio (DoS/DDoS) y fuzzing agresivo de alto volumen.

## Ventana de tiempo autorizada
- Fecha de inicio: AAAA-MM-DD
- Fecha de fin: AAAA-MM-DD
- Horario permitido (si aplica):

## Autorización
- Documento/ticket de autorización: <referencia>
- Responsable que autoriza: <nombre o rol>
- Fecha de aprobación: AAAA-MM-DD

## Contacto de escalamiento
- Ante un hallazgo crítico, notificar a: <nombre o rol>
