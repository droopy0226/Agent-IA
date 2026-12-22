#!/usr/bin/env python3
"""Hook PreToolUse: bloquea peticiones de red a objetivos fuera del alcance autorizado.

Se ejecuta antes de cada llamada a Bash y WebFetch (también las de los subagentes).
Archivos de alcance que lee:
  - scope/scope.md           alcance global (opcional si hay alcances por entrada)
  - entrada/<id>/scope.md    alcance de cada entrada, generado por el sitio web
Cada archivo es independiente y solo cuenta si está VIGENTE: tiene objetivos,
la fecha de hoy está dentro de su ventana y tiene referencia de autorización.
Un objetivo se permite si figura en al menos un archivo vigente.

De cada archivo se lee:
  - El bloque ```scope-targets``` con un objetivo por línea:
      host            api-staging.ejemplo.com
      comodín         *.staging.ejemplo.com   (solo subdominios, no el dominio base)
      host:puerto     localhost:3000          (solo ese puerto)
      IP o CIDR       10.20.0.0/24
  - "Fecha de inicio: AAAA-MM-DD" y "Fecha de fin: AAAA-MM-DD" (ventana inclusiva).
  - "Documento/ticket de autorización: <referencia>" (obligatorio, no vacío).

Decisiones:
  - deny: no hay ningún archivo de alcance vigente, o el objetivo no figura en
          ninguno de los vigentes.
  - ask:  se invoca una herramienta de red pero no se pudo identificar el objetivo.
  - nada: objetivo autorizado o comando sin actividad de red; se aplican los
          permisos normales de settings.json.

No sustituye a la autorización formal: solo evita que el agente toque por error
un objetivo que no figura en el alcance.
"""
import datetime
import ipaddress
import json
import os
import re
import shlex
import sys
from pathlib import Path
from urllib.parse import urlsplit

# Herramientas que generan tráfico de red hacia el objetivo.
NET_TOOLS = {
    "curl", "wget", "httpx", "ffuf", "sqlmap", "nuclei", "nmap", "nc", "ncat",
    "netcat", "newman", "nikto", "gobuster", "feroxbuster", "dirb", "wfuzz",
    "masscan", "whatweb", "katana", "testssl", "testssl.sh", "sslscan", "http",
    "https", "grpcurl", "websocat", "telnet", "openssl",
}
# Intérpretes: se revisan si el comando contiene una URL, un host:puerto o un
# dominio/IP suelto como argumento (python3 scan.py --target ejemplo.com).
INTERPRETERS = {"python", "python3", "node", "npx", "ruby", "perl", "php"}
# Opciones de intérprete cuyo argumento siguiente es un módulo, no un host
# (python3 -m http.server, perl -MIO::Socket...).
INTERP_MODULE_FLAGS = {"-m", "-M", "-r", "--require"}
# Shells y eval: el script que reciben se analiza de nuevo como un comando.
SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
MAX_DEPTH = 5
# Envoltorios que preceden al comando real.
WRAPPERS = {"sudo", "env", "time", "timeout", "exec", "nohup", "proxychains", "proxychains4"}
# Extensiones que indican un archivo local y no un dominio (hosts.txt, out.json...).
FILE_EXT_RE = re.compile(r"\.(txt|json|ya?ml|xml|csv|py|js|sh|md|log|html?|out|nmap|gnmap|lst|conf|cfg|ini|har|pem|key|crt|ts|tsx|jsx|mjs|cjs|rb|pl|php|ipynb|toml|sql|env|zip|gz|tar|pcap)$", re.I)

URL_RE = re.compile(r"\b(?:https?|wss?|ftp)://[^\s'\"<>`|;)]+", re.I)
HOSTPORT_RE = re.compile(r"^\[?([A-Za-z0-9.\-:]+?)\]?:(\d{1,5})$")
HOST_RE = re.compile(r"^(?=.{1,253}$)(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z]{2,63}$")


def decide(decision: str, reason: str) -> None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))
    sys.exit(0)


AUTH_RE = re.compile(r"Documento/ticket de autorizaci[oó]n:[ \t]*([^\n]*)", re.I)
PLACEHOLDER_RE = re.compile(r"^(<.*>|_+|-+|n/?a|pendiente|tbd)?$", re.I)


