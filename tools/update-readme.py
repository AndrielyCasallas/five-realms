#!/usr/bin/env python3
"""Regenera la sección de paquetes del README a partir de packages/*.txt.

Uso:  python3 tools/update-readme.py

Reemplaza lo que hay entre <!-- PACKAGES:START --> y <!-- PACKAGES:END -->.
Formato de las listas:
    # ── Sección ──────        → subtítulo
    paquete   # descripción    → fila (si la descripción empieza con "AUR ·" se marca como AUR)
"""
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "packages"
README = ROOT / "README.md"
START, END = "<!-- PACKAGES:START -->", "<!-- PACKAGES:END -->"

FILES = [
    ("base.txt", "🖥️ Escritorio", "base", "Hyprland, barra, terminal, fuentes, audio y utilidades."),
    ("dev.txt", "💻 Desarrollo", "dev", "Editores, lenguajes, contenedores y herramientas de terminal."),
    ("apps.txt", "🎧 Aplicaciones", "apps", "Música, comunicación, productividad, diseño y juegos."),
]


def repo_packages():
    """Paquetes de los repos oficiales (pacman -Slq); None si no hay pacman."""
    if not shutil.which("pacman"):
        return None
    out = subprocess.run(["pacman", "-Slq"], capture_output=True, text=True).stdout.split()
    return set(out)


REPO = repo_packages()


def parse(path):
    """Devuelve [(sección, [(nombre, desc, aur, nuevo), ...]), ...]."""
    sections, current = [], None
    for line in path.read_text().splitlines():
        m = re.match(r"#\s*──\s*(.+?)\s*─", line)
        if m:
            current = (m.group(1), [])
            sections.append(current)
            continue
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        name, _, desc = line.partition("#")
        name, desc = name.strip(), desc.strip()
        aur = desc.startswith("AUR") if REPO is None else name not in REPO
        desc = re.sub(r"^AUR\s*·\s*", "", desc)
        new = "(nuevo)" in desc
        desc = desc.replace("(nuevo)", "").strip()
        if current is None:
            current = ("General", [])
            sections.append(current)
        current[1].append((name, desc, aur, new))
    return sections


def table(rows, kind="pkg"):
    out = ["| Paquete | Descripción | Origen |", "|---|---|---|"] if kind == "pkg" else \
          ["| Extensión | Descripción |", "|---|---|"]
    for name, desc, aur, new in rows:
        badge = " 🆕" if new else ""
        if kind == "pkg":
            out.append(f"| `{name}`{badge} | {desc} | {'AUR' if aur else 'oficial'} |")
        else:
            out.append(f"| `{name}`{badge} | {desc} |")
    return out


def build():
    lines = []
    parsed = {f: parse(PKG / f) for f, *_ in FILES}
    total = lambda f: sum(len(r) for _, r in parsed[f])
    aur = lambda f: sum(1 for _, r in parsed[f] for x in r if x[2])
    new = lambda f: sum(1 for _, r in parsed[f] for x in r if x[3])
    npm = parse(PKG / "npm-global.txt")
    ext = parse(PKG / "vscode-extensions.txt")

    lines += ["| Lista | Paquetes | De AUR | 🆕 Nuevos | Instalar |", "|---|---|---|---|---|"]
    for f, title, key, _ in FILES:
        lines.append(f"| [{title}](#pkg-{key}) "
                     f"| {total(f)} | {aur(f)} | {new(f)} | `./install.sh --deps {key}` |")
    lines.append(f"| npm global | {sum(len(r) for _, r in npm)} | – | – | incluido en `dev` |")
    lines.append(f"| Extensiones VS Code | {sum(len(r) for _, r in ext)} | – | "
                 f"{sum(1 for _, r in ext for x in r if x[3])} | incluido en `dev` |")
    lines += ["", "🆕 = no lo tenía instalado, lo añadí para tener un entorno completo.", ""]

    for f, title, key, intro in FILES:
        lines += [f'<a id="pkg-{key}"></a>', "", f"### {title}", "", f"{intro} — `packages/{f}` · `./install.sh --deps {key}`", ""]
        for sec, rows in parsed[f]:
            lines += [f"#### {sec}", ""] + table(rows) + [""]

    lines += ["### 📦 Globales de npm", "", "Se instalan en `~/.local` (sin sudo) — `packages/npm-global.txt`", ""]
    for _, rows in npm:
        lines += table(rows) + [""]

    n = sum(len(r) for _, r in ext)
    lines += ["### 🧩 Extensiones de VS Code", "", "`packages/vscode-extensions.txt`", "",
              "<details>", f"<summary>Ver las {n} extensiones</summary>", ""]
    for _, rows in ext:
        lines += table(rows, kind="ext")
    lines += ["", "</details>"]
    return "\n".join(lines)


def main():
    text = README.read_text()
    if START not in text or END not in text:
        raise SystemExit(f"No encuentro los marcadores {START} / {END} en README.md")
    pre, rest = text.split(START, 1)
    _, post = rest.split(END, 1)
    README.write_text(f"{pre}{START}\n{build()}\n{END}{post}")
    print("README.md actualizado")


if __name__ == "__main__":
    main()
