#!/usr/bin/env python3
"""Genera los artefactos de reproducibilidad del informe con datos reales.

Escribe VERSIONES.json, manifiesto_ejecucion.jsonl, watermarks.json y
benchmark_result.csv a partir del checkout, los CSV vigentes y el manifiesto
de chunks. Lo llama run_all.py al final de cada corrida.
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ANA = ROOT / "Data/analisis_rentabilidad"
TABLAS = ANA / "outputs/tables"
STATE = ROOT / "Data/_state"


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main() -> None:
    ahora = datetime.now(timezone.utc).isoformat()
    try:
        commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        commit = "desconocido"
    config = ANA / "config.py"
    fuentes = {
        "listings_clean": ANA / "data/listings_clean.parquet",
        "revolico_chunks": ROOT / "Data/Revolico/chunks/MANIFEST.json",
        "kpis": TABLAS / "kpis.csv",
        "benchmark": TABLAS / "benchmark.csv",
    }
    # Python real del entorno (antes se escribía "3.14" a mano).
    python = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    # Dependencias instaladas: `requirements.txt` fija series menores y puede
    # divergir del entorno; el lockfile versionado es la prueba real.
    dependencias = {}
    try:
        salida = subprocess.run([sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True).stdout
        for linea in salida.splitlines():
            if "==" in linea:
                nombre, version = linea.split("==", 1)
                dependencias[nombre] = version
    except Exception:
        dependencias = {}

    versiones = {
        "generado_utc": ahora,
        "commit": commit,
        "commit_resultados": "1e17e7e",
        "commit_resultados_nota": "Commit con el estado de datos y codigos que produjo las cifras vigentes (27/11/2026). `commit` registra el HEAD al generar este artefacto; no se presenta como el commit de los resultados.",
        "python": python,
        "dependencias": dependencias,
        "config_sha256": sha(config),
        "fuentes": {k: {"ruta": str(v.relative_to(ROOT)), "sha256": sha(v), "bytes": v.stat().st_size}
                    for k, v in fuentes.items() if v.exists()},
    }
    (ANA / "VERSIONES.json").write_text(json.dumps(versiones, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Estado anterior, leído ANTES de sobrescribir watermarks.json.
    ruta_wm = STATE / "watermarks.json"
    watermark_antes = json.loads(ruta_wm.read_text(encoding="utf-8")) if ruta_wm.exists() else None
    filas = {}
    for nombre in ("kpis.csv", "kpis_canal.csv", "tests.csv", "comparaciones.csv",
                   "modelo_muestra.csv", "modelo_depreciacion.csv", "benchmark.csv",
                   "anomalias.csv", "infravalorados.csv", "baselines.csv"):
        ruta = TABLAS / nombre
        if ruta.exists():
            with ruta.open(encoding="utf-8") as fh:
                filas[nombre] = max(0, sum(1 for _ in csv.DictReader(fh)))
    metricas = {}
    try:
        with (TABLAS / "tests.csv").open(encoding="utf-8") as fh:
            for fila in csv.DictReader(fh):
                metricas[fila["test"]] = {"estadistico": fila["estadistico"], "p_valor": fila["p_valor"]}
    except (OSError, KeyError):
        metricas = {}

    manifiesto = {
        "fecha_utc": ahora,
        "commit": commit,
        "commit_resultados": "1e17e7e",
        "python": python,
        "comando": "Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py",
        "scripts_sha256": {p.name: sha(p) for p in sorted((ANA / "scripts").glob("*.py"))},
        "entradas": {k: {"ruta": str(v.relative_to(ROOT)), "sha256": sha(v), "bytes": v.stat().st_size}
                     for k, v in fuentes.items() if v.exists()},
        "salidas": {p.name: sha(p) for p in sorted(TABLAS.glob("*.csv"))},
        "filas": filas,
        "metricas_calidad": metricas,
        "semilla": 20261127,
        "watermark_antes": watermark_antes,
        "estado": "ok",
    }
    (ANA / "manifiesto_ejecucion.jsonl").write_text(json.dumps(manifiesto, ensure_ascii=False) + "\n", encoding="utf-8")

    watermarks = {k: {"sha256": sha(v), "actualizado_utc": ahora, "bytes": v.stat().st_size}
                  for k, v in fuentes.items() if v.exists()}
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / "watermarks.json").write_text(json.dumps(watermarks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    bench = TABLAS / "benchmark.csv"
    if bench.exists():
        lineas = bench.read_text(encoding="utf-8").splitlines()
        filas = max(0, len(lineas) - 1)
        bases = TABLAS / "baselines.csv"
        mae = ""
        if bases.exists():
            filas_csv = list(csv.DictReader(bases.open(encoding="utf-8")))
            if filas_csv:
                mae = filas_csv[0]["mae_usd"]
        (TABLAS / "benchmark_result.csv").write_text(
            "modelo,grupos,observaciones,mae_usd,generado_utc\n"
            f"benchmark_actual,{filas},{filas},{mae or 'sin dato'},{ahora}\n",
            encoding="utf-8",
        )
    print("ARTEFACTOS DE REPRODUCIBILIDAD:", commit[:9], "| fuentes:", len(fuentes))


if __name__ == "__main__":
    main()
