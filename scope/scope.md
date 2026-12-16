# Alcance de Pruebas de Seguridad

## Objetivos autorizados
<!-- Lista explícita de dominios, subdominos, IPs o rangos autorizados -->
- Ejemplo: `api-staging.miempresa.com`
- Ejemplo: `10.20.0.0/24` (entorno de staging interno)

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
```

## Entornos permitidos
- [ ] Desarrollo
- [ ] Staging / QA
- [ ] Producción (requiere autorización explícita adicional por cada evaluación)

## Exclusiones explícitas
- Sistemas de terceros no controlados por la compañía.
- Ingeniería social y seguridad física.
- Cualquier entorno de producción con datos reales de clientes, salvo autorización puntual documentada aquí.
- Pruebas de denegación de servicio (DoS/DDoS), salvo autorización puntual documentada aquí.

## Ventana de tiempo autorizada
- Fecha de inicio: <AAAA-MM-DD>
- Fecha de fin: <AAAA-MM-DD>
- Horario permitido (si aplica): <ej. fuera de horario laboral, 22:00–06:00 COT>

## Autorización
- Documento/ticket de autorización: <enlace o referencia>
- Responsable que autoriza: <nombre / rol>
- Fecha de aprobación: <AAAA-MM-DD>

## Contacto de escalamiento
- Ante un hallazgo crítico, notificar a: <nombre / canal / correo>
