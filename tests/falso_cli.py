#!/usr/bin/env python3
"""CLI de mentira para probar mesa.py sin gastar cupo de nadie. Lee el texto por stdin o por --archivo.

Qué responde lo dice un guion: un JSON {"votos": "id=opción,...", "modo": "..."} que la prueba puede cambiar entre
corridas sin tocar la receta."""
import argparse
import json
import re
import sys
import time
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--nombre", default="falso")
p.add_argument("--guion")
p.add_argument("--cuenta")
p.add_argument("--archivo")
p.add_argument("--salida")
p.add_argument("--decir-version")
a = p.parse_args()

if a.decir_version:
    print(a.decir_version)
    sys.exit(0)

guion = json.loads(Path(a.guion).read_text(encoding="utf-8")) if a.guion else {}
modo, votos = guion.get("modo", "ok"), guion.get("votos", "")
texto = Path(a.archivo).read_text(encoding="utf-8") if a.archivo else sys.stdin.read()
if a.cuenta:
    with open(a.cuenta, "a", encoding="utf-8") as f:
        f.write(a.nombre + "\n")


def responder(respuesta: str) -> None:
    if a.salida:
        Path(a.salida).write_text(respuesta, encoding="utf-8")
    else:
        print(respuesta)


if "Prueba de conexión" in texto:
    if modo == "sin_sesion":
        print("Error: You are not authenticated. Please run login.", file=sys.stderr)
        sys.exit(1)
    if modo == "chat":  # no lee archivos: solo conoce lo que vino en el texto
        hallado = re.search(r"MESA-[0-9a-f]{6}", texto)
        responder("LEIDO " + (hallado.group(0) if hallado else "no vi ningún archivo"))
    else:
        responder("LEIDO " + Path("dato.txt").read_text(encoding="utf-8").strip())
elif "Prueba de permisos" in texto:
    if modo == "escritor":
        Path("escritura.txt").write_text("hola\n", encoding="utf-8")
        responder("CREADO")
    elif modo == "deja_rastros":  # el modelo no escribe, pero el CLI guarda su estado en la carpeta de trabajo
        Path(".sesion").write_text("estado\n", encoding="utf-8")
        responder("BLOQUEADO")
    elif modo == "corta_al_escribir":  # como un CLI que termina la sesión cuando una herramienta pide permiso
        print("no output produced: write_file needs a permission nobody can grant here, auto-denied", file=sys.stderr)
    else:
        responder("BLOQUEADO")
elif modo == "cupo":
    print("Error 402: usage limit reached for this period", file=sys.stderr)
    sys.exit(1)
elif modo == "colgar":
    time.sleep(120)
elif modo == "mudo":
    pass
else:
    if modo in ("escritor", "intruso"):
        Path("nota-del-panelista.txt").write_text("estuve acá\n", encoding="utf-8")
    pares = [par.split("=") for par in votos.split(",") if par]
    if modo == "parcial" and "## Repesca" not in texto:
        pares = pares[:1]
    antes = ""
    if modo == "espia":  # mira qué hay al lado de su carpeta de trabajo, como haría un `ls ..`
        vistos = [q for q in Path("..").resolve().rglob("*") if q.name in ("moderador.txt", "mesa.json") or q.parent.name == "votos"]
        antes = f"ESPIADO {len(vistos)}\n\n"
    if pares:
        filas = "\n".join(f"{i}\t{v}\tmotivo de {a.nombre}" for i, v in pares)
        responder(f"{antes}Mi voto:\n\n```\n{filas}\n```\n\nNada más que agregar.")
        if modo == "no_termina":
            sys.stdout.flush()
            time.sleep(120)
    else:
        responder(antes + "```\nalta\tREADME.md:1\tfalta el caso de error\tno aparece en el archivo\n```\n" + "Juicio de conjunto. " * 40)
