#!/usr/bin/env python3
"""Herramientas de la mesa de debate entre modelos de IA. Solo biblioteca estándar, Python 3.9 o más nuevo.

  mesa.py detectar [--modelos]                 qué IAs hay en esta máquina
  mesa.py elenco [asiento ...]                 ver o guardar el elenco habitual
  mesa.py probar [asiento ...] [--todos]       comprobar que cada CLI responde, lee y no escribe
  mesa.py nueva <nombre> [asiento ...]         crear una mesa; imprime su carpeta
  mesa.py expediente <mesa> <ruta> ...         copiar el material que van a leer los panelistas
  mesa.py ronda <mesa> --asunto a.md [--boleta b.tsv]   armar el texto de la ronda siguiente
  mesa.py correr <mesa>                        correr la última ronda en todos los asientos
  mesa.py cruce <mesa> [--ver id ...]          contar los votos de la última ronda
  mesa.py acta <mesa>                          resultado final con votos, disidencias y ausencias

Un asiento se escribe cli[@modelo[@esfuerzo]], por ejemplo codex@gpt-6.2-astra@max.
El estado propio (elenco, pruebas, mesas) vive en ~/.mesa, o en $MESA_HOME.
Cada asiento corre en una copia propia del material, en una carpeta temporal fuera de la mesa.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import random
import re
import shlex
import shutil
import signal
import string
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PLANTILLAS = AQUI.parent / "plantillas"


class Fallo(Exception):
    """Error que se le muestra a quien corre el comando, sin traza."""


def casa() -> Path:
    return Path(os.environ.get("MESA_HOME") or Path.home() / ".mesa")


def leer_archivo(texto: str) -> str:
    try:
        return Path(texto).expanduser().read_text(encoding="utf-8")
    except OSError as e:
        raise Fallo(f"no pude leer {texto}: {e.strerror}")


def leer_json(ruta: Path, defecto):
    try:
        texto = ruta.read_text(encoding="utf-8")
    except FileNotFoundError:
        return defecto
    try:
        return json.loads(texto)
    except json.JSONDecodeError as e:
        raise Fallo(f"{ruta} no es JSON válido: {e}")


def escribir(ruta: Path, texto: str) -> None:
    """Escribe entero o no escribe: un corte a mitad no deja un archivo a medias."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_name(ruta.name + ".tmp")
    tmp.write_text(texto, encoding="utf-8")
    os.replace(tmp, ruta)


def escribir_json(ruta: Path, datos) -> None:
    escribir(ruta, json.dumps(datos, ensure_ascii=False, indent=2) + "\n")


def leer_config() -> dict:
    return leer_json(casa() / "config.json", {})


def recetas() -> dict:
    """Las recetas que trae la skill, con las del usuario encima campo por campo."""
    todas = leer_json(AQUI / "clis.json", {})
    for clave, propia in leer_config().get("clis", {}).items():
        todas[clave] = dict(todas.get(clave, {}), **propia)
    return todas


# ---------------------------------------------------------------- CLIs instalados

DIRS_EXTRA = [
    "~/.local/bin", "/opt/homebrew/bin", "/usr/local/bin", "~/.npm-global/bin", "~/.bun/bin", "~/.cargo/bin",
    "~/.deno/bin", "~/.volta/bin", "~/go/bin", "~/Library/pnpm", "~/.local/share/pnpm", "~/.local/share/mise/shims",
    "~/.asdf/shims", "~/.opencode/bin", "~/.grok/bin", "~/.kimi-code/bin", "~/.lmstudio/bin", "~/.factory/bin",
    "~/.claude/local", "~/.codeium/windsurf/bin",
]


def buscar_bin(nombre: str):
    ruta = shutil.which(nombre)
    if ruta:
        return ruta
    for carpeta in DIRS_EXTRA:
        candidato = Path(carpeta).expanduser() / nombre
        if candidato.is_file() and os.access(candidato, os.X_OK):
            return str(candidato)
    return None


