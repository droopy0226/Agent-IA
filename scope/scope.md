# Alcance de Pruebas de Seguridad

## Objetivos autorizados
<!-- Lista explícita de dominios, subdominos, IPs o rangos autorizados -->
- Ejemplo: `api-staging.miempresa.com`
- Ejemplo: `10.20.0.0/24` (entorno de staging interno)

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
