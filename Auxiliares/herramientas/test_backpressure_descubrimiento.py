#!/usr/bin/env python3
"""El descubridor devuelve el control cuando la cola está llena, sin red."""
from __future__ import annotations

import importlib.util
import sqlite3
import sys
import tempfile
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PIPELINE = ROOT / "Auxiliares/herramientas/scrape_revolico_pipeline.py"


def main() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)

        sr = types.ModuleType("scrape_revolico")
        def sin_red(*args, **kwargs):
            raise AssertionError("no se debe descargar con la cola llena")
        sr.get_html = sin_red
        sr.state_from = lambda html: {}
        sr.now = lambda: "2026-12-02T00:00:00+00:00"
        sr.SEARCH = "http://ejemplo/{page}"
        sr.OUT = base
        sr.DB = base / "revolico.sqlite"
        sys.modules["scrape_revolico"] = sr

        lr = types.ModuleType("limpiar_revolico")
        lr.clasificar_enlace = lambda titulo: (False, "stub")
        sys.modules["limpiar_revolico"] = lr

        db = types.ModuleType("db_chunks")
        db.ensure_db = lambda manifest, destino: None
        sys.modules["db_chunks"] = db

        ar = types.ModuleType("actualizar_revolico")
        ar.split_database = lambda: {"partes": []}
        ar.update_report = lambda estado: None
        sys.modules["actualizar_revolico"] = ar

        especificacion = importlib.util.spec_from_file_location("pipeline_prueba", PIPELINE)
        modulo = importlib.util.module_from_spec(especificacion)
        especificacion.loader.exec_module(modulo)

        modulo.QUEUE_DB = base / "pipeline.sqlite"
        modulo.MAX_EN_VUELO = 50
        modulo.init_queues()

        conexion = sqlite3.connect(modulo.QUEUE_DB)
        for indice in range(50):
            conexion.execute(
                """INSERT INTO url_queue
                   (path, status, discovered_at, es_auto_candidato)
                   VALUES (?, 'pending', '2026-12-02T00:00:00+00:00', 1)""",
                (f"/anuncio-{indice}",),
            )
        conexion.commit()
        conexion.close()

        assert modulo.en_vuelo(modulo.conn_queue()) == 50
        modulo.discover(1, parar_si_lleno=True)
        print("OK: descubridor se detiene con la cola llena")


if __name__ == "__main__":
    main()
