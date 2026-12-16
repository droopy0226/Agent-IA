# Alcance de Pruebas de Seguridad

## Objetivos autorizados
<!-- Lista explícita de dominios, subdominos, IPs o rangos autorizados -->
- `certificaciones.interrapidisimo.com` (host exacto)
- Alcance de aplicación: `https://certificaciones.interrapidisimo.com/CertificacionesLaborales/`

<!--
Lista que lee el hook .claude/hooks/scope_guard.py: un objetivo por línea.
  api-staging.miempresa.com    host exacto
  *.staging.miempresa.com      subdominios (no incluye el dominio base)
  localhost:3000               host y puerto concretos
  10.20.0.0/24                 IP o rango CIDR
Si el bloque está vacío o la fecha actual está fuera de la ventana de tiempo,
el hook bloquea curl, httpx, nmap, WebFetch, etc. Las líneas con # son comentarios.
-->
```scope-targets
certificaciones.interrapidisimo.com
```

## Entornos permitidos
- [ ] Desarrollo
- [ ] Staging / QA
- [x] Producción (requiere autorización explícita adicional por cada evaluación)

## Exclusiones explícitas
- Sistemas de terceros no controlados por la compañía.
- Ingeniería social y seguridad física.
- Cualquier entorno de producción con datos reales de clientes, salvo autorización puntual documentada aquí.
- Pruebas de denegación de servicio (DoS/DDoS), salvo autorización puntual documentada aquí.
- Fuzzing agresivo de alto volumen (no autorizado en esta ventana).

## Ventana de tiempo autorizada
- Fecha de inicio: 2026-12-16
- Fecha de fin: 2026-12-16
- Horario permitido (si aplica): Horario normal (laboral)

## Autorización
- Documento/ticket de autorización: Caso 2026-12345
- Responsable que autoriza: Juan Carlos Cerquera
- Fecha de aprobación: 2026-12-15

## Contacto de escalamiento
- Ante un hallazgo crítico, notificar a: Juan Carlos Cerquera (responsable autorizante del Caso 2026-12345)
