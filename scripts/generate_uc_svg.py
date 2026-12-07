#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vytvoří obě SVG varianty UML diagramu StudentFlow ze zdroje .puml.

Potřebuje Python 3 a Graphviz (neato) v PATH.
Pouze lokální čtení/zápis souborů: nekomunikuje s GitHubem.
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY = ROOT / "documents" / "INCEPTION"
SOURCE = DIRECTORY / "StudentFlow_UC.puml"
LIGHT = DIRECTORY / "StudentFlow_UC_light.svg"
DARK = DIRECTORY / "StudentFlow_UC_dark.svg"

EXPECTED = {
    *(f"Clen->UC{i:02d}" for i in [12, 2, 6, 7, 8, 11, 1, 3, 4, 5]),
    *(f"Vyucujici->UC{i:02d}" for i in [12, 2, 6, 7, 8, 11]),
    *(f"Vedouci->UC{i:02d}" for i in [9, 10, 13, 14]),
}


def compile_dot() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    match = re.fullmatch(r"\s*@startdot\s*\n(.*?)\n@enddot\s*", text, re.S)
    if match is None:
        raise ValueError(f"Nesprávný PlantUML @startdot soubor: {SOURCE}")
    dot = match.group(1) + "\n"
    try:
        result = subprocess.run(
            ["neato", "-n2", "-Tsvg"],
            input=dot,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
    except FileNotFoundError as e:
        raise RuntimeError("Nainstaluj Graphviz a přidej program neato do PATH.") from e
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Graphviz nedokázal vykreslit diagram:\n{e.stderr}") from e
    return result.stdout


def route_connections(svg: str) -> str:
    """Přivede každou vazbu mimo ostatní UC a napojí ji na obvod cílové elipsy."""
    cases = {}
    for match in re.finditer(r'<g id="node\d+" class="node">(.*?)</g>', svg, re.S):
        block = match.group(1)
        name = re.search(r"<title>(.*?)</title>", block, re.S)
        ellipse = re.search(
            r'<ellipse [^>]*cx="([^"]+)" cy="([^"]+)" rx="([^"]+)"', block
        )
        if name and ellipse and re.fullmatch(r"UC\d{2}", name.group(1)):
            x, y, radius = (float(v) for v in ellipse.groups())
            cases[name.group(1)] = (x, y, radius)
    if len(cases) != 14:
        raise ValueError(f"Očekáváno 14 UC, získáno: {len(cases)}")

    found = set()

    def replacement(match: re.Match[str]) -> str:
        a, title, b, d, z = match.groups()
        relation = html.unescape(title)
        if relation == "Vedouci->Clen":
            return match.group(0)  # specializace rolí zůstává s UML šipkou
        if relation not in EXPECTED:
            raise ValueError(f"Neznámá vazba: {relation}")
        found.add(relation)
        actor, case = relation.split("->")
        start = re.search(r"^M(-?[\d.]+),(-?[\d.]+)", d)
        if not start:
            raise ValueError(f"Vazba nemá počáteční souřadnice: {relation}")
        x0, y0 = (float(v) for v in start.groups())
        x, y, radius = cases[case]
        if actor == "Vyucujici":
            lane, x1 = 1226.0, x + radius
            path = (
                f"M{x0:.2f},{y0:.2f} "
                f"C{x0-67:.2f},{y0:.2f} {lane:.2f},{y:.2f} {lane:.2f},{y:.2f} "
                f"L{x1:.2f},{y:.2f}"
            )
        else:
            lane, x1 = (548.0 if actor == "Clen" else 540.0), x-radius
            path = (
                f"M{x0:.2f},{y0:.2f} "
                f"C{x0+76:.2f},{y0:.2f} {lane:.2f},{y:.2f} {lane:.2f},{y:.2f} "
                f"L{x1:.2f},{y:.2f}"
            )
        return a + title + b + path + z

    pattern = (
        r'(<g id="edge\d+" class="edge">\s*<title>)'
        r'(.*?)'
        r'(</title>\s*<path[^>]*\bd=")'
        r'(.*?)'
        r'("\s*/>\s*</g>)'
    )
    svg = re.sub(pattern, replacement, svg, flags=re.S)
    if found != EXPECTED:
        raise ValueError(f"Vazby nesouhlasí. Chybí: {sorted(EXPECTED-found)}")
    return svg


def background(svg: str) -> str:
    """Průhledné okolí, šedomodrý box systému až POD spojnicemi."""
    svg = re.sub(
        r'(<g id="graph0".*?<polygon )fill="#ffffff"',
        r'\1fill="none"',
        svg,
        count=1,
        flags=re.S,
    )
    pattern = r'(<!-- System -->\s*<g id="node1" class="node">.*?</g>)'
    match = re.search(pattern, svg, re.S)
    if not match:
        raise ValueError("Nenašel jsem systémový rámeček.")
    system = match.group(1).replace('<path fill="none"', '<path fill="#E6ECF3"')
    svg = svg[:match.start()] + svg[match.end():]
    marker = "<!-- Clen&#45;&gt;UC12 -->"
    if marker not in svg:
        raise ValueError("Nenalezena první vazba.")
    svg = svg.replace(marker, system + "\n" + marker, 1)
    return svg


def dark_version(svg: str) -> str:
    """Tmavá verze mění jen popisky aktérů a dědičnost rolí.

    Barvy všech 14 bublin a 20 vazeb na UC se vůbec nemění.
    """
    for number in (6, 7, 8):
        pattern = rf'(<g id="node{number}" class="node">.*?</g>)'
        match = re.search(pattern, svg, re.S)
        if not match:
            raise ValueError(f"Chybí aktér node{number}.")
        fixed = match.group(1).replace('#24476c', '#BFD8EE')
        svg = svg[:match.start()] + fixed + svg[match.end():]
    # Dědičnost je 21. vazba, není asociací s žádným UC.
    for pattern, old, new in [
        (r'(<g id="edge21" class="edge">.*?</g>)', '#4c6687', '#8CB8D9'),
        (r'(<g id="node23" class="node">.*?</g>)', '#4c6687', '#A9C9E3'),
    ]:
        match = re.search(pattern, svg, re.S)
        if not match:
            raise ValueError("Chybí prvek dědičnosti rolí.")
        fixed = match.group(1).replace(old, new)
        svg = svg[:match.start()] + fixed + svg[match.end():]
    return svg


def validate(svg: str) -> None:
    ElementTree.fromstring(svg.encode("utf-8"))
    assert len(re.findall(r'<g id="edge\d+"', svg)) == 21
    assert len(re.findall(r'<g id="node\d+"', svg)) == 23
    assert all(f"<title>UC{i:02d}</title>" in svg for i in range(1, 15))
    assert 'fill="#E6ECF3"' in svg
    assert svg.index("<!-- System -->") < svg.index("<!-- Clen&#45;&gt;UC12 -->")


def main() -> None:
    base = compile_dot()
    base = route_connections(base)
    light = background(base)
    dark = dark_version(light)
    for path, svg in [(LIGHT, light), (DARK, dark)]:
        validate(svg)
        path.write_text(svg, encoding="utf-8")
        print(f"Vytvořeno: {path.relative_to(ROOT)}")
    print("Kontrola OK: 14 UC, 3 aktéři, 20 vazeb a dědičnost rolí.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError) as error:
        print(f"Chyba: {error}", file=sys.stderr)
        sys.exit(1)
