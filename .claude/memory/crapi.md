## crAPI (localhost:8888) — Última evaluación: 2026-12-22

Objetivo de laboratorio local (OWASP crAPI). Insumo: OpenAPI "OWASP crAPI API" (40 endpoints, microservicios identity/community/workshop, auth JWT Bearer). Alcance por entrada: `entrada/proyecto-de-prueba-1797958724485-0d8a00/scope.md`. Entregable e evidencia en `findings/crapi/`.

### Hallazgos abiertos
| ID | Hallazgo | Severidad | Estado |
| --- | --- | --- | --- |
| CRAPI-01 | Firma JWT no verificada → ATO total (incl. ADMIN); acepta alg:none y firma alterada | Crítica | Abierto |
| CRAPI-02 | BOLA en GET /workshop/api/shop/orders/{id} (PII + datos de pago) | Alta | Abierto |
| CRAPI-03 | BFLA en GET /workshop/api/management/users/all | Alta | Abierto |
| CRAPI-04 | BFLA en DELETE /identity/api/v2/admin/videos/{id} | Alta | Abierto |
| CRAPI-05 | Inyección NoSQL en POST /community/api/v2/coupon/validate-coupon ($ne/$gt) | Alta | Abierto |
| CRAPI-06 | SSRF en POST /workshop/api/merchant/contact_mechanic (campo mechanic_api) | Media | Abierto |
| CRAPI-07 | Sin rate limiting en POST /identity/api/auth/login | Media | Abierto |
| CRAPI-08 | receive_report público + errores 500 verbosos | Media | Abierto |
| CRAPI-09 | Cabeceras de seguridad ausentes en frontend estático (API sí las tiene) | Baja | Abierto |
| CRAPI-10 | JWT de vigencia ~7 días | Baja | Abierto |

### Hallazgos cerrados / remediados
| ID | Hallazgo | Fecha de cierre |
| --- | --- | --- |
| | | |

### Contexto acumulado (no repetir en cada sesión)
- Usuarios semilla de crAPI: adam007@example.com, pogba006@example.com, robot001@example.com, test@example.com, admin@example.com (ROLE_ADMIN, id 5). IDs de usuario secuenciales.
- Cupón conocido: TRAC075 (importe 75). Mecánicos: TRAC_JHN, TRAC_JME.
- El hook scope_guard.py exige el objetivo en `scope-targets` + ventana vigente + referencia de autorización; sin ello bloquea curl/WebFetch.
- No hay LibreOffice ni pandoc en el entorno: no se puede renderizar/convertir .docx a PDF para revisión visual; sí hay Node+npm (docx-js, instalar en scratchpad) y Python (requests, pyjwt).

### Próxima sesión debería
- Verificar primero remediación de CRAPI-01 (rechazo de alg:none/firma inválida, rotación de claves) antes de reabrir el resto como activos.
