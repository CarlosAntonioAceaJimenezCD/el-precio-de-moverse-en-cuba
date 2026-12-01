#!/usr/bin/env python3
"""Verifica que los apoyos visuales estén integrados y sus rutas sean válidas."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]
FUENTE = ROOT / "Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md"
SITE = ROOT / "site"
BASE = "/el-precio-de-moverse-en-cuba/"
ESPERADOS = {f"{i:02d}_{n}.html" for i, n in enumerate(
    ["precios", "anios", "marcas", "tiers", "km_precio", "edad_precio"], 1)}


def test_integrados():
    t = FUENTE.read_text(encoding="utf-8")
    assert t.count('??? info "Cuadro') >= 5, "los cuadros no están desplegables"
    assert "??? tip" in t, "los gráficos no están desplegables"
    assert "*Apoyo: [Cuadro" not in t, "quedaron apuntadores viejos al apéndice"
    assert "## Anexo: cuadros y gráficos" in t, "debe quedar el índice puente"


def test_rutas():
    if not (SITE / "graficos/index.html").exists():
        return  # sitio no construido en este entorno
    visitados = set()
    rotas = []
    for pagina in list(SITE.glob("historia/**/index.html")) + [SITE / "index.html", SITE / "graficos/index.html"]:
        texto = pagina.read_text(encoding="utf-8")
        for ref in re.findall(r'(?:href|src)="([^"]+)"', texto):
            u = urlsplit(ref)
            if u.scheme or u.netloc or u.query or u.fragment or not ref.endswith(".html"):
                continue
            dest = urljoin(BASE + str(pagina.relative_to(SITE)).replace("index.html", ""), ref)
            if not dest.startswith(BASE):
                continue
            archivo = SITE / dest[len(BASE):]
            if not archivo.is_file():
                rotas.append(f"{pagina.relative_to(SITE)}: {ref}")
            if archivo.parent.name == "graficos":
                visitados.add(archivo.name)
    assert not rotas, rotas
    assert visitados == ESPERADOS, (visitados, ESPERADOS)


def main():
    test_integrados()
    print("OK test_integrados")
    test_rutas()
    print("OK test_rutas")
    print("2 pruebas superadas")


if __name__ == "__main__":
    main()
