#!/usr/bin/env bash
# Descubrimiento de páginas nuevas de Revolico. Comparte lock con el drenador.
set -uo pipefail
ROOT="/home/thony70807/Proyectos/El precio de moverse en Cuba"
export TIMEOUT=300
export LOCK_NAME=revolico
exec "$ROOT/Data/_state/run_step.sh" revolico \
  "$ROOT/Auxiliares/.venv-py/bin/python" \
  "$ROOT/Auxiliares/herramientas/scrape_revolico_pipeline.py" \
  --max-pages 3 --downloaders 2 --processors 1 --batch-size 50