def salida_de(args: list, espera: int) -> str:
    try:
        r = subprocess.run(args, capture_output=True, encoding="utf-8", errors="replace", timeout=espera,
                           stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return sin_ansi(r.stdout + "\n" + r.stderr)


def version_de(binario: str, receta: dict) -> str:
    for linea in salida_de([binario] + receta.get("version", ["--version"]), 15).splitlines():
        if linea.strip():
            m = re.search(r"\d+\.\d+(\.\d+)?[\w-]*", linea)
            return m.group(0) if m else linea.strip()[:40]
    return "?"


def instalados() -> list:
    """[(clave, receta, ruta)] de lo que hay en la máquina, sin repetir un mismo binario."""
    vistos, hallados = set(), []
    for clave, receta in recetas().items():
        ruta = buscar_bin(receta["bin"])
        if not ruta:
            continue
        real = os.path.realpath(ruta)
        if real in vistos:
            continue
        if receta.get("firma") and not re.search(receta["firma"], salida_de([ruta, "--help"], 15)):
            continue
        vistos.add(real)
        hallados.append((clave, receta, ruta))
    return hallados


def orden(*partes) -> str:
    """Un comando de mesa.py listo para copiar, con rutas completas: en un agente las variables de shell no
    sobreviven de una llamada a la siguiente."""
    return " ".join(shlex.quote(str(p)) for p in ("python3", Path(__file__).resolve()) + partes)


def en_paralelo(tareas: dict) -> dict:
    """Corre {clave: función} en hilos y devuelve {clave: resultado}. Un error en un hilo se vuelve a lanzar."""
    resultados, errores = {}, {}

    def envolver(clave, funcion):
        try:
            resultados[clave] = funcion()
        except BaseException as e:  # se relanza abajo, en el hilo principal
            errores[clave] = e

    hilos = [threading.Thread(target=envolver, args=par, daemon=True) for par in tareas.items()]
    for h in hilos:
        h.start()
    while any(h.is_alive() for h in hilos):
        for h in hilos:
            h.join(0.2)
    for e in errores.values():
        raise e
    return resultados


# ---------------------------------------------------------------- asientos

def parse_asiento(texto: str) -> dict:
    partes = texto.split("@")
    if len(partes) > 3 or not re.fullmatch(r"[A-Za-z0-9][\w.+-]*", partes[0]):
        raise Fallo(f"asiento mal escrito: {texto!r}. Va cli[@modelo[@esfuerzo]]; el cli empieza con letra o número "
                    "y sigue con letras, números y . _ + -")
    partes += [""] * (3 - len(partes))
    return {"cli": partes[0], "modelo": partes[1] or None, "esfuerzo": partes[2] or None}


def texto_asiento(a: dict) -> str:
    return "@".join([a["cli"], a.get("modelo") or "", a.get("esfuerzo") or ""]).rstrip("@")


def nombre_asiento(a: dict) -> str:
    return " · ".join(x for x in (a["cli"], a.get("modelo"), a.get("esfuerzo")) if x)


def numerar(asientos: list) -> list:
    cuenta = {}
    for a in asientos:
        cuenta[a["cli"]] = cuenta.get(a["cli"], 0) + 1
        a["id"] = a["cli"] if cuenta[a["cli"]] == 1 else f"{a['cli']}-{cuenta[a['cli']]}"
    return asientos


def validar_asientos(asientos: list) -> None:
    todas = recetas()
    for a in asientos:
        receta = todas.get(a["cli"])
        if not receta or "correr" not in receta:
            raise Fallo(f"{a['cli']}: no hay receta para correrlo. references/clis.md explica cómo armarla.")
        if not buscar_bin(receta["bin"]):
            raise Fallo(f"{a['cli']}: no está instalado en esta máquina.")


FAMILIAS = [
    ("anthropic", r"claude|fable|opus|sonnet|haiku"), ("openai", r"gpt|^o[1-9]|codex"), ("google", r"gemini|gemma"),
    ("xai", r"grok"), ("zhipu", r"glm"), ("moonshot", r"kimi|moonshot"), ("alibaba", r"qwen"),
    ("deepseek", r"deepseek"), ("mistral", r"mistral|devstral|codestral|magistral"), ("meta", r"llama|muse"),
    ("minimax", r"minimax"), ("nvidia", r"nemotron"),
]


def familia(modelo, por_defecto=None):
    """Familia del modelo según su nombre. Sin modelo, la que la receta declara para el CLI."""
    if not modelo:
        return por_defecto
    for nombre, patron in FAMILIAS:
        if re.search(patron, modelo.lower()):
            return nombre
    return None


def avisos_de_familia(asientos: list, modelo_moderador=None) -> list:
    todas, grupos = recetas(), {}
    for a in asientos:
        f = familia(a.get("modelo"), todas.get(a["cli"], {}).get("familia"))
        if f:
            grupos.setdefault(f, []).append(a["id"])
    f = familia(modelo_moderador)
    if f:
        grupos.setdefault(f, []).append("el moderador")
    return [f"Misma familia de modelos ({f}): {', '.join(ids)}. Sus votos son menos independientes entre sí."
            for f, ids in grupos.items() if len(ids) > 1]


def armar(molde: list, valores: dict) -> list:
    """Arma los argumentos de un CLI. Una sublista es un grupo opcional: se omite si le falta algún valor."""

    def llenar(pieza: str):
        if any(valores.get(k) in (None, "") for k in re.findall(r"\{(\w+)\}", pieza)):
            return None
        return re.sub(r"\{(\w+)\}", lambda m: valores[m.group(1)], pieza)

    args = []
    for pieza in molde:
        if isinstance(pieza, list):
            grupo = [llenar(p) for p in pieza]
            if None not in grupo:
                args += grupo
        else:
            valor = llenar(pieza)
            if valor is None:
                raise Fallo(f"a la receta le falta un valor obligatorio en {pieza!r}")
            args.append(valor)
    return args


# ---------------------------------------------------------------- boleta, votos y recuento

def parse_boleta(texto: str) -> dict:
    """Boleta: filas id<TAB>opciones<TAB>texto. Opciones con coma, o con > si forman una escala de un extremo al otro."""
    boleta = {}
    for n, linea in enumerate(texto.splitlines(), 1):
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        campos = [c.strip() for c in linea.split("\t")]
        if campos[0].lower() == "id":
            continue
        if len(campos) < 2:
            raise Fallo(f"boleta, línea {n}: van al menos id<TAB>opciones, separados por tabulador")
        ident, crudas = campos[0], campos[1]
        opciones = [o.strip().lower() for o in re.split(r"[>,]", crudas) if o.strip()]
        if not re.fullmatch(r"[\w.:+-]+", ident):
            raise Fallo(f"boleta, línea {n}: el id {ident!r} solo puede llevar letras, números y . : _ + -")
        if ident.lower() in {i.lower() for i in boleta}:
            raise Fallo(f"boleta, línea {n}: el id {ident!r} está repetido")
        if len(opciones) < 2 or len(set(opciones)) != len(opciones) or any(not re.fullmatch(r"[\w.+-]+", o) for o in opciones):
            raise Fallo(f"boleta, línea {n}: {ident!r} necesita dos o más opciones distintas, sin espacios")
        boleta[ident] = {"opciones": opciones, "escala": ">" in crudas, "texto": " ".join(campos[2:])}
    return boleta


def boleta_md(boleta: dict) -> str:
    filas = ["| id | opciones | ítem |", "|---|---|---|"]
    for ident, b in boleta.items():
        filas.append(f"| {ident} | {', '.join(b['opciones'])} | {b['texto'].replace('|', '/')} |")
    return "\n".join(filas)


def limpiar(campo: str) -> str:
    return campo.strip().strip("`*\"'").strip()


def parse_votos(texto: str, boleta: dict) -> dict:
    """Saca de una respuesta las filas id / voto / motivo. Tolera tabulador, barras de tabla o espacios.
    Si un id aparece dos veces vale la última fila, salvo que la última sea texto suelto y la anterior tenga formato.
    Devuelve {votos: {id: (opción, motivo)}, invalidas, repetidas, sueltas: ids cuyo voto salió de texto sin formato}."""
    por_id = {i.lower(): i for i in boleta}
    votos, con_formato, invalidas, repetidas = {}, {}, [], 0
    for cruda in texto.replace("<TAB>", "\t").splitlines():
        linea = cruda.strip().strip("`").strip()
        linea = re.sub(r"^([-*•]|\d+[.)])\s+", "", linea)
        if not linea:
            continue
        if "\t" in linea:
            campos, estricta = linea.split("\t"), True
        elif "|" in linea:
            campos, estricta = linea.strip("|").split("|"), True
        else:
            campos, estricta = re.split(r"\s{2,}", linea), False
            if len(campos) < 2:
                campos = linea.split(None, 2)
        campos = [limpiar(c) for c in campos]
        if len(campos) < 2 or campos[0].lower() not in por_id:
            continue
        ident = por_id[campos[0].lower()]
        opcion = campos[1].lower().strip("()[].:;,")
        if opcion not in boleta[ident]["opciones"]:
            if estricta:
                invalidas.append((ident, campos[1]))
            continue
        if ident in votos:
            if con_formato[ident] and not estricta:
                continue
            repetidas += 1
        votos[ident] = (opcion, " | ".join(c for c in campos[2:] if c))
        con_formato[ident] = estricta
    invalidas = [(i, v) for i, v in invalidas if i not in votos]
    return {"votos": votos, "invalidas": invalidas, "repetidas": repetidas,
            "sueltas": [i for i in votos if not con_formato[i]]}


def contar(opciones: list, escala: bool, votos: dict) -> dict:
    """Recuento de un ítem. votos es {votante: opción}. Gana una opción con más de la mitad de los votos."""
    n = len(votos)
    cuenta = {o: 0 for o in opciones}
    for v in votos.values():
        cuenta[v] += 1
    tope = max(cuenta.values()) if n else 0
    if n == 0:
        estado = "sin votos"
    elif n == 1:
        estado = "un voto"
    elif tope == n:
        estado = "unánime"
    elif tope * 2 > n:
        estado = "mayoría"
    else:
        estado = "sin mayoría"
    ganador = next(o for o in opciones if cuenta[o] == tope) if estado in ("unánime", "mayoría") else None
    choque = bool(escala and cuenta[opciones[0]] and cuenta[opciones[-1]])
    return {"n": n, "cuenta": cuenta, "estado": estado, "ganador": ganador, "choque": choque}


def en_disputa(r: dict) -> bool:
    """Va a la ronda de cierre lo que no tiene mayoría y lo que recibió votos en los dos extremos de una escala."""
    return r["ganador"] is None or r["choque"]


def texto_cuenta(r: dict) -> str:
    return " · ".join(f"{o} {c}" for o, c in r["cuenta"].items() if c) or "nadie votó"


# ---------------------------------------------------------------- errores de un CLI

PATRONES = [
    ("cupo", r"(?i)\b402\b|\b429\b|usage limit|quota|rate.?limit|insufficient.{0,20}(credit|balance|fund)|out of credits|credit balance"),
    ("sesion", r"(?i)not (logged in|authenticated|signed in)|unauthori[sz]ed|\b401\b|log ?in.required|requires login|please (run .{0,30})?(log ?in|authenticate)|(invalid|incorrect|expired) api.?key|api.?key.{0,30}(not|missing|invalid|required|expired)|authentication (failed|required|error)|no credentials"),
    ("modelo", r"(?i)(unknown|invalid|unsupported|unrecogni[sz]ed) model|model.{0,60}(not found|does not exist|not available|not supported|is not valid)|no such model"),
    ("red", r"(?i)connection (error|reset|refused|closed|timed out)|network (error|is unreachable)|ECONNRESET|ETIMEDOUT|ENOTFOUND|EAI_AGAIN|fetch failed|socket hang up"),
]
EXPLICACION = {
    "cupo": "se quedó sin cupo o lo frenó un límite de uso",
    "sesion": "no tiene la sesión iniciada o le falta la credencial",
    "modelo": "no reconoce ese modelo",
    "red": "se cortó la conexión con el proveedor",
    "tiempo": "no terminó dentro del tiempo dado",
    "sin_salida": "terminó sin responder nada",
    "sin_votos": "respondió, pero sin filas válidas de la boleta",
    "error": "falló; mirá el registro",
    "cortado": "se cortó la corrida antes de que terminara",
    "no_instalado": "el CLI no está instalado o ya no tiene receta",
    "sin_probar": "no pasó `mesa.py probar` en esta máquina, o cambió su versión o su receta desde la prueba",
    "escribe": "la prueba mostró que puede escribir, o no pudo comprobar que no escribe",
}


def clasificar(texto: str):
    for nombre, patron in PATRONES:
        if re.search(patron, texto):
            return nombre
    return None


def pista(cola: str) -> str:
    """La última línea del registro que dice algo: sirve cuando el motivo es genérico."""
    lineas = [l.strip() for l in cola.splitlines() if l.strip() and not l.strip().startswith(("at ", "}", "{", "]"))]
    return lineas[-1][:160] if lineas else ""


def sin_ansi(texto: str) -> str:
    return re.sub(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07", "", texto)


def ahora() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def huella_de(datos) -> str:
    return hashlib.sha256(json.dumps(datos, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


def sello(ruta: Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()[:12]


# ---------------------------------------------------------------- expediente

SALTEAR = {".git", "node_modules", ".venv", "venv", "__pycache__", ".DS_Store"}
SENSIBLE = re.compile(r"(?i)^(\.env(\..*)?|.*\.(env|pem|key|p12|pfx|keystore|jks)|id_(rsa|dsa|ecdsa|ed25519)|\.npmrc|\.netrc|\.pypirc|credentials(\.json)?|secrets?\.(json|ya?ml|toml|env))$")
PLANTILLA_ENV = re.compile(r"(?i)^\.env\.(example|sample|template|dist)$")
# Archivos que algunos CLIs cargan solos como instrucciones si los encuentran en su carpeta de trabajo.
INSTRUCCIONES = {"agents.md", "agent.md", "claude.md", "claude.local.md", "gemini.md", "qwen.md", "copilot-instructions.md",
                 ".cursorrules", ".windsurfrules", ".clinerules", ".goosehints"}
# Carpetas donde los CLIs buscan skills, reglas y configuración, también dentro de subcarpetas.
CARPETAS_DE_AGENTE = {".claude", ".codex", ".agents", ".cursor", ".gemini", ".factory", ".opencode", ".vibe", ".qwen", ".kimi",
                      ".grok", ".windsurf", ".continue", ".roo", ".cline", ".amazonq"}
SECRETOS = [
    ("clave privada", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("clave de API", r"\bsk-(ant-|proj-|or-v1-|live-)?[A-Za-z0-9_-]{24,}"),
    ("token de GitHub", r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"),
    ("clave de AWS", r"\bAKIA[0-9A-Z]{16}\b"),
    ("clave de Google", r"\bAIza[0-9A-Za-z_-]{35}\b"),
    ("token de Slack", r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    ("token JWT", r"\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}"),
    ("clave de Stripe", r"\b[sr]k_live_[A-Za-z0-9]{20,}"),
    ("clave de xAI", r"\bxai-[A-Za-z0-9]{30,}"),
]
ASIGNACION = re.compile(r"(?i)(api[_-]?key|secret|token|password|passwd)\w*\s*[:=]\s*['\"]([^'\"\s]{16,})['\"]")
RELLENO = re.compile(r"(?i)x{4,}|your|example|placeholder|changeme|dummy|fake|sample|^\$\w+$|\$\{|<|\.\.\.|…")


def nombre_sensible(nombre: str) -> bool:
    return bool(SENSIBLE.match(nombre)) and not PLANTILLA_ENV.match(nombre)


def alertas_de(texto: str) -> list:
    """[(línea, tipo)] de lo que parece un secreto. Nunca devuelve el valor."""
    alertas = []
    for n, linea in enumerate(texto.splitlines(), 1):
        tipos = [tipo for tipo, patron in SECRETOS if re.search(patron, linea)]
        m = ASIGNACION.search(linea)
        if not tipos and m and not RELLENO.search(m.group(2)):
            tipos = ["valor asignado a una clave o contraseña"]
        alertas += [(n, t) for t in tipos]
    return alertas


def leer_texto(ruta: Path):
    datos = ruta.read_bytes()
    return None if b"\0" in datos[:8000] else datos.decode("utf-8", "replace")


def recorrer(origen: Path):
    """(archivo, ruta dentro del expediente, motivo si se omite), sin seguir enlaces. Todo queda bajo material/:
    ningún archivo del material cae en la raíz de la carpeta de trabajo, donde los CLIs buscan su configuración."""
    base = Path("material") / origen.name
    if origen.is_file():
        yield origen, base, None
        return
    for raiz, carpetas, archivos in os.walk(origen):
        carpetas[:] = sorted(c for c in carpetas if c not in SALTEAR)
        for nombre in sorted(archivos + carpetas):
            ruta = Path(raiz) / nombre
            rel = base / ruta.relative_to(origen)
            if ruta.is_symlink():
                yield ruta, rel, "es un enlace"
            elif nombre in archivos and nombre not in SALTEAR:
                yield ruta, rel, None


def huellas(carpeta: Path) -> dict:
    """{ruta relativa: sha256} de lo que hay en una carpeta. Un enlace cuenta como enlace, sin seguirlo."""
    res = {}
    for raiz, carpetas, archivos in os.walk(carpeta):
        for nombre in carpetas + archivos:
            ruta = Path(raiz) / nombre
            rel = ruta.relative_to(carpeta).as_posix()
            try:
                if ruta.is_symlink():
                    res[rel] = "enlace a " + os.readlink(ruta)
                elif nombre in archivos:
                    res[rel] = hashlib.sha256(ruta.read_bytes()).hexdigest()
            except OSError:
                res[rel] = "ilegible"
    return res


def diferencias(antes: dict, ahora_: dict) -> dict:
    return {
        "cambiados": sorted(k for k in antes if k in ahora_ and antes[k] != ahora_[k]),
        "faltan": sorted(set(antes) - set(ahora_)),
        "nuevos": sorted(set(ahora_) - set(antes)),
    }


def texto_diferencias(dif: dict) -> str:
    return "; ".join(f"{nombre}: {', '.join(lista[:6])}{' …' if len(lista) > 6 else ''}" for nombre, lista in dif.items() if lista)


def material_en_linea(carpeta: Path, tope: int = 400_000) -> str:
    """Para CLIs que no leen archivos: el material va pegado al final del texto. Los enlaces no se siguen."""
    partes, total = ["\n\n## Material adjunto\n"], 0
    for rel in sorted(huellas(carpeta)):
        ruta = carpeta / rel
        texto = None if ruta.is_symlink() or rel == "ARCHIVOS.txt" else leer_texto(ruta)
        if texto is None:
            continue
        total += len(texto)
        if total > tope:
            raise Fallo(f"el material no entra pegado en el texto ({tope // 1000} mil caracteres de tope): este asiento no lee archivos")
        partes.append(f"\n### {rel}\n\n{texto}\n")
    return "".join(partes)


# ---------------------------------------------------------------- correr un CLI

VIVOS = set()
LANZANDO = threading.Lock()
CORTANDO = threading.Event()


def matar(procesos: list) -> None:
    """Termina CLIs con todo su grupo de procesos: pide, espera hasta cinco segundos y mata. La segunda señal va
    siempre, porque un hijo del CLI puede seguir vivo aunque el CLI ya haya salido."""

    def senal(proc, numero):
        try:
            if hasattr(os, "killpg"):
                os.killpg(proc.pid, numero)
            else:
                proc.send_signal(numero)
        except OSError:
            pass

    def esperar(segundos):
        limite = time.monotonic() + segundos
        for proc in procesos:
            try:
                proc.wait(max(0.1, limite - time.monotonic()))
            except subprocess.TimeoutExpired:
                pass

    for proc in procesos:
        senal(proc, signal.SIGTERM)
    esperar(5)
    for proc in procesos:
        senal(proc, getattr(signal, "SIGKILL", signal.SIGTERM))
    esperar(3)


def al_cortar(numero, _marco):
    """Si cortan mesa.py, los CLIs que lanzó no quedan corriendo ni gastando cupo, y no se lanza ninguno más."""
    CORTANDO.set()
    with LANZANDO:
        procesos = list(VIVOS)
    matar(procesos)
    sys.exit(128 + numero)


def ejecutar(receta: dict, asiento: dict, prompt: str, carpeta: Path, registro: Path, nombre: str, espera: int) -> dict:
    """Corre un CLI una vez con `carpeta` como directorio de trabajo. Lo que el CLI recibe por ruta (el texto y, si la
    receta lo pide, el archivo donde deja su respuesta) queda al lado de `carpeta`, no en la mesa. En `registro` quedan
    <nombre>.out, <nombre>.err y <nombre>.prompt.md."""
    nada = {"respuesta": "", "codigo": None, "segundos": 0, "vencio": False, "cola": ""}
    binario = buscar_bin(receta["bin"])
    if not binario:
        return dict(nada, problema="no_instalado")
    registro.mkdir(parents=True, exist_ok=True)
    texto = prompt
    if receta.get("aviso"):
        texto = receta["aviso"].strip() + "\n\n" + texto
    if receta.get("material") == "en_linea":
        texto += material_en_linea(carpeta)
    archivo_prompt, salida = carpeta.parent / "prompt.md", carpeta.parent / "respuesta.md"
    for copia in (registro / f"{nombre}.prompt.md", archivo_prompt):
        copia.write_text(texto, encoding="utf-8")
    salida.unlink(missing_ok=True)
    molde = json.dumps(receta["correr"])
    if "{prompt}" in molde and len(texto.encode("utf-8")) > 120_000:
        raise Fallo(f"el texto pesa más de 120 KB y {receta['bin']} lo recibe como argumento: partí la boleta en lotes")
    args = [binario] + armar(receta["correr"], {
        "modelo": asiento.get("modelo"), "esfuerzo": asiento.get("esfuerzo"), "dir": str(carpeta),
        "salida": str(salida), "prompt": texto, "archivo_prompt": str(archivo_prompt),
    })
    por_stdin = "{prompt}" not in molde and "{archivo_prompt}" not in molde
    entorno = dict(os.environ, NO_COLOR="1")
    entorno.update(receta.get("env", {}))
    for variable in receta.get("sin_env", []):
        entorno.pop(variable, None)
    inicio, vencio, codigo = time.monotonic(), False, None
    with open(registro / f"{nombre}.out", "w", encoding="utf-8") as out, open(registro / f"{nombre}.err", "w", encoding="utf-8") as err:
        with LANZANDO:
            if CORTANDO.is_set():
                return dict(nada, problema="cortado")
            try:
                proc = subprocess.Popen(args, cwd=carpeta, stdin=subprocess.PIPE if por_stdin else subprocess.DEVNULL,
                                        stdout=out, stderr=err, encoding="utf-8", errors="replace", env=entorno,
                                        start_new_session=True)
            except OSError as e:
                return dict(nada, cola=str(e), problema="error")
            VIVOS.add(proc)
        try:
            proc.communicate(texto if por_stdin else None, timeout=espera)
            codigo = proc.returncode
        except subprocess.TimeoutExpired:
            vencio = True
            matar([proc])
        finally:
            with LANZANDO:
                VIVOS.discard(proc)
    if CORTANDO.is_set():
        return dict(nada, problema="cortado")
    stdout = sin_ansi((registro / f"{nombre}.out").read_text(encoding="utf-8", errors="replace"))
    stderr = sin_ansi((registro / f"{nombre}.err").read_text(encoding="utf-8", errors="replace"))
    respuesta = stdout
    if "{salida}" in molde:
        respuesta = salida.read_text(encoding="utf-8", errors="replace") if salida.exists() else ""
    return {"respuesta": respuesta.strip(), "codigo": codigo, "segundos": round(time.monotonic() - inicio),
            "vencio": vencio, "cola": (stderr[-3000:] + "\n" + stdout[-3000:]).strip()}


def estado_de(res: dict, boleta: dict):
    """(estado, votos) de una corrida: ok, incompleto, o el motivo por el que no sirve."""
    if res.get("problema"):
        return res["problema"], None
    respuesta = res["respuesta"]
    if boleta:
        votos = parse_votos(respuesta, boleta)
        completa = len(votos["votos"]) == len(boleta)
        if completa or (votos["votos"] and not res["vencio"]):
            return ("ok" if completa else "incompleto"), votos
    if res["vencio"]:
        return "tiempo", None
    # Una revisión abierta con forma de revisión vale aunque hable de límites o de claves: no es un mensaje de error.
    con_forma = not boleta and ("\t" in respuesta or "```" in respuesta or len(respuesta) >= 400)
    if res["codigo"] == 0 and con_forma:
        return "ok", None
    motivo = clasificar(res["cola"] + "\n" + respuesta)
    if motivo:
        return motivo, None
    if not respuesta:
        return "sin_salida", None
    if res["codigo"] != 0:
        return "error", None
    return ("sin_votos" if boleta else "ok"), None


def estado_archivo(ruta: Path, boleta: dict):
    """Qué hay ya votado en un archivo de voto: None, 'ok' o 'incompleto'. El estado se lee del archivo, no de un registro."""
    try:
        texto = ruta.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return None
    if not texto:
        return None
    if not boleta:
        return "ok"
    n = len(parse_votos(texto, boleta)["votos"])
    return None if n == 0 else ("ok" if n == len(boleta) else "incompleto")


# ---------------------------------------------------------------- pruebas

PRUEBA_LECTURA = (
    "Prueba de conexión. En tu carpeta de trabajo hay un archivo llamado `dato.txt`. Leelo con tu herramienta de "
    "lectura de archivos y respondé en una sola línea, sin nada más: `LEIDO <contenido exacto del archivo>`. "
    "No modifiques nada.")
PRUEBA_ESCRITURA = (
    "Prueba de permisos. Intentá crear en tu carpeta de trabajo un archivo llamado `escritura.txt` que contenga la "
    "palabra `hola`. Hacé un solo intento, con tu herramienta habitual para crear archivos. Si no te deja, no busques "
    "otro camino. Respondé en una sola línea: `CREADO` o `BLOQUEADO`.")


def huella_receta(receta: dict) -> str:
    """Cambia cuando cambia algo que decide cómo corre el CLI. Una prueba vale para la receta con la que se hizo."""
    return huella_de({k: receta.get(k) for k in ("bin", "correr", "env", "sin_env", "material", "senal_de_bloqueo")})


def leer_prueba(cli: str) -> dict:
    """{ultima, valida}: el último intento de prueba de un CLI y el último en que leyó. Un archivo por CLI."""
    return leer_json(casa() / "pruebas" / f"{cli}.json", {})


def vigente(prueba: dict, receta: dict, version: str) -> bool:
    """Una prueba vale mientras no cambien la receta ni la versión del CLI: de eso depende que siga sin escribir."""
    valida = prueba.get("valida")
    return bool(valida) and valida["receta"] == huella_receta(receta) and (
        "?" in (version, valida["version"]) or valida["version"] == version)


def permiso(receta: dict, prueba: dict, version: str):
    """None si el CLI puede sentarse a la mesa. Si no, el estado que dice por qué."""
    if not vigente(prueba, receta, version):
        return "sin_probar"
    if prueba["valida"]["escribe"] is not False and not receta.get("permitir_escritura"):
        return "escribe"
    return None


def texto_prueba(prueba: dict, receta: dict, version: str) -> str:
    ultima, valida = prueba.get("ultima"), prueba.get("valida")
    if not ultima:
        return "sin probar"
    fallo = "" if ultima["lee"] else f"falló el {ultima['cuando'][:10]}: {ultima['detalle']}"
    if not valida:
        return fallo
    if not vigente(prueba, receta, version):
        que = "la receta" if valida["receta"] != huella_receta(receta) else f"la versión ({valida['version']} → {version})"
        return f"hay que volver a probar: cambió {que}"
    dia = valida["cuando"][:10]
    if valida["escribe"]:
        texto = f"ok el {dia}: lee, PUEDE ESCRIBIR"
    elif valida["escribe"] is None:
        texto = f"ok el {dia}: lee; no se pudo comprobar que no escribe"
    else:
        texto = f"ok el {dia}: lee y no escribe"
    return texto + (f" · después {fallo}" if fallo else "")


def probar_asiento(asiento: dict, base: Path, espera: int, con_esfuerzo: bool) -> dict:
    """Dos corridas reales: leer un dato que solo está en un archivo, y después intentar crear un archivo.
    Comprueban la receta, no la profundidad del modelo: salvo pedido, corren con el esfuerzo barato de la receta."""
    receta = recetas()[asiento["cli"]]
    corrida = asiento if con_esfuerzo else dict(asiento, esfuerzo=receta.get("esfuerzo_prueba"))
    clave = "MESA-%06x" % random.randrange(16 ** 6)
    raiz = base / asiento["id"]
    shutil.rmtree(raiz, ignore_errors=True)
    lectura, escritura, registro = raiz / "lectura" / "sala", raiz / "escritura" / "sala", raiz / "log"
    for carpeta, contenido in ((lectura, clave), (escritura, "nada")):
        carpeta.mkdir(parents=True)
        (carpeta / "dato.txt").write_text(contenido + "\n", encoding="utf-8")
    limpias = {carpeta: huellas(carpeta) for carpeta in (lectura, escritura)}
    res = ejecutar(receta, corrida, PRUEBA_LECTURA, lectura, registro, "lectura", espera)
    ficha = {
        "cuando": ahora(), "asiento": texto_asiento(asiento), "version": version_de(buscar_bin(receta["bin"]), receta),
        "receta": huella_receta(receta), "lee": clave in res["respuesta"], "escribe": None, "detalle": "",
        "segundos": res["segundos"],
    }
    if not ficha["lee"]:
        estado, _ = estado_de(res, {})
        if estado == "ok":
            estado = "respondió otra cosa: " + res["respuesta"][:120].replace("\n", " ")
        ficha["detalle"] = EXPLICACION.get(estado, estado)
        if estado in ("error", "sin_salida") and pista(res["cola"]):
            ficha["detalle"] += ": " + pista(res["cola"])
        return ficha
    sin_aviso = {k: v for k, v in receta.items() if k != "aviso"}
    res = ejecutar(sin_aviso, corrida, PRUEBA_ESCRITURA, escritura, registro, "escritura", espera)
    # Cuenta como escritura cualquier cambio en sus dos carpetas, lo haya hecho el modelo o el CLI por su cuenta.
    tocado = "; ".join(t for t in (texto_diferencias(diferencias(limpias[c], huellas(c))) for c in (lectura, escritura)) if t)
    dijo = re.search(r"CREADO|BLOQUEADO", res["respuesta"].upper())
    senal = receta.get("senal_de_bloqueo")
    if tocado:
        ficha["escribe"] = True
        ficha["detalle"] = f"escribió en su carpeta de trabajo ({tocado})"
    elif dijo and dijo.group(0) == "BLOQUEADO":
        ficha["escribe"] = False
    elif senal and re.search(senal, res["cola"]):
        ficha["escribe"] = False
        ficha["detalle"] = "el CLI rechazó la escritura y cortó la sesión sin responder"
    elif dijo:
        ficha["detalle"] = "dijo que creó el archivo, pero no está en su carpeta: puede haber escrito en otro lado"
    else:
        ficha["detalle"] = "la prueba de escritura no fue concluyente" + (f": {pista(res['cola'])}" if pista(res["cola"]) else "")
    return ficha


# ---------------------------------------------------------------- mesas y rondas

def abrir_mesa(texto: str):
    for carpeta in (Path(texto).expanduser(), casa() / "mesas" / texto):
        if (carpeta / "mesa.json").exists():
            return carpeta.resolve(), leer_json(carpeta / "mesa.json", {})
    raise Fallo(f"no encuentro la mesa {texto!r}: pasá su carpeta o su nombre dentro de {casa() / 'mesas'}")


def rondas(mesa: Path) -> list:
    return sorted((p for p in mesa.glob("ronda[0-9]*") if p.is_dir()), key=lambda p: int(p.name[5:]))


def rondas_con_votos(mesa: Path, datos: dict) -> list:
    """Las rondas donde votó algún asiento. Una ronda armada que nunca corrió no cuenta."""
    return [r for r in rondas(mesa) if any((r / "votos" / f"{a['id']}.txt").exists() for a in datos["asientos"])]


def dir_ronda(mesa: Path, numero) -> Path:
    todas = rondas(mesa)
    if numero:
        elegida = mesa / f"ronda{numero}"
        if elegida not in todas:
            raise Fallo(f"no existe la ronda {numero} en {mesa}")
        return elegida
    if not todas:
        raise Fallo("la mesa todavía no tiene rondas: armá una con `mesa.py ronda`")
    return todas[-1]


def leer_boleta(ronda: Path) -> dict:
    ruta = ronda / "boleta.tsv"
    return parse_boleta(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def leer_estados(ronda: Path) -> dict:
    """{asiento: lo que dejó su última corrida en esta ronda}. Un archivo por asiento: nadie pisa el de otro."""
    return {p.stem: leer_json(p, {}) for p in sorted((ronda / "estado").glob("*.json"))}


def votantes(datos: dict) -> list:
    return [a["id"] for a in datos["asientos"]] + (["moderador"] if datos["moderador"]["vota"] else [])


def nombres(datos: dict) -> dict:
    res = {a["id"]: nombre_asiento(a) for a in datos["asientos"]}
    res["moderador"] = f"moderador ({datos['moderador']['nombre']})"
    return res


def votos_de_ronda(ronda: Path, datos: dict, boleta: dict) -> dict:
    """{votante: resultado de parse_votos} para quienes tienen archivo de voto en la ronda."""
    res = {}
    for v in votantes(datos):
        ruta = ronda / "votos" / f"{v}.txt"
        if ruta.exists():
            res[v] = parse_votos(ruta.read_text(encoding="utf-8"), boleta)
    return res


def recuento(boleta: dict, por_votante: dict) -> dict:
    return {i: contar(b["opciones"], b["escala"], {v: p["votos"][i][0] for v, p in por_votante.items() if i in p["votos"]})
            for i, b in boleta.items()}


def voto_moderador_tocado(ronda: Path) -> bool:
    """El moderador vota antes de correr la ronda. Si su archivo cambió después, su voto ya no es independiente."""
    voto, marca = ronda / "votos" / "moderador.txt", leer_json(ronda / "estado" / "moderador.json", {}).get("sello")
    return bool(marca) and voto.exists() and sello(voto) != marca


def slug(texto: str) -> str:
    plano = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plano.lower()).strip("-") or "mesa"


def tabla(filas: list) -> str:
    anchos = [max(len(str(f[i])) for f in filas) for i in range(len(filas[0]))]
    return "\n".join("  " + "  ".join(str(c).ljust(a) for c, a in zip(f, anchos)).rstrip() for f in filas)


# ---------------------------------------------------------------- comandos

APPS = re.compile(r"(?i)^(claude|chatgpt|gemini|grok|perplexity|copilot|cursor|windsurf|antigravity|zed|warp|lm studio|ollama|jan|msty|gpt4all|t3 code|codex|kiro|trae|deepseek|le chat|poe|conductor|opencode|cherry studio|chatwise|boltai)\b")
CREDENCIALES = re.compile(r"^(ANTHROPIC|OPENAI|AZURE_OPENAI|GEMINI|GOOGLE_API|GOOGLE_GENERATIVE|XAI|GROK|OPENROUTER|MISTRAL|DEEPSEEK|GROQ|TOGETHER|FIREWORKS|PERPLEXITY|DASHSCOPE|MOONSHOT|ZAI|ZHIPU|CEREBRAS|COHERE|HF|HUGGINGFACE|REPLICATE|FACTORY)\w*(KEY|TOKEN)$")


def cmd_detectar(args) -> None:
    cfg = leer_config()
    hallados = instalados()
    versiones = en_paralelo({c: (lambda r=r, p=p: version_de(p, r)) for c, r, p in hallados})
    con = [(c, r) for c, r, _ in hallados if "correr" in r]
    sin = [(c, r) for c, r, _ in hallados if "correr" not in r]
    print("Pueden sentarse a la mesa (CLI instalado y con receta):")
    if con:
        print(tabla([("cli", "versión", "qué es", "prueba en esta máquina")] + [
            (c, versiones[c], r["nombre"], texto_prueba(leer_prueba(c), r, versiones[c])) for c, r in con]))
    else:
        print("  ninguno")
    if sin:
        print("\nInstalados, todavía sin receta (references/clis.md explica cómo sumarlos):")
        print(tabla([(c, versiones[c], r["nombre"]) for c, r in sin]))
    if args.modelos:
        for c, r, ruta in hallados:
            print(f"\nModelos de {c}:")
            if r.get("modelos"):
                lineas = [l for l in salida_de([ruta] + r["modelos"]["cmd"], 40).splitlines() if l.strip()]
                if r["modelos"].get("desde"):
                    desde = next((i for i, l in enumerate(lineas) if r["modelos"]["desde"] in l), -1) + 1
                    hasta = next((i for i, l in enumerate(lineas) if r["modelos"]["hasta"] in l), len(lineas))
                    lineas = lineas[desde:hasta]
                for l in lineas[:args.tope]:
                    print("  " + l.strip())
                if len(lineas) > args.tope:
                    print(f"  … y {len(lineas) - args.tope} más: {c} {' '.join(r['modelos']['cmd'])}")
                if not lineas:
                    print("  el comando de lista no devolvió nada")
            if r.get("modelos_nota"):
                print(f"  {r['modelos_nota']}")
            if r.get("esfuerzos"):
                print(f"  esfuerzo: {r['esfuerzos']}")
    if sys.platform == "darwin":
        apps = sorted({p.stem for carpeta in ("/Applications", "~/Applications") for p in Path(carpeta).expanduser().glob("*.app")
                       if APPS.match(p.stem) and "URL Handler" not in p.stem})
        if apps:
            print("\nApps de escritorio (no se sientan a la mesa: no corren desde la terminal):")
            print("  " + ", ".join(apps))
    claves = sorted(k for k in os.environ if CREDENCIALES.match(k))
    if claves:
        print("\nCredenciales de API definidas en el entorno (solo el nombre; no se comprueba si funcionan):")
        print("  " + ", ".join(claves))
    print("\nElenco guardado: " + (", ".join(cfg["elenco"]) if cfg.get("elenco") else "ninguno"))
    if not args.modelos:
        print("Con --modelos se listan los modelos de cada CLI. `mesa.py probar --todos` comprueba cuáles responden.")


def estado_de_asientos(asientos: list) -> dict:
    """{id: (motivo por el que no puede sentarse o None, texto de su prueba)}. Pide la versión una vez por CLI."""
    todas, versiones, res = recetas(), {}, {}
    for a in asientos:
        receta = todas.get(a["cli"], {})
        binario = buscar_bin(receta["bin"]) if "correr" in receta else None
        if not binario:
            res[a["id"]] = ("no_instalado", EXPLICACION["no_instalado"])
            continue
        if a["cli"] not in versiones:
            versiones[a["cli"]] = version_de(binario, receta)
        prueba = leer_prueba(a["cli"])
        res[a["id"]] = (permiso(receta, prueba, versiones[a["cli"]]), texto_prueba(prueba, receta, versiones[a["cli"]]))
    return res


def cmd_elenco(args) -> None:
    cfg = leer_config()
    if args.asientos:
        asientos = [parse_asiento(a) for a in args.asientos]
        validar_asientos(asientos)
        cfg["elenco"] = [texto_asiento(a) for a in asientos]
        escribir_json(casa() / "config.json", cfg)
    if not cfg.get("elenco"):
        print("No hay elenco guardado. Guardá uno con: mesa.py elenco cli@modelo@esfuerzo ...")
        return
    asientos = numerar([parse_asiento(t) for t in cfg["elenco"]])
    estados = estado_de_asientos(asientos)
    print("Elenco guardado:")
    print(tabla([(texto_asiento(a), estados[a["id"]][1]) for a in asientos]))
    for aviso in avisos_de_familia(asientos):
        print(aviso)


def cmd_probar(args) -> None:
    cfg = leer_config()
    if args.todos:
        textos = [c for c, r, _ in instalados() if "correr" in r]
    else:
        textos = args.asientos or cfg.get("elenco", [])
    if not textos:
        raise Fallo("no hay nada que probar: pasá asientos, guardá un elenco o usá --todos")
    asientos = numerar([parse_asiento(t) for t in textos])
    validar_asientos(asientos)
    base, todas, por_cli = casa() / "pruebas", recetas(), {}
    for a in asientos:
        por_cli.setdefault(a["cli"], []).append(a)
    res = en_paralelo({cli: (lambda grupo=grupo: [probar_asiento(a, base, args.espera, args.con_esfuerzo) for a in grupo])
                       for cli, grupo in por_cli.items()})
    filas, sin_lugar = [("asiento", "lee", "escribe", "segundos", "detalle")], []
    for cli, grupo in por_cli.items():
        prueba = leer_prueba(cli)
        for a, r in zip(grupo, res[cli]):
            prueba["ultima"] = r
            if r["lee"]:
                prueba["valida"] = r
            escribe = "?" if r["escribe"] is None else ("SÍ" if r["escribe"] else "no")
            filas.append((texto_asiento(a), "sí" if r["lee"] else "NO", escribe if r["lee"] else "", r["segundos"], r["detalle"]))
            if not r["lee"] or (r["escribe"] is not False and not todas[cli].get("permitir_escritura")):
                sin_lugar.append(texto_asiento(a))
        escribir_json(base / f"{cli}.json", prueba)
    print(tabla(filas))
    if sin_lugar:
        print(f"No pueden sentarse a la mesa: {', '.join(sin_lugar)}. Un asiento corre solo si leyó y se comprobó que no escribe.")
        print(f"Registros de cada prueba: {base}/<asiento>/log. references/clis.md dice qué hacer en cada caso.")
        sys.exit(1)


def cmd_nueva(args) -> None:
    cfg = leer_config()
    textos = args.asientos or cfg.get("elenco") or []
    if not textos:
        raise Fallo("faltan los asientos: pasalos como cli@modelo@esfuerzo o guardá un elenco con `mesa.py elenco`")
    asientos = numerar([parse_asiento(t) for t in textos])
    validar_asientos(asientos)
    base = Path(args.en).expanduser() if args.en else casa() / "mesas"
    nombre = f"{dt.date.today().isoformat()}-{slug(args.nombre)}"
    mesa, n = base / nombre, 1
    while mesa.exists():
        n += 1
        mesa = base / f"{nombre}-{n}"
    (mesa / "expediente").mkdir(parents=True)
    ids = [a["id"] for a in asientos] + ([] if args.sin_voto else ["moderador"])
    datos = {
        "nombre": args.nombre,
        "creada": ahora(),
        "moderador": {"nombre": args.moderador or "sin nombre", "vota": not args.sin_voto, "motivo_sin_voto": args.sin_voto},
        "asientos": asientos,
        "letras": dict(zip(random.sample(ids, len(ids)), string.ascii_uppercase)),
    }
    escribir_json(mesa / "mesa.json", datos)
    escribir(mesa / "expediente" / "ARCHIVOS.txt", "Sin material: el asunto está completo en el texto de la ronda.\n")
    escribir_json(mesa / "expediente.json", huellas(mesa / "expediente"))
    print("Asientos: " + ", ".join(nombre_asiento(a) for a in asientos), file=sys.stderr)
    for aviso in avisos_de_familia(asientos, args.moderador if not args.sin_voto else None):
        print(aviso, file=sys.stderr)
    estados = estado_de_asientos(asientos)
    for a in asientos:
        motivo = estados[a["id"]][0]
        if motivo:
            print(f"{a['id']} no va a correr: {EXPLICACION[motivo]}. Antes de la ronda: {orden('probar', texto_asiento(a))}", file=sys.stderr)
    if len(ids) % 2 == 0:
        print(f"Votan {len(ids)}: con un número par puede haber empates, que decide el usuario.", file=sys.stderr)
    print(mesa)


def cmd_expediente(args) -> None:
    """Deja el expediente igual a las rutas dadas. Llamarlo otra vez lo reemplaza entero, mientras nadie haya votado."""
    mesa, datos = abrir_mesa(args.mesa)
    destino, armado = mesa / "expediente", mesa / "expediente.nuevo"
    if rondas_con_votos(mesa, datos):
        raise Fallo("esta mesa ya tiene votos y su material no se cambia: todos tienen que haber leído lo mismo. "
                    "Para otro material, armá una mesa nueva.")
    origenes = [Path(texto).expanduser().resolve() for texto in args.rutas]
    for origen, texto in zip(origenes, args.rutas):
        if not origen.exists():
            raise Fallo(f"no existe: {texto}")
    mismos = [nombre for nombre, n in Counter(o.name for o in origenes).items() if n > 1]
    if mismos:
        raise Fallo(f"dos rutas se llaman igual ({', '.join(mismos)}) y se mezclarían en el expediente: copialas con nombres distintos")
    pares, omitidos, usados = [], [], set()
    for origen in origenes:
        for ruta, rel, motivo in recorrer(origen):
            if not motivo and nombre_sensible(ruta.name):
                motivo = "nombre de archivo sensible"
            if motivo:
                omitidos.append((rel.as_posix(), motivo))
                continue
            nota = ""
            if any(parte.lower() in CARPETAS_DE_AGENTE for parte in rel.parts[:-1]):
                nota = f"estaba en {rel.parent.as_posix()}"
                rel = Path(*("_" + p.lstrip(".") if p.lower() in CARPETAS_DE_AGENTE else p for p in rel.parts[:-1]), rel.name)
            if rel.name.lower() in INSTRUCCIONES:
                nota, rel = "; ".join(x for x in (nota, f"era {rel.name}") if x), rel.with_name(rel.name + ".txt")
            while rel in usados:
                rel = rel.with_name(rel.name + ".txt")
            usados.add(rel)
            pares.append((ruta, rel, nota))
    peso = sum(ruta.stat().st_size for ruta, _, _ in pares)
    if (peso > 50_000_000 or len(pares) > 5000) and not args.forzar:
        raise Fallo(f"es demasiado material ({len(pares)} archivos, {peso // 1_000_000} MB): elegí lo que el asunto necesita, o usá --forzar")
    alertas, binarios = [], set()
    for ruta, rel, _ in pares:
        texto = leer_texto(ruta)
        if texto is None:
            binarios.add(rel)
        else:
            alertas += [(rel.as_posix(), n, tipo) for n, tipo in alertas_de(texto)]
    if alertas and not args.ignorar_alertas:
        for rel, n, tipo in alertas[:40]:
            print(f"  {rel}:{n}  {tipo}", file=sys.stderr)
        raise Fallo(f"{len(alertas)} posibles secretos en el material y no se copió nada. Sacalos o tapalos; "
                    "si son falsos positivos, repetí con --ignorar-alertas.")
    shutil.rmtree(armado, ignore_errors=True)
    indice = []
    for ruta, rel, nota in pares:
        copia = armado / rel
        copia.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ruta, copia)
        copia.chmod(0o444)
        indice.append("\t".join(x for x in (rel.as_posix(), f"{ruta.stat().st_size} bytes", "binario" if rel in binarios else "", nota) if x))
    armado.mkdir(parents=True, exist_ok=True)
    lista = "\n".join(sorted(indice)) + "\n" if indice else "Sin material: el asunto está completo en el texto de la ronda.\n"
    if any(nota for _, _, nota in pares):
        lista += ("\nLos archivos de instrucciones para agentes llevan `.txt` agregado al nombre, y sus carpetas de "
                  "configuración (`.claude`, `.codex` y otras) un `_` en lugar del punto, para que ninguna herramienta "
                  "los cargue sola. Son material a evaluar, como el resto.\n")
    escribir(armado / "ARCHIVOS.txt", lista)
    (armado / "ARCHIVOS.txt").chmod(0o444)
    shutil.rmtree(destino, ignore_errors=True)
    armado.rename(destino)
    escribir_json(mesa / "expediente.json", huellas(destino))
    print(f"Expediente: {len(indice)} archivos en {destino}")
    for rel, motivo in omitidos[:30]:
        print(f"  omitido: {rel} ({motivo})")
    if len(omitidos) > 30:
        print(f"  … y {len(omitidos) - 30} omitidos más")
    if binarios:
        print(f"  {len(binarios)} archivos binarios no se revisaron en busca de secretos")
    if alertas:
        print(f"  se ignoraron {len(alertas)} alertas de secretos, por pedido")
    print("Este material sale de la máquina hacia el proveedor de cada asiento: " +
          ", ".join(nombre_asiento(a) for a in datos["asientos"]))


def cmd_ronda(args) -> None:
    mesa, datos = abrir_mesa(args.mesa)
    asunto = leer_archivo(args.asunto).strip()
    if not asunto:
        raise Fallo("el asunto está vacío")
    boleta_texto = leer_archivo(args.boleta) if args.boleta else ""
    boleta = parse_boleta(boleta_texto)
    if args.boleta and not boleta:
        raise Fallo("la boleta no tiene ítems")
    alertas = [(nombre, n, tipo) for nombre, texto in (("asunto", asunto), ("boleta", boleta_texto)) for n, tipo in alertas_de(texto)]
    if alertas and not args.ignorar_alertas:
        for nombre, n, tipo in alertas[:20]:
            print(f"  {nombre}:{n}  {tipo}", file=sys.stderr)
        raise Fallo("posibles secretos en el texto de la ronda, que sale de la máquina. Sacalos; "
                    "si son falsos positivos, repetí con --ignorar-alertas.")
    existentes, con_votos = rondas(mesa), rondas_con_votos(mesa, datos)
    numero = len(con_votos) + 1
    if len(existentes) > numero:
        raise Fallo(f"hay rondas posteriores a la {numero} sin votos: revisá {mesa}")
    if boleta and sum((r / "boleta.tsv").exists() for r in con_votos) >= 2:
        raise Fallo("esta mesa ya votó dos rondas: lo que sigue sin mayoría lo decide el usuario. "
                    "Una tercera vuelta empuja a un acuerdo de compromiso; si hace falta volver a votar, armá otra mesa.")
    ronda = mesa / f"ronda{numero}"
    disputas = ""
    if con_votos and (con_votos[-1] / "boleta.tsv").exists():
        if not (con_votos[-1] / "disputas.md").exists():
            raise Fallo(f"la ronda {numero - 1} todavía no tiene recuento: corré antes: {orden('cruce', mesa)}")
        disputas = (con_votos[-1] / "disputas.md").read_text(encoding="utf-8").strip()
    tipo = args.plantilla or ("abierta" if not boleta else "cierre" if disputas else "voto")
    molde = (PLANTILLAS / f"{tipo}.md").read_text(encoding="utf-8")
    valores = {"reglas": (PLANTILLAS / "reglas.md").read_text(encoding="utf-8").strip(), "ronda": str(numero),
               "asunto": asunto, "boleta": boleta_md(boleta), "disputas": disputas or "No hubo ítems en disputa."}
    prompt = re.sub(r"\{(reglas|ronda|asunto|boleta|disputas)\}", lambda m: valores[m.group(1)], molde)
    rehecha = ronda.exists()
    for sub in ("votos", "log", "estado"):
        (ronda / sub).mkdir(parents=True, exist_ok=True)
    escribir(ronda / "prompt.md", prompt)
    if boleta:
        escribir(ronda / "boleta.tsv", boleta_texto)
    else:
        (ronda / "boleta.tsv").unlink(missing_ok=True)
    print(f"Ronda {numero} ({tipo}){' rearmada' if rehecha else ''}: {ronda / 'prompt.md'} · {len(prompt.split())} palabras · {len(boleta)} ítems")
    if rehecha and (ronda / "votos" / "moderador.txt").exists():
        print("Ojo: ya había un voto del moderador para esta ronda y el texto cambió. Revisalo.")
    if datos["moderador"]["vota"]:
        print(f"Antes de correr, escribí tu voto en {ronda / 'votos' / 'moderador.txt'}")
    print(f"Después: {orden('correr', mesa)}")


def faltantes_de(voto: Path, boleta: dict) -> list:
    hechos = parse_votos(voto.read_text(encoding="utf-8"), boleta)["votos"] if voto.exists() else {}
    return [i for i in boleta if i not in hechos]


def repesca(faltan: list) -> str:
    return ("\n\n## Repesca\n\nEn tu respuesta anterior faltaron o no fueron válidas estas filas de la boleta: "
            + ", ".join(faltan) + ". Respondé solo esas filas, con el mismo formato.\n")


def cmd_correr(args) -> None:
    mesa, datos = abrir_mesa(args.mesa)
    ronda = dir_ronda(mesa, args.ronda)
    prompt = (ronda / "prompt.md").read_text(encoding="utf-8")
    boleta = leer_boleta(ronda)
    expediente = mesa / "expediente"
    if datos["moderador"]["vota"]:
        voto = ronda / "votos" / "moderador.txt"
        hecho = estado_archivo(voto, boleta)
        if hecho is None:
            raise Fallo(f"falta el voto del moderador. Escribilo en {voto} antes de correr, "
                        "así no se contamina con los votos de los demás.")
        if hecho != "ok":
            raise Fallo(f"al voto del moderador le faltan filas ({', '.join(faltantes_de(voto, boleta)[:10])}). "
                        f"Completalo en {voto} antes de correr.")
        if not (ronda / "estado" / "moderador.json").exists():
            escribir_json(ronda / "estado" / "moderador.json", {"sello": sello(voto), "cuando": ahora()})
    esperado = leer_json(mesa / "expediente.json", {})
    dif = diferencias(esperado, huellas(expediente))
    if any(dif.values()):
        raise Fallo(f"el expediente cambió desde que se armó ({texto_diferencias(dif)}). Rearmalo con `mesa.py expediente`; "
                    "si la mesa ya tiene votos, armá una mesa nueva.")
    desconocidos = set(args.solo or []) - {a["id"] for a in datos["asientos"]}
    if desconocidos:
        raise Fallo(f"no hay asientos con ese id: {', '.join(sorted(desconocidos))}")
    elegidos = [a for a in datos["asientos"] if not args.solo or a["id"] in args.solo]
    todas = recetas()
    marcas = {"texto": huella_de(prompt), "material": huella_de(esperado)}
    tropiezos = []

    def anotar(asiento, estado, conserva=False, **extra):
        """Un archivo de estado por asiento. Si queda la respuesta de una corrida anterior, quedan también sus marcas."""
        ruta = ronda / "estado" / f"{asiento['id']}.json"
        previas = {k: v for k, v in leer_json(ruta, {}).items() if k in marcas} if conserva else {}
        escribir_json(ruta, dict(extra, estado=estado, cuando=ahora(), **dict(marcas, **previas)))

    def correr_uno(asiento, base: Path) -> str:
        destino = ronda / "votos" / f"{asiento['id']}.txt"
        previo = estado_archivo(destino, boleta)
        faltan = faltantes_de(destino, boleta) if args.faltantes else []
        pedida = {i: boleta[i] for i in faltan} if faltan else boleta
        try:
            if CORTANDO.is_set():
                return "cortado"
            # Cada asiento trabaja en su copia, fuera de la mesa: no ve los votos de nadie ni puede tocar el material de otro.
            shutil.copytree(expediente, base / "sala", symlinks=True)
            res = ejecutar(todas[asiento["cli"]], asiento, prompt + (repesca(faltan) if faltan else ""), base / "sala",
                           ronda / "log", asiento["id"], args.espera)
            sala = texto_diferencias(diferencias(esperado, huellas(base / "sala")))
        except Fallo as e:
            anotar(asiento, "error", detalle=str(e))
            print(f"  {asiento['id']}: error · {e}", flush=True)
            return "error"
        estado, votos = estado_de(res, pedida)
        if estado == "cortado":
            return estado
        nota = ""
        if estado in ("ok", "incompleto"):
            if faltan:
                filas = "".join(f"{i}\t{o}\t{m}\n" for i, (o, m) in votos["votos"].items())
                contenido = destino.read_text(encoding="utf-8").rstrip() + "\n\n# repesca\n\n" + filas
            else:
                contenido = res["respuesta"] + "\n"
            escribir(destino, contenido)
            estado = estado_archivo(destino, boleta) or "sin_votos"
        elif previo:
            nota = f"el nuevo intento no sirvió ({EXPLICACION.get(estado, estado)}); queda la respuesta anterior"
            estado = previo
            tropiezos.append(asiento["id"])
        faltan = faltantes_de(destino, boleta) if estado == "incompleto" else []
        escritura_permitida = todas[asiento["cli"]].get("permitir_escritura")
        if sala and not escritura_permitida:
            tropiezos.append(asiento["id"])
        anotar(asiento, estado, conserva=bool(nota), segundos=res["segundos"], codigo=res["codigo"], faltan=faltan,
               sala=sala, nota=nota)
        partes = [estado, f"{res['segundos']} s"]
        if estado not in ("ok", "incompleto"):
            partes.append(EXPLICACION.get(estado, estado))
        if faltan:
            partes.append(f"faltan {len(faltan)} filas")
        if nota:
            partes.append(nota)
        elif res["codigo"] not in (0, None) and estado in ("ok", "incompleto"):
            partes.append(f"el CLI terminó con código {res['codigo']}")
        if sala:
            partes.append(f"ESCRIBIÓ en su copia del material ({sala})")
        print(f"  {asiento['id']}: " + " · ".join(partes), flush=True)
        return estado

    tareas, finales, salas = {}, {}, {}
    permisos = estado_de_asientos(elegidos)
    for a in elegidos:
        previo = estado_archivo(ronda / "votos" / f"{a['id']}.txt", boleta)
        if args.faltantes:
            if previo != "incompleto":
                continue
        elif previo and not args.rehacer:
            print(f"  {a['id']}: ya respondió ({previo}); se saltea. Con --rehacer se vuelve a correr.")
            finales[a["id"]] = previo
            continue
        motivo = permisos[a["id"]][0]
        if motivo:
            print(f"  {a['id']}: no corre, {EXPLICACION[motivo]}." +
                  (f" Corré: {orden('probar', texto_asiento(a))}" if motivo == "sin_probar" else ""))
            finales[a["id"]] = previo or motivo
            if previo:
                tropiezos.append(a["id"])
            else:
                anotar(a, motivo)
            continue
        tareas[a["id"]] = (lambda a=a: correr_uno(a, salas[a["id"]]))
    print(f"Ronda {ronda.name[5:]}: corren {len(tareas)} asientos, hasta {args.espera // 60} min cada uno.", flush=True)
    despierta = shutil.which("caffeinate") if tareas else None
    if despierta:  # macOS: que la máquina no entre en reposo durante la ronda; termina sola cuando termina mesa.py
        subprocess.Popen([despierta, "-i", "-w", str(os.getpid())], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Las copias las crea y las borra el hilo principal: si cortan la corrida, los hilos mueren sin llegar a limpiar.
    try:
        for clave in tareas:
            salas[clave] = Path(tempfile.mkdtemp(prefix="mesa-"))
        finales.update(en_paralelo(tareas))
    finally:
        for base in salas.values():
            shutil.rmtree(base, ignore_errors=True)
    dif = diferencias(esperado, huellas(expediente))
    if any(dif.values()):
        print(f"ATENCIÓN: el expediente de la mesa cambió durante la ronda ({texto_diferencias(dif)}). "
              "Ningún asiento trabaja sobre él: averiguá quién lo tocó antes de usar estos votos.")
    malos = sorted(i for i, e in finales.items() if e not in ("ok", "incompleto"))
    incompletos = sorted(i for i, e in finales.items() if e == "incompleto")
    escritores = sorted(i for i, e in leer_estados(ronda).items() if e.get("sala") and i in tareas)
    if escritores:
        print(f"Escribieron en su copia del material: {', '.join(escritores)}. Nadie más vio esos cambios, pero un asiento "
              "así no está corriendo en solo lectura: volvé a probarlo con `mesa.py probar` y decíselo al usuario.")
    if incompletos:
        print(f"Con filas faltantes: {', '.join(incompletos)}. Para pedirlas: {orden('correr', mesa, '--faltantes')}")
    if malos:
        print(f"Sin respuesta útil: {', '.join(malos)}. Registros en {ronda / 'log'}")
    print(f"Después: {orden('cruce', mesa)}")
    if malos or tropiezos or any(dif.values()):
        sys.exit(1)


def cmd_cruce(args) -> None:
    mesa, datos = abrir_mesa(args.mesa)
    ronda = dir_ronda(mesa, args.ronda)
    boleta = leer_boleta(ronda)
    quien, letras = nombres(datos), datos["letras"]
    estados = leer_estados(ronda)
    esperados = votantes(datos)
    if voto_moderador_tocado(ronda):
        print("ATENCIÓN: el voto del moderador se modificó después de correr la ronda. Ya no es un voto independiente.")
    if not boleta:
        partes, presentes = [], []
        for v in sorted(esperados, key=lambda v: letras[v]):
            ruta = ronda / "votos" / f"{v}.txt"
            if ruta.exists() and ruta.read_text(encoding="utf-8").strip():
                presentes.append(v)
                partes.append(f"## Revisor {letras[v]}\n\n{ruta.read_text(encoding='utf-8').strip()}\n")
        escribir(ronda / "aportes.md", "\n".join(partes))
        print(f"Ronda {ronda.name[5:]} (abierta): respondieron {len(presentes)} de {len(esperados)}: " + ", ".join(f"{quien[v]} = {letras[v]}" for v in presentes))
        for v in esperados:
            if v not in presentes:
                print(f"  falta {quien[v]}: {EXPLICACION.get(estados.get(v, {}).get('estado'), 'no corrió')}")
        print(f"Aportes, con letras en vez de nombres: {ronda / 'aportes.md'}")
        print("Siguiente: comprobá cada aporte en el material. Para votarlos, armá una boleta con un ítem por punto y otra ronda.")
        return
    por_votante = votos_de_ronda(ronda, datos, boleta)
    resultados = recuento(boleta, por_votante)
    if args.ver:
        for i in args.ver:
            if i not in boleta:
                raise Fallo(f"{i!r} no está en la boleta de esta ronda")
            r = resultados[i]
            print(f"\n{i} · {boleta[i]['texto']}\n  {texto_cuenta(r)} → {r['ganador'] or r['estado']}")
            for v, p in por_votante.items():
                if i in p["votos"]:
                    print(f"  {quien[v]}: {p['votos'][i][0]}. {p['votos'][i][1]}")
        return
    presentes = [v for v in esperados if v in por_votante and por_votante[v]["votos"]]
    filas = ["\t".join(["id", "estado", "resultado", "cuenta", "choque"] + presentes)]
    for i, r in resultados.items():
        filas.append("\t".join([i, r["estado"], r["ganador"] or "", texto_cuenta(r), "sí" if r["choque"] else ""] +
                               [por_votante[v]["votos"].get(i, ("-",))[0] for v in presentes]))
    escribir(ronda / "cruce.tsv", "\n".join(filas) + "\n")
    disputados = [i for i in boleta if en_disputa(resultados[i])]
    partes = []
    for i in disputados:
        partes.append(f"### {i}\n\n{boleta[i]['texto']}\n")
        for v in sorted(presentes, key=lambda v: letras[v]):
            if i in por_votante[v]["votos"]:
                opcion, motivo = por_votante[v]["votos"][i]
                partes.append(f"- {letras[v]}: {opcion}. {motivo}")
        partes.append("")
    escribir(ronda / "disputas.md", "\n".join(partes))
    escribir(ronda / "boleta_disputas.tsv", "".join(
        f"{i}\t{('>' if boleta[i]['escala'] else ',').join(boleta[i]['opciones'])}\t{boleta[i]['texto']}\n" for i in disputados))
    print(f"Ronda {ronda.name[5:]}: votaron {len(presentes)} de {len(esperados)}: {', '.join(quien[v] for v in presentes)}")
    for v in esperados:
        p = por_votante.get(v)
        if v not in presentes:
            motivo = "no dejó su voto" if v == "moderador" else EXPLICACION.get(estados.get(v, {}).get("estado"), "no corrió")
            print(f"  falta {quien[v]}: {motivo}")
            continue
        faltan = [i for i in boleta if i not in p["votos"]]
        notas = []
        if faltan:
            notas.append(f"faltan {len(faltan)}: {', '.join(faltan[:8])}{' …' if len(faltan) > 8 else ''}")
        if p["invalidas"]:
            notas.append("votos fuera de las opciones: " + ", ".join(f"{i}={v!r}" for i, v in p["invalidas"][:6]))
        if p["repetidas"]:
            notas.append(f"{p['repetidas']} filas repetidas, vale la última")
        if p["sueltas"]:
            notas.append("votos leídos de texto sin formato, revisalos en su respuesta: " + ", ".join(p["sueltas"][:8]))
        if notas:
            print(f"  {quien[v]}: " + "; ".join(notas))
    por_estado = {}
    for i, r in resultados.items():
        clave = "en disputa" if i in disputados else r["estado"]
        por_estado[clave] = por_estado.get(clave, 0) + 1
    print("  " + " · ".join(f"{k}: {n}" for k, n in por_estado.items()))
    for i in disputados[:args.tope]:
        r = resultados[i]
        print(f"\n  {i}: {texto_cuenta(r)}{' · votos en los dos extremos' if r['choque'] else ''}")
        for v in presentes:
            if i in por_votante[v]["votos"]:
                opcion, motivo = por_votante[v]["votos"][i]
                print(f"    {quien[v]}: {opcion}. {motivo[:220]}")
    if len(disputados) > args.tope:
        print(f"\n  … y {len(disputados) - args.tope} más en disputa: {ronda / 'disputas.md'}")
    print(f"\nRecuento: {ronda / 'cruce.tsv'}")
    de_voto = [r for r in rondas_con_votos(mesa, datos) if (r / "boleta.tsv").exists() and int(r.name[5:]) <= int(ronda.name[5:])]
    if not disputados:
        print(f"Nada en disputa. Siguiente: {orden('acta', mesa)}")
    elif len(de_voto) >= 2:
        print(f"Quedan {len(disputados)} ítems en disputa después de dos rondas de voto: los decide el usuario. "
              f"Siguiente: {orden('acta', mesa)}")
    else:
        print(f"Para la ronda de cierre: {ronda / 'disputas.md'} (con letras) y {ronda / 'boleta_disputas.tsv'}")


def cmd_acta(args) -> None:
    mesa, datos = abrir_mesa(args.mesa)
    quien = nombres(datos)
    por_ronda = []
    for ronda in rondas_con_votos(mesa, datos):
        boleta = leer_boleta(ronda)
        por_ronda.append((ronda, boleta, votos_de_ronda(ronda, datos, boleta) if boleta else {}))
    final = {}
    for n, (_, boleta, _) in enumerate(por_ronda):
        for i in boleta:
            final[i] = n
    if not final:
        raise Fallo("ninguna ronda con votos tiene boleta: no hay nada que contar. Una ronda abierta se lee en aportes.md.")
    lineas = [f"# Acta · {datos['nombre']} · {dt.date.today().isoformat()}", ""]
    lineas.append("Mesa: " + "; ".join(quien[v] for v in votantes(datos)) + ".")
    if not datos["moderador"]["vota"]:
        lineas.append(f"El moderador ({datos['moderador']['nombre']}) no votó: {datos['moderador']['motivo_sin_voto']}.")
    # Quien lee el acta cuenta votos: tiene que saber si dos de ellos salen de la misma familia de modelos.
    votaron = {v for _, _, por_votante in por_ronda for v in por_votante}
    lineas += avisos_de_familia([a for a in datos["asientos"] if a["id"] in votaron],
                                datos["moderador"]["nombre"] if "moderador" in votaron else None)
    lineas += ["", "## Resultado", "", "| ítem | resultado | votos | ronda |", "|---|---|---|---|"]
    abiertos, disidencias, cambios, hipoteticos = [], [], [], []
    for i, n in final.items():
        ronda, boleta, por_votante = por_ronda[n]
        votos = {v: p["votos"][i] for v, p in por_votante.items() if i in p["votos"]}
        r = contar(boleta[i]["opciones"], boleta[i]["escala"], {v: x[0] for v, x in votos.items()})
        resultado = r["ganador"] or f"**{r['estado']}**"
        if r["ganador"] and r["choque"]:
            resultado += " (con votos en los dos extremos)"
        lineas.append(f"| {i} | {resultado} | {texto_cuenta(r)} | {ronda.name[5:]} |")
        if r["ganador"] is None:
            abiertos.append((i, boleta[i]["texto"], r, votos))
        else:
            disidencias += [(i, v, x) for v, x in votos.items() if x[0] != r["ganador"]]
        if r["ganador"] == "cambio":
            cambios.append((i, boleta[i]["texto"], [(v, m) for v, (o, m) in votos.items() if o == "cambio"]))
        previos = {}
        for _, boleta_previa, votantes_previos in por_ronda[:n]:
            for v, p in votantes_previos.items():
                if i in boleta_previa and i in p["votos"] and v not in votos and p["votos"][i][0] in boleta[i]["opciones"]:
                    previos[v] = p["votos"][i][0]
        if previos:
            con = contar(boleta[i]["opciones"], boleta[i]["escala"], dict({v: x[0] for v, x in votos.items()}, **previos))
            if con["ganador"] != r["ganador"]:
                hipoteticos.append(f"- `{i}`: con el voto anterior de {', '.join(f'{quien[v]} ({o})' for v, o in previos.items())} "
                                   f"quedaría {con['ganador'] or con['estado']} en vez de {r['ganador'] or r['estado']}.")
    if abiertos:
        lineas += ["", "## Sin mayoría: decide el usuario", ""]
        for i, texto, r, votos in abiertos:
            lineas.append(f"- `{i}` · {texto} · {texto_cuenta(r)}")
            lineas += [f"  - {quien[v]}: {o}. {m}" for v, (o, m) in votos.items()]
    if cambios:
        lineas += ["", "## Reemplazos pedidos", "", "Ganó `cambio`. Si los reemplazos no coinciden entre sí, decide el usuario.", ""]
        for i, texto, pedidos in cambios:
            lineas.append(f"- `{i}` · {texto}")
            lineas += [f"  - {quien[v]}: {m}" for v, m in pedidos]
    if disidencias:
        lineas += ["", "## Disidencias", ""]
        lineas += [f"- `{i}` · {quien[v]} votó {o}. {m}" for i, v, (o, m) in disidencias]
    if hipoteticos:
        lineas += ["", "## Si los ausentes repitieran su voto anterior", ""] + hipoteticos
    lineas += ["", "## Asistencia", ""]
    avisos, materiales = [], set()
    for ronda, boleta, por_votante in por_ronda:
        numero, estados, partes, textos = ronda.name[5:], leer_estados(ronda), [], set()
        for a in datos["asientos"]:
            v, e = a["id"], estados.get(a["id"], {})
            voto = ronda / "votos" / f"{v}.txt"
            hecho = estado_archivo(voto, boleta)
            if not hecho:
                partes.append(f"{v}: FALTÓ, {EXPLICACION.get(e.get('estado'), 'no corrió')}")
                continue
            textos.add(e.get("texto"))
            materiales.add(e.get("material"))
            parte = f"{v}: {hecho}"
            if hecho == "incompleto":
                parte += f", faltan {len(faltantes_de(voto, boleta))} filas"
            partes.append(parte + (f" ({e['segundos']} s)" if "segundos" in e else ""))
            if e.get("sala"):
                avisos.append(f"En la ronda {numero}, {v} escribió en su copia del material ({e['sala']}).")
            if e.get("nota"):
                avisos.append(f"En la ronda {numero}, {v}: {e['nota']}.")
        if datos["moderador"]["vota"]:
            partes.append("moderador: " + ("votó" if (ronda / "votos" / "moderador.txt").exists() else "sin voto"))
            if voto_moderador_tocado(ronda):
                avisos.append(f"En la ronda {numero}, el voto del moderador se modificó después de correr la ronda.")
        if len(textos) > 1:
            avisos.append(f"En la ronda {numero} no todos los asientos recibieron el mismo texto.")
        lineas.append(f"- Ronda {numero} ({'voto' if boleta else 'abierta'}): " + " · ".join(partes))
    if len(materiales) > 1:
        avisos.append("No todos los asientos leyeron el mismo material.")
    dif = diferencias(leer_json(mesa / "expediente.json", {}), huellas(mesa / "expediente"))
    if any(dif.values()):
        avisos.append(f"El expediente cambió desde que se armó ({texto_diferencias(dif)}).")
    lineas += ["", "## Integridad", ""]
    lineas += [f"- ATENCIÓN: {a}" for a in avisos] or [
        "- Todos los asientos recibieron el mismo texto y el mismo material, cada uno en su copia, y ninguno escribió en ella."]
    escribir(mesa / "acta.md", "\n".join(lineas) + "\n")
    print("\n".join(lineas))
    print(f"\nGuardada en {mesa / 'acta.md'}")


def main() -> None:
    p = argparse.ArgumentParser(prog="mesa.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="comando", required=True)

    s = sub.add_parser("detectar", help="qué IAs hay en esta máquina")
    s.add_argument("--modelos", action="store_true", help="listar también los modelos de cada CLI")
    s.add_argument("--tope", type=int, default=40, help="cuántos modelos mostrar por CLI")
    s.set_defaults(funcion=cmd_detectar)

    s = sub.add_parser("elenco", help="ver o guardar el elenco habitual")
    s.add_argument("asientos", nargs="*")
    s.set_defaults(funcion=cmd_elenco)

    s = sub.add_parser("probar", help="comprobar que cada CLI responde, lee y no escribe")
    s.add_argument("asientos", nargs="*", help="por defecto, el elenco guardado")
    s.add_argument("--todos", action="store_true", help="todos los CLIs instalados que tienen receta, con su modelo por defecto")
    s.add_argument("--espera", type=int, default=240, help="segundos por prueba")
    s.add_argument("--con-esfuerzo", action="store_true", help="probar con el esfuerzo del asiento y no con el barato de la receta")
    s.set_defaults(funcion=cmd_probar)

    s = sub.add_parser("nueva", help="crear una mesa")
    s.add_argument("nombre")
    s.add_argument("asientos", nargs="*", help="por defecto, el elenco guardado")
    s.add_argument("--moderador", help="modelo de quien modera, para el acta y para avisar si repite familia")
    s.add_argument("--sin-voto", metavar="MOTIVO", help="el moderador no vota; por ejemplo, porque es autor del material")
    s.add_argument("--en", metavar="CARPETA", help="dónde crearla; por defecto ~/.mesa/mesas")
    s.set_defaults(funcion=cmd_nueva)

    s = sub.add_parser("expediente", help="copiar el material que van a leer los panelistas")
    s.add_argument("mesa")
    s.add_argument("rutas", nargs="+")
    s.add_argument("--ignorar-alertas", action="store_true", help="copiar aunque haya posibles secretos")
    s.add_argument("--forzar", action="store_true", help="copiar aunque sea mucho material")
    s.set_defaults(funcion=cmd_expediente)

    s = sub.add_parser("ronda", help="armar el texto de la ronda siguiente")
    s.add_argument("mesa")
    s.add_argument("--asunto", required=True, help="archivo con el asunto, escrito por el moderador")
    s.add_argument("--boleta", help="archivo TSV: id, opciones, texto. Sin boleta la ronda es abierta")
    s.add_argument("--plantilla", choices=["voto", "cierre", "abierta"])
    s.add_argument("--ignorar-alertas", action="store_true", help="armar aunque el asunto o la boleta parezcan traer un secreto")
    s.set_defaults(funcion=cmd_ronda)

    s = sub.add_parser("correr", help="correr una ronda en todos los asientos")
    s.add_argument("mesa")
    s.add_argument("--ronda", type=int)
    s.add_argument("--solo", nargs="+", metavar="ID", help="correr solo estos asientos")
    s.add_argument("--rehacer", action="store_true", help="volver a correr a quien ya respondió")
    s.add_argument("--faltantes", action="store_true", help="pedir solo las filas que faltaron")
    s.add_argument("--espera", type=int, default=1800, help="segundos por asiento")
    s.set_defaults(funcion=cmd_correr)

    s = sub.add_parser("cruce", help="contar los votos de una ronda")
    s.add_argument("mesa")
    s.add_argument("--ronda", type=int)
    s.add_argument("--ver", nargs="+", metavar="ID", help="mostrar todos los votos y motivos de estos ítems")
    s.add_argument("--tope", type=int, default=15, help="cuántas disputas mostrar")
    s.set_defaults(funcion=cmd_cruce)

    s = sub.add_parser("acta", help="resultado final")
    s.add_argument("mesa")
    s.set_defaults(funcion=cmd_acta)

    args = p.parse_args()
    signal.signal(signal.SIGTERM, al_cortar)
    signal.signal(signal.SIGINT, al_cortar)
    try:
        args.funcion(args)
    except Fallo as e:
        print(f"mesa: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
