"""Revisión automática de un Pull Request (Ruta Local).

Automatiza la "Lista de revisión del admin" de documentacion/PLAN_PRUEBAS.md.
Solo usa la librería estándar. Uso:

    python .github/scripts/revisar_pr.py [REF_BASE]

REF_BASE (opcional, ej. origin/main) sirve para listar los archivos que cambia
el PR y buscar secretos solo en ellos. Sin REF_BASE se revisa todo el repo.

Sale con código 1 si hay errores. Las advertencias no bloquean.
"""
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parents[2]
EN_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"

# Nada de esto debe entrar al repositorio (ver .gitignore y PLAN_PRUEBAS.md)
PROHIBIDOS = [
    (re.compile(r"(^|/)(respaldos|trabajo)/"), "carpeta generada por herramientas.py; el respaldo va a Drive"),
    (re.compile(r"\.zip$", re.I), "los ZIP de respaldo van a Drive, no a GitHub"),
    (re.compile(r"\.pdf$", re.I), "el material en PDF va a Drive, no a GitHub"),
    (re.compile(r"(^|/)\.env$|\.(key|pem)$", re.I), "posible archivo de credenciales"),
]

# docs/ es lo único que se publica: solo archivos de un sitio estático
DOCS_PERMITIDOS = {".html", ".css", ".js", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico"}
DOCS_OBLIGATORIOS = ["docs/index.html", "docs/styles.css", "docs/.nojekyll"]

SECRETOS = [
    (re.compile(r"ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|gh[ousr]_[A-Za-z0-9]{30,}"), "token de GitHub"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "clave de AWS"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "clave de API de Google"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "llave privada"),
    (re.compile(r"(?i)(password|contraseña|passwd)\s*[:=]\s*['\"]?[^\s'\"<>]{6,}"), "contraseña escrita en el archivo"),
]

TAM_MAX_IMAGEN = 5 * 1024 * 1024  # 5 MB

errores, avisos, correctos = [], [], []


def anotar(lista, tipo, mensaje, archivo=None, linea=None):
    lista.append((archivo, linea, mensaje))
    if EN_ACTIONS:
        ubic = ""
        if archivo:
            ubic = f" file={archivo}" + (f",line={linea}" if linea else "")
        print(f"::{tipo}{ubic}::{mensaje}")
    else:
        donde = f"{archivo}:{linea} " if linea else (f"{archivo} " if archivo else "")
        print(f"[{tipo.upper()}] {donde}{mensaje}")


def error(msg, archivo=None, linea=None):
    anotar(errores, "error", msg, archivo, linea)


def aviso(msg, archivo=None, linea=None):
    anotar(avisos, "warning", msg, archivo, linea)


def git(*args):
    return subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8").stdout


def archivos_del_repo():
    return [l for l in git("ls-files", "-z").split("\0") if l]


def archivos_cambiados(base):
    salida = git("diff", "--name-only", "--diff-filter=ACMR", "-z", f"{base}...HEAD")
    return [l for l in salida.split("\0") if l]


def revisar_prohibidos(archivos):
    malos = 0
    for f in archivos:
        for patron, motivo in PROHIBIDOS:
            if patron.search(f):
                error(f"Archivo que no debe estar en el repositorio: {motivo}.", f)
                malos += 1
                break
    if not malos:
        correctos.append("No hay ZIP, PDF, `respaldos/`, `trabajo/` ni archivos de credenciales.")


def revisar_docs(archivos):
    en_docs = [f for f in archivos if f.startswith("docs/")]
    ok = True
    for f in DOCS_OBLIGATORIOS:
        if f not in en_docs:
            error(f"Falta {f}: sin este archivo el sitio publicado se rompe.", f)
            ok = False
    for f in en_docs:
        nombre = Path(f).name
        if nombre == ".nojekyll":
            continue
        if Path(f).suffix.lower() not in DOCS_PERMITIDOS:
            error("docs/ se publica tal cual: este tipo de archivo no debe quedar público.", f)
            ok = False

    indice = RAIZ / "docs/index.html"
    if indice.exists():
        html = indice.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"<link[^>]+href=[\"']styles\.css[\"']", html, re.I):
            error("index.html no enlaza styles.css: el sitio se vería sin estilos.", "docs/index.html")
            ok = False
        if not re.search(r"<title>[^<]+</title>", html, re.I):
            aviso("index.html no tiene <title>.", "docs/index.html")
        version = re.search(r"Versión\s+(\d+)", html)
        pie = re.search(r"\bv\d+\.\d+\.\d+\b", html)
        if not version:
            aviso("index.html no muestra el texto 'Versión N'.", "docs/index.html")
        if not pie:
            aviso("El pie de index.html no tiene la marca de versión vX.Y.Z.", "docs/index.html")
        visible = (version.group(0) if version else "sin 'Versión N'") + (f" · {pie.group(0)}" if pie else "")
        if ok:
            correctos.append(f"`docs/` está completa y solo tiene archivos publicables ({visible}).")
        # Rutas locales que apuntan fuera de docs/ no existirán en Pages
        for m in re.finditer(r"(?:href|src)=[\"']([^\"'#?]+)", html, re.I):
            destino = m.group(1)
            if re.match(r"^(https?:|mailto:|data:|//)", destino):
                continue
            if not (RAIZ / "docs" / destino.lstrip("/")).exists():
                error(f"index.html enlaza '{destino}', que no existe en docs/.", "docs/index.html")


