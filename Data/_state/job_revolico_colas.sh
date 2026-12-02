#!/usr/bin/env bash
# Drenaje intensivo de colas de Revolico. No descubre páginas nuevas.
set -uo pipefail
ROOT="/home/thony70807/Proyectos/El precio de moverse en Cuba"
# Red de seguridad ante cuelgos; la condición de salida real es colas vacías.
export TIMEOUT=1800
export LOCK_NAME=revolico
exec "$ROOT/Data/_state/run_step.sh" revolico-colas \
  "$ROOT/Auxiliares/.venv-py/bin/python" \
  "$ROOT/Auxiliares/herramientas/scrape_revolico_pipeline.py" \
  --solo-colas --downloaders 4 --processors 2 --batch-size 50
