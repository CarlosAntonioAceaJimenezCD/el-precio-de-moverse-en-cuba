#!/usr/bin/env python3
"""Escribe un snapshot semanal liviano del estado reproducible del proyecto.

Uso: Auxiliares/.venv-py/bin/python Auxiliares/herramientas/snapshot_semanal.py

Crea `Data/snapshots/YYYY-Www/SNAPSHOT.json` y actualiza `Data/snapshots/LATEST.json`.
El snapshot es inmutable: si la semana ya existe, no se sobrescribe. Guarda
huellas (SHA-256) de la copia compacta, los KPI, los tests y los watermarks,
no una copia completa de los Parquet; el snapshot Parquet íntegro sigue
pendiente y se documenta como tal en `Data/AUTOMATIZACION.md`.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SALIDA = ROOT / "Data/snapshots"
FUENTES = {
    "compacto_manifiesto": ROOT / "Data/analisis_rentabilidad/data/compacto/MANIFEST.json",
    "kpis": ROOT / "Data/analisis_rentabilidad/outputs/tables/kpis.csv",
    "tests": ROOT / "Data/analisis_rentabilidad/outputs/tables/tests.csv",
    "watermarks": ROOT / "Data/_state/watermarks.json",
    "referencias": ROOT / "Data/referencias.md",
}


def sha(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def main() -> None:
    ahora = datetime.now(timezone.utc)
    anio, semana, _ = ahora.isocalendar()
    clave = f"{anio}-W{semana:02d}"
    destino = SALIDA / clave
    destino.mkdir(parents=True, exist_ok=True)
    ruta = destino / "SNAPSHOT.json"
    if ruta.exists():
        print(f"snapshot {clave} ya existe; no se sobrescribe")
    else:
        huellas = {}
        for nombre, fuente in FUENTES.items():
            if fuente.exists():
                huellas[nombre] = {
                    "ruta": str(fuente.relative_to(ROOT)),
                    "sha256": sha(fuente),
                    "bytes": fuente.stat().st_size,
                }
        datos = {
            "semana": clave,
            "generado_utc": ahora.isoformat(),
            "tipo": "huellas + punteros (no copia Parquet completa)",
            "fuentes": huellas,
            "nota": "El snapshot Parquet inmutable completo sigue pendiente; ver Data/AUTOMATIZACION.md §5.",
        }
        ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"snapshot {clave} escrito: {ruta.relative_to(ROOT)}")
    (SALIDA / "LATEST.json").write_text(
        json.dumps({"semana": clave, "ruta": str(ruta.relative_to(ROOT))}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
