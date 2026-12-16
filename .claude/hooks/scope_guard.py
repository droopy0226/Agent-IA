#!/usr/bin/env python3
"""Hook PreToolUse: bloquea peticiones de red a objetivos fuera de scope/scope.md.

Se ejecuta antes de cada llamada a Bash y WebFetch (también las de los subagentes).
Lee de scope/scope.md:
  - El bloque ```scope-targets``` con un objetivo por línea:
      host            api-staging.ejemplo.com
      comodín         *.staging.ejemplo.com   (solo subdominios, no el dominio base)
      host:puerto     localhost:3000          (solo ese puerto)
      IP o CIDR       10.20.0.0/24
  - "Fecha de inicio: AAAA-MM-DD" y "Fecha de fin: AAAA-MM-DD" (ventana inclusiva).

Decisiones:
  - deny: el objetivo no está en scope.md, no hay objetivos definidos o la fecha
          actual está fuera de la ventana.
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
# Intérpretes: solo se revisan si el comando contiene una URL o un host:puerto.
INTERPRETERS = {"python", "python3", "node", "npx", "ruby", "perl", "php"}
# Envoltorios que preceden al comando real.
WRAPPERS = {"sudo", "env", "time", "timeout", "exec", "nohup", "proxychains", "proxychains4"}
# Extensiones que indican un archivo local y no un dominio (hosts.txt, out.json...).
FILE_EXT_RE = re.compile(r"\.(txt|json|ya?ml|xml|csv|py|js|sh|md|log|html?|out|nmap|gnmap|lst|conf|cfg|ini|har|pem|key|crt)$", re.I)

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


def load_scope(path: Path):
    """Devuelve (objetivos, inicio, fin, error)."""
    if not path.is_file():
        return [], None, None, f"No existe {path}"
    text = path.read_text(encoding="utf-8")
    block = re.search(r"```scope-targets\s*\n(.*?)```", text, re.S)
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
                return [], None, None, f"Fecha de {key} inválida en scope.md"
    return targets, dates.get("inicio"), dates.get("fin"), None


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


def bash_targets(command: str):
    """Devuelve (usa_red, objetivos) para un comando Bash.

    Solo se analizan subcomandos que empiezan por una herramienta de red o un
    intérprete, para no bloquear git, grep, echo, etc. que mencionen una URL.
    """
    uses_net, targets = False, set()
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
        is_net, is_interp = tool in NET_TOOLS, tool in INTERPRETERS
        if not (is_net or is_interp):
            continue
        for tok in tokens[1:]:
            urls = URL_RE.findall(tok)
            if urls:  # incluye URLs dentro de código (python3 -c "...")
                targets.update(urls)
                uses_net = True
                continue
            if tok.startswith("-") or FILE_EXT_RE.search(tok) or os.path.exists(tok):
                continue
            if is_net and looks_like_host(tok):
                targets.add(tok)
            elif is_interp and HOSTPORT_RE.match(tok) and looks_like_host(tok):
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
    scope, start, end, err = load_scope(project / "scope" / "scope.md")
    if err:
        decide("deny", f"Control de alcance: {err}.")
    if not scope:
        decide("deny", "Control de alcance: scope/scope.md no define objetivos en el "
                       "bloque ```scope-targets```. Completa el alcance antes de probar.")
    today = datetime.date.today()
    if not start or not end:
        decide("deny", "Control de alcance: falta la ventana de tiempo (Fecha de inicio / "
                       "Fecha de fin) en scope/scope.md.")
    if not start <= today <= end:
        decide("deny", f"Control de alcance: hoy ({today}) está fuera de la ventana "
                       f"autorizada {start} – {end}.")
    if not targets:
        decide("ask", "Control de alcance: el comando usa una herramienta de red pero no "
                      "se pudo identificar el objetivo. Confirma que está en scope/scope.md.")
    denied = []
    for t in sorted(targets):
        host, port = split_target(t)
        if not host or not target_allowed(host, port, scope):
            denied.append(f"{host or t}{':' + str(port) if port else ''}")
    if denied:
        decide("deny", "Control de alcance: fuera de scope/scope.md → " + ", ".join(denied))


if __name__ == "__main__":
    main()
