#!/usr/bin/env python3
"""Prueba de la contrapresión del pipeline de Revolico (sin pytest).

Verifica que `en_vuelo` cuenta solo lo pendiente de commitear y que
`esperar_hueco` bloquea mientras haya más anuncios de los permitidos.
"""
from __future__ import annotations

import sqlite3
import tempfile
import threading
import time
from pathlib import Path

import scrape_revolico_pipeline as p


def preparar(ruta: Path) -> sqlite3.Connection:
    c = sqlite3.connect(ruta, timeout=5)
    c.executescript(
        """
        CREATE TABLE url_queue (path TEXT PRIMARY KEY, status TEXT, es_auto_candidato INT);
        CREATE TABLE download_queue (id TEXT PRIMARY KEY, status TEXT);
        CREATE TABLE process_queue (id TEXT PRIMARY KEY, status TEXT);
        """
    )
    return c


def test_conteo():
    with tempfile.TemporaryDirectory() as d:
        ruta = Path(d) / "q.sqlite"
        c = preparar(ruta)
        c.execute("INSERT INTO url_queue VALUES ('/a','pending',1)")
        c.execute("INSERT INTO url_queue VALUES ('/b','pending',0)")
        c.execute("INSERT INTO url_queue VALUES ('/c','downloading',1)")
        c.execute("INSERT INTO url_queue VALUES ('/d','done',1)")
        c.execute("INSERT INTO download_queue VALUES ('a','pending')")
        c.execute("INSERT INTO process_queue VALUES ('a','pending')")
        c.commit()
        p.QUEUE_DB = ruta
        p.conn_queue = lambda: sqlite3.connect(ruta, timeout=5)
        assert p.en_vuelo(p.conn_queue()) == 4, p.en_vuelo(p.conn_queue())
        c.close()


def test_espera_y_liberacion():
    with tempfile.TemporaryDirectory() as d:
        ruta = Path(d) / "q.sqlite"
        c = preparar(ruta)
        for i in range(6):
            c.execute("INSERT INTO process_queue VALUES (?, 'pending')", (str(i),))
        c.commit()
        c.close()
        p.QUEUE_DB = ruta
        p.conn_queue = lambda: sqlite3.connect(ruta, timeout=5)
        p.MAX_EN_VUELO = 5
        p.STOP.clear()
        liberado = threading.Event()
        resultado = {}

        def liberar():
            time.sleep(1.2)
            c2 = sqlite3.connect(ruta, timeout=5)
            c2.execute("UPDATE process_queue SET status='committed'")
            c2.commit(); c2.close()
            p.STOP.set()
            liberado.set()

        hilo = threading.Thread(target=liberar, daemon=True)
        inicio = time.monotonic()
        hilo.start()
        p.esperar_hueco(p.conn_queue())
        transcurrido = time.monotonic() - inicio
        assert liberado.is_set(), "salió antes de que bajara la carga"
        assert transcurrido >= 1.0, transcurrido
        resultado["ok"] = True


def test_recuperacion_fechas_iso():
    """Las fechas ISO con T y zona no se comparan con datetime('now')."""
    with tempfile.TemporaryDirectory() as d:
        ruta = Path(d) / "q.sqlite"
        c = preparar(ruta)
        c.execute("ALTER TABLE url_queue ADD COLUMN discovered_at TEXT")
        c.execute("ALTER TABLE download_queue ADD COLUMN downloaded_at TEXT")
        c.execute("INSERT INTO url_queue (path,status,es_auto_candidato) VALUES ('/viejo','downloading',1)")
        c.execute("UPDATE url_queue SET discovered_at='2026-11-28T21:00:00+00:00'")
        c.execute("INSERT INTO download_queue (id,status) VALUES ('viejo','processing')")
        c.execute("UPDATE download_queue SET downloaded_at='2026-11-28T21:00:00+00:00'")
        c.commit(); c.close()
        for sql in (
            "UPDATE url_queue SET status='pending' WHERE status='downloading' AND julianday(discovered_at) < julianday('now','-15 minutes')",
            "UPDATE download_queue SET status='pending' WHERE status='processing' AND julianday(downloaded_at) < julianday('now','-15 minutes')",
        ):
            c2 = sqlite3.connect(ruta)
            c2.execute(sql); c2.commit()
            assert c2.total_changes == 1, sql
            c2.close()


def main():
    test_conteo()
    print("OK test_conteo")
    test_espera_y_liberacion()
    print("OK test_espera_y_liberacion")
    test_recuperacion_fechas_iso()
    print("OK test_recuperacion_fechas_iso")
    print("3 pruebas superadas")


if __name__ == "__main__":
    main()