def revisar_enlaces_md(archivos):
    rotos = 0
    for f in archivos:
        if not f.lower().endswith(".md"):
            continue
        ruta = RAIZ / f
        if not ruta.exists():
            continue
        for n, linea in enumerate(ruta.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in re.finditer(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)", linea):
                destino = m.group(1)
                if re.match(r"^(https?:|mailto:|#)", destino):
                    continue
                destino = unquote(destino.split("#")[0])
                if not destino:
                    continue
                if not (ruta.parent / destino).resolve().exists():
                    error(f"Enlace roto: '{destino}' no existe (¿nombre mal escrito o imagen sin subir?).", f, n)
                    rotos += 1
    if not rotos:
        correctos.append("Todos los enlaces e imágenes de los archivos `.md` existen.")


def revisar_imagenes(archivos):
    for f in archivos:
        if Path(f).suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"}:
            p = RAIZ / f
            if p.exists() and p.stat().st_size > TAM_MAX_IMAGEN:
                aviso(f"Imagen de {p.stat().st_size / 1048576:.1f} MB: conviene recortarla o comprimirla.", f)


def revisar_secretos(archivos):
    hallados = 0
    for f in archivos:
        p = RAIZ / f
        if not p.is_file() or p.stat().st_size > 2 * 1024 * 1024:
            continue
        try:
            texto = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # binario (imágenes)
        for n, linea in enumerate(texto.splitlines(), 1):
            for patron, que in SECRETOS:
                if patron.search(linea):
                    error(f"Parece haber un {que}. Bórralo y, si era real, revócalo de inmediato.", f, n)
                    hallados += 1
    if not hallados:
        correctos.append("No se encontraron tokens, llaves ni contraseñas en los archivos revisados.")


def resumen(cambiados):
    lineas = ["## Revisión automática del PR", ""]
    if cambiados is not None:
        toca_docs = any(f.startswith("docs/") for f in cambiados)
        lineas += [f"**Archivos que cambia el PR:** {len(cambiados)}", ""]
        lineas += [f"- `{f}`" for f in cambiados[:50]]
        if len(cambiados) > 50:
            lineas.append(f"- … y {len(cambiados) - 50} más")
        lineas.append("")
        if toca_docs:
            lineas += ["> ⚠️ **Este PR cambia `docs/`, es decir, lo que ve el público.** "
                       "Después del merge: esperar *Actions* ✅ y verificar el sitio en ventana privada.", ""]
    lineas += [f"- ✅ {c}" for c in correctos]
    lineas += [f"- ⚠️ {(f'`{a}`: ' if a else '')}{m}" for a, _, m in avisos]
    lineas += [f"- ❌ {(f'`{a}`' + (f' (línea {l})' if l else '') + ': ' if a else '')}{m}" for a, l, m in errores]
    lineas += ["", "**Resultado:** " + ("❌ hay errores que corregir antes de aprobar." if errores
                                       else "✅ listo para la revisión humana.")]
    texto = "\n".join(lineas) + "\n"
    destino = os.environ.get("GITHUB_STEP_SUMMARY")
    if destino:
        with open(destino, "a", encoding="utf-8") as fh:
            fh.write(texto)
    else:
        print("\n" + texto)


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else None
    todos = archivos_del_repo()
    cambiados = archivos_cambiados(base) if base else None

    revisar_prohibidos(todos)
    revisar_docs(todos)
    revisar_enlaces_md(todos)
    revisar_imagenes(cambiados if cambiados is not None else todos)
    revisar_secretos(cambiados if cambiados is not None else todos)
    resumen(cambiados)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
