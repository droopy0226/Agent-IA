# Conecta — Agente de Pentesting con Claude Code

Agente de Claude Code para la evaluación continua de seguridad de las APIs, microservicios y aplicaciones web desarrollados en la compañía. Cubre pruebas sobre APIs REST, GraphQL y aplicaciones web, alineadas con marcos reconocidos de la industria (PTES, OWASP, ASVS, NIST SP 800-115).

## Antes de usarlo

**No ejecutes ninguna prueba activa sin un alcance vigente**: `entrada/<id>/scope.md` (lo genera el sitio web para cada entrada) o, en su defecto, `scope/scope.md`, con el alcance real autorizado (dominios/IPs, entorno, ventana de tiempo, autorización formal). El agente está instruido para detenerse y pedir el alcance si está vacío, vencido o incompleto — ver `AGENTS.md`, sección 7.

## Estructura del proyecto

```
conecta/
├── AGENTS.md                  # Contexto, marcos, severidad, reglas de operación (fuente de verdad)
├── scope/
│   ├── scope.md               # Alcance global; el bloque `scope-targets` lo aplica el hook
│   └── plantilla-entrada.md   # Formato de entrada/<id>/scope.md (lo escribe el sitio web)
├── entrada/<id>/              # Insumos de cada evaluación: contexto.json, especificación, scope.md
├── findings/                  # Hallazgos generados, por proyecto evaluado
│   ├── README.md              # Convención de nombres, IDs y ciclo de vida
│   ├── _plantilla.md          # Plantilla de hallazgo (formato AGENTS.md §5)
│   └── <proyecto>/<AAAA-MM-DD>-<ID>.md
└── .claude/
    ├── settings.json          # Permisos (deny/ask) y registro del hook de alcance
    ├── hooks/scope_guard.py   # Bloquea peticiones de red fuera de los alcances vigentes
    ├── rules/reglas.md        # Configuración YAML complementaria (comandos, no duplica AGENTS.md)
    ├── memory/MEMORY.md        # Índice de proyectos evaluados y su estado entre sesiones
    ├── agents/                 # Subagentes especializados
    │   ├── subagente_api_rest.md   → subagente-api-rest
    │   ├── subagente_graphql.md    → subagente-graphql
    │   └── subagente_web.md        → subagente-web
    └── skills/                 # Metodologías de prueba, un nivel, agrupadas por prefijo
        ├── orquestador-pentest/ # Coordina los subagentes (SKILL.md, catalogo-pruebas.md, brief-subagente.md)
        ├── api-*/SKILL.md      # REST — OWASP API Top 10:2023, reconocimiento, fuzzing (15)
        ├── gql-*/SKILL.md      # GraphQL — reconocimiento y pentesting (10)
        └── web-*/SKILL.md      # Web — categorías WSTG: recon, config, ident, authn, authz,
                                #   sesion, cripto, logica, cliente, errores (89)
```

## Cómo usarlo

1. **Define el alcance.** Al registrar una entrada, el sitio web escribe `entrada/<id>/scope.md` con el formato de `scope/plantilla-entrada.md`. Para evaluaciones que no parten de una entrada, completa `scope/scope.md`. En ambos casos debe haber objetivos en el bloque `scope-targets`, una ventana de tiempo que incluya hoy y una referencia de autorización; si no hay ningún alcance vigente, el hook bloquea toda petición de red.
2. **Abre Claude Code en la raíz del proyecto.** `AGENTS.md` se carga automáticamente como contexto (y, a través de él, `.claude/memory/MEMORY.md`).
3. **Evaluación completa: usa el orquestador.** En una sesión normal de Claude Code, ejecuta `/orquestador-pentest <id-de-entrada | slug-del-proyecto>`. Valida el alcance, genera una matriz de pruebas recomendadas (`T-NN`) a partir de la especificación, la divide en paquetes y olas según `catalogo-pruebas.md`, te la presenta para que la apruebes, lanza los subagentes en paralelo, consolida y deduplica los hallazgos (asigna los IDs) y actualiza la memoria del proyecto. Con `--reverificar` solo vuelve a probar los hallazgos abiertos.

   Para una prueba puntual (un endpoint o un control), **delega directamente al subagente correspondiente**:
   - `subagente-api-rest` — APIs REST (BOLA, BFLA, autenticación, consumo de recursos).
   - `subagente-graphql` — servicios GraphQL (introspección, profundidad de consultas, autorización en resolvers).
   - `subagente-web` — aplicaciones web (sesiones, cabeceras, flujos de autenticación).

   Puedes invocarlos explícitamente ("usa el subagente-api-rest para revisar este endpoint") o dejar que Claude Code lo haga automáticamente según tu pedido. Verifica que aparezcan con `/agents`.
4. **Los skills se activan según el contexto de la prueba** (reconocimiento, autenticación, criptografía débil, configuración, etc.) — no necesitas invocarlos manualmente en la mayoría de los casos.
5. **Documenta cada hallazgo** copiando `findings/_plantilla.md` a `findings/<proyecto>/<AAAA-MM-DD>-<ID>.md` (ver `findings/README.md`).
6. **Actualiza `.claude/memory/<proyecto>.md`** al cerrar la sesión, para que la próxima evaluación de ese mismo proyecto parta de donde quedó esta.

## Marcos de referencia

- PTES (Penetration Testing Execution Standard)
- OWASP API Security Top 10:2023
- OWASP Top 10:2025
- OWASP ASVS v5
- NIST SP 800-115

## Controles de seguridad del propio agente

- `.claude/settings.json` bloquea comandos destructivos y exige confirmación antes de usar herramientas de red (`curl`, `wget`, `httpx`, `ffuf`, `sqlmap`, `nuclei`, `nmap`, `nc`, `newman`) o los intérpretes `python3` y `node`.
- `.claude/hooks/scope_guard.py` revisa cada llamada a Bash y WebFetch, también las de los subagentes, y **deniega** las dirigidas a objetivos que no están en el bloque `scope-targets` de algún alcance vigente (`scope/scope.md` o `entrada/*/scope.md`, dentro de su ventana y con referencia de autorización). Un objetivo autorizado en una entrada queda permitido mientras ese alcance esté vigente, aunque se trabaje en otra entrada. Si no logra identificar el objetivo, pide confirmación. Es un control de apoyo: no sustituye la autorización formal ni detecta destinos construidos dinámicamente dentro de un script.
- `AGENTS.md` define límites operacionales explícitos: sin pruebas de denegación de servicio sin autorización, profundidad de explotación limitada a la PoC mínima, manejo obligatorio de datos sensibles encontrados durante las pruebas.

## Agregar un nuevo skill

1. Crea una carpeta **directamente** bajo `.claude/skills/<nombre-del-skill>/`. Claude Code solo descubre skills a un nivel de profundidad: carpetas anidadas como `.claude/skills/Pruebas_API/Pentesting/<skill>/` **no se cargan**.
2. El nombre de la carpeta lleva el prefijo de su categoría (`api-`, `gql-`, `web-<área>-`) y usa solo minúsculas, números y guiones (sin tildes, `ñ` ni espacios; máximo 64 caracteres).
3. Dentro, un archivo `SKILL.md` (nombre exacto, mayúsculas) con frontmatter cuyo `name` coincide con el nombre de la carpeta:
   ```yaml
   ---
   name: api-nombre-del-skill
   description: Cuándo debe activarse este skill (lo que decide Claude para invocarlo automáticamente).
   ---
   ```
4. El cuerpo del archivo son las instrucciones del skill en prosa.
5. Reinicia Claude Code y comprueba que el skill aparece en la lista de skills disponibles.