def load_scope(path: Path):
    """Devuelve (objetivos, inicio, fin, autorizacion, error)."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [], None, None, None, f"no se pudo leer ({exc.__class__.__name__})"
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # ignora los comentarios HTML
    block = re.search(r"```scope-targets[ \t]*\n(.*?)```", text, re.S)
    targets = []
    if block:
        for line in block.group(1).splitlines():
            line = line.split("#", 1)[0].strip().lower()
            if line:
                targets.append(line)
    dates = {}
    for key in ("inicio", "fin"):
        m = re.search(rf"Fecha de {key}:\s*(\d{{4}}-\d{{2}}-\d{{2}})", text)
        if m:
            try:
                dates[key] = datetime.date.fromisoformat(m.group(1))
            except ValueError:
                return [], None, None, None, f"Fecha de {key} inválida"
    m = AUTH_RE.search(text)
    auth = m.group(1).strip() if m else ""
    if PLACEHOLDER_RE.match(auth):
        auth = ""
    return targets, dates.get("inicio"), dates.get("fin"), auth, None


def scope_files(project: Path):
    """scope/scope.md y entrada/*/scope.md que existan, en orden estable."""
    files = []
    global_scope = project / "scope" / "scope.md"
    if global_scope.is_file():
        files.append(global_scope)
    entradas = project / "entrada"
    if entradas.is_dir():
        files.extend(sorted(p for p in entradas.glob("*/scope.md") if p.is_file()))
    return files


def active_scope(project: Path, today: datetime.date):
    """Devuelve (objetivos de los alcances vigentes, vigentes, motivos de los no vigentes)."""
    targets, active, rejected = [], [], []
    for path in scope_files(project):
        rel = path.relative_to(project).as_posix()
        entries, start, end, auth, err = load_scope(path)
        if err:
            reason = err
        elif not entries:
            reason = "sin objetivos en ```scope-targets```"
        elif not start or not end:
            reason = "sin Fecha de inicio / Fecha de fin"
        elif not start <= today <= end:
            reason = f"ventana {start} – {end} no vigente"
        elif not auth:
            reason = "sin Documento/ticket de autorización"
        else:
            targets.extend(entries)
            active.append(rel)
            continue
        rejected.append(f"{rel} ({reason})")
    return targets, active, rejected


def split_target(target: str):
    """'Host:puerto' o URL -> (host, puerto|None)."""
    if "://" in target:
        parts = urlsplit(target)
        try:
            port = parts.port
        except ValueError:
            port = None
        return (parts.hostname or "").lower(), port
    m = HOSTPORT_RE.match(target)
    if m:
        return m.group(1).lower(), int(m.group(2))
    return target.strip("[]").lower(), None


def target_allowed(host: str, port, scope: list) -> bool:
    for entry in scope:
        e_host, e_port = split_target(entry)
        if e_port is not None and port is not None and e_port != port:
            continue
        if e_port is not None and port is None:
            continue  # el alcance limita el puerto y no sabemos cuál se usa
        try:
            net = ipaddress.ip_network(e_host, strict=False)
            if ipaddress.ip_address(host) in net:
                return True
            continue
        except ValueError:
            pass
        if e_host.startswith("*."):
            if host.endswith(e_host[1:]):
                return True
        elif host == e_host:
            return True
    return False


def looks_like_host(token: str) -> bool:
    if HOSTPORT_RE.match(token) or HOST_RE.match(token) or token == "localhost":
        return True
    try:
        ipaddress.ip_network(token, strict=False)
        return True
    except ValueError:
        return False


