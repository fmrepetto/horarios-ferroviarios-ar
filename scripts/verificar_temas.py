#!/usr/bin/env python3
"""Verifica que cada tema de sitio/temas/ defina todas las variables que usa el sitio.

La lista de variables obligatorias sale de temas/predeterminado.css.
También avisa si estilos.css o index.html usan una variable que ningún tema define.

Uso:
    python3 scripts/verificar_temas.py
"""
import re, sys
from pathlib import Path

SITIO = Path(__file__).resolve().parent.parent / "sitio"
TEMAS = SITIO / "temas"
DEFINE = re.compile(r"^\s*(--[a-z0-9-]+)\s*:", re.M)
USA = re.compile(r"var\((--[a-z0-9-]+)")


def definidas(archivo: Path) -> set[str]:
    texto = re.sub(r"/\*.*?\*/", "", archivo.read_text(encoding="utf-8"), flags=re.S)
    return set(DEFINE.findall(texto))


def main() -> int:
    obligatorias = definidas(TEMAS / "predeterminado.css")
    errores = []

    for archivo in ("estilos.css", "index.html"):
        for var in sorted(set(USA.findall((SITIO / archivo).read_text(encoding="utf-8"))) - obligatorias):
            errores.append(f"{archivo} usa {var}, que no está en temas/predeterminado.css")

    for tema in sorted(TEMAS.glob("*.css")):
        if not re.fullmatch(r"[a-z0-9-]+\.css", tema.name):
            errores.append(f"{tema.name}: el nombre debe ir en minúsculas, sin espacios ni acentos")
        faltan = obligatorias - definidas(tema)
        if faltan:
            errores.append(f"{tema.name}: faltan {', '.join(sorted(faltan))}")
        else:
            print(f"ok  {tema.name}")

    for e in errores:
        print(f"ERROR  {e}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
