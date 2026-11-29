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


def main():
    test_conteo()
    print("OK test_conteo")
    test_espera_y_liberacion()
    print("OK test_espera_y_liberacion")
    print("2 pruebas superadas")


if __name__ == "__main__":
    main()