def segments(command: str):
    """Divide el comando en subcomandos (|, ;, &&, ||) respetando las comillas."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    current = []
    try:
        for tok in lexer:
            if tok and set(tok) <= set(";&|"):
                if current:
                    yield current
                current = []
            else:
                current.append(tok)
    except ValueError:  # comillas sin cerrar: análisis aproximado
        current = command.split()
    if current:
        yield current


def nested_script(tool: str, args: list):
    """Script que ejecutará un shell (bash -c "…", sh -lc "…") o eval; None si no hay."""
    if tool == "eval":
        return " ".join(args) or None
    for i, arg in enumerate(args):
        if arg.startswith("-") and not arg.startswith("--") and "c" in arg[1:]:
            return args[i + 1] if i + 1 < len(args) else None
        if not arg.startswith("-"):
            return None  # bash script.sh: el contenido del archivo no se analiza
    return None


def bash_targets(command: str, depth: int = 0):
    """Devuelve (usa_red, objetivos) para un comando Bash.

    Solo se analizan subcomandos que empiezan por una herramienta de red o un
    intérprete, para no bloquear git, grep, echo, etc. que mencionen una URL.
    Los scripts pasados a bash -c / sh -c / eval se analizan de forma recursiva.
    """
    uses_net, targets = False, set()
    if depth > MAX_DEPTH:
        return True, set()  # anidamiento sospechoso: se trata como red sin objetivo → ask
    for tokens in segments(command):
        while tokens and ("=" in tokens[0] and not tokens[0].startswith("-")
                          or os.path.basename(tokens[0]) in WRAPPERS):
            tokens = tokens[1:]  # VAR=x, sudo, timeout...
            while tokens and tokens[0].startswith("-"):
                tokens = tokens[1:]  # opciones del envoltorio
            if tokens and tokens[0].isdigit():
                tokens = tokens[1:]  # timeout 10 curl ...
        if not tokens:
            continue
        tool = os.path.basename(tokens[0])
        if tool in SHELLS or tool == "eval":
            script = nested_script(tool, tokens[1:])
            if script:
                sub_net, sub_targets = bash_targets(script, depth + 1)
                uses_net = uses_net or sub_net
                targets |= sub_targets
            continue
        is_net, is_interp = tool in NET_TOOLS, tool in INTERPRETERS
        if not (is_net or is_interp):
            continue
        skip_next = False
        script_seen = not is_interp  # en un intérprete, el 1.er posicional es script/paquete
        for tok in tokens[1:]:
            if skip_next:
                skip_next = False
                continue
            if is_interp and tok in INTERP_MODULE_FLAGS:
                skip_next = True  # python3 -m http.server: módulo, no dominio
                continue
            urls = URL_RE.findall(tok)
            if urls:  # incluye URLs dentro de código (python3 -c "...")
                targets.update(urls)
                uses_net = True
                continue
            if tok.startswith("-"):
                continue
            if not script_seen:
                script_seen = True  # python3 poc.py / node app.ts / npx paquete
                continue
            if FILE_EXT_RE.search(tok) or os.path.exists(tok):
                continue
            if looks_like_host(tok):
                targets.add(tok)
                uses_net = True
        uses_net = uses_net or is_net
    return uses_net, targets


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    tool = data.get("tool_name")
    tool_input = data.get("tool_input") or {}
    if tool == "WebFetch":
        uses_net, targets = True, {tool_input.get("url", "")}
    elif tool == "Bash":
        uses_net, targets = bash_targets(tool_input.get("command", ""))
    else:
        return
    if not uses_net:
        return

    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".")
    today = datetime.date.today()
    scope, active, rejected = active_scope(project, today)
    if not active:
        detail = "; ".join(rejected) if rejected else "no existe scope/scope.md ni entrada/*/scope.md"
        decide("deny", f"Control de alcance: no hay ningún alcance vigente hoy ({today}): "
                       f"{detail}. Completa o renueva el alcance antes de probar.")
    if not targets:
        decide("ask", "Control de alcance: el comando usa una herramienta de red pero no "
                      "se pudo identificar el objetivo. Confirma que está en un alcance "
                      "vigente (" + ", ".join(active) + ").")
    denied = []
    for t in sorted(targets):
        host, port = split_target(t)
        if not host or not target_allowed(host, port, scope):
            denied.append(f"{host or t}{':' + str(port) if port else ''}")
    if denied:
        decide("deny", "Control de alcance: fuera de los alcances vigentes ("
                       + ", ".join(active) + ") → " + ", ".join(denied))

if __name__ == "__main__":
    main()
