#!/usr/bin/env python3
"""Lee alumnado/*.txt, comprueba que estan bien escritos y genera la web en _site/."""
import html
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ALUMNADO = RAIZ / "alumnado"
WEB = RAIZ / "web"
SALIDA = RAIZ / "_site"
CAMPOS = ("nombre", "github", "web", "frase")
OBLIGATORIOS = ("nombre", "github")


def leer(fichero):
    datos, errores = {}, []
    for n, linea in enumerate(fichero.read_text(encoding="utf-8").splitlines(), 1):
        if not linea.strip():
            continue
        if ":" not in linea:
            errores.append(f"linea {n}: falta los dos puntos (formato 'campo: valor')")
            continue
        campo, valor = linea.split(":", 1)
        campo = campo.strip().lower()
        if campo not in CAMPOS:
            errores.append(f"linea {n}: campo desconocido '{campo}' (validos: {', '.join(CAMPOS)})")
            continue
        datos[campo] = valor.strip()
    for campo in OBLIGATORIOS:
        if not datos.get(campo):
            errores.append(f"falta el campo obligatorio '{campo}'")
    usuario = datos.get("github", "")
    if usuario and usuario.lower() != fichero.stem.lower():
        errores.append(f"el fichero se llama '{fichero.name}' pero github es '{usuario}': deben coincidir")
    if usuario and not re.fullmatch(r"[A-Za-z0-9-]+", usuario):
        errores.append(f"'{usuario}' no es un usuario de GitHub valido")
    web = datos.get("web", "")
    if web and not web.startswith("https://"):
        errores.append("la web tiene que empezar por https://")
    return datos, errores


def tarjeta(d):
    usuario = html.escape(d["github"])
    enlaces = []
    if d.get("web"):
        enlaces.append(f'<a href="{html.escape(d["web"])}">Su web</a>')
    enlaces.append(f'<a class="github" href="https://github.com/{usuario}">GitHub</a>')
    return (
        '        <article class="tarjeta">\n'
        f'            <img src="https://github.com/{usuario}.png?size=192" alt="Foto de {usuario}">\n'
        f'            <h2>{html.escape(d["nombre"])}</h2>\n'
        f'            <p class="frase">{html.escape(d.get("frase", ""))}</p>\n'
        f'            <p class="enlaces">{" ".join(enlaces)}</p>\n'
        '        </article>'
    )


def main():
    ficheros = sorted(f for f in ALUMNADO.glob("*.txt") if not f.name.startswith("_"))
    todos, fallos = [], 0
    for f in ficheros:
        datos, errores = leer(f)
        if errores:
            fallos += 1
            print(f"ERROR en alumnado/{f.name}:")
            for e in errores:
                print(f"   - {e}")
        else:
            print(f"ok    alumnado/{f.name}")
            todos.append(datos)
    if fallos:
        print(f"\n{fallos} fichero(s) con errores. Corrigelos y vuelve a hacer push.")
        sys.exit(1)

    todos.sort(key=lambda d: (d["github"].lower() != "antvazcar", d["nombre"].lower()))
    plantilla = (WEB / "plantilla.html").read_text(encoding="utf-8")
    pagina = (plantilla
              .replace("{{TARJETAS}}", "\n".join(tarjeta(d) for d in todos))
              .replace("{{TOTAL}}", str(len(todos)))
              .replace("{{FECHA}}", datetime.now(timezone.utc).strftime("%d/%m/%Y %H:%M UTC")))
    shutil.rmtree(SALIDA, ignore_errors=True)
    SALIDA.mkdir()
    (SALIDA / "index.html").write_text(pagina, encoding="utf-8")
    shutil.copy(WEB / "estilos.css", SALIDA / "estilos.css")
    print(f"\nWeb generada en _site/ con {len(todos)} tarjeta(s).")


if __name__ == "__main__":
    main()
