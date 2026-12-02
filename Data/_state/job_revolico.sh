#!/usr/bin/env bash
# Descubrimiento de páginas nuevas de Revolico. Comparte lock con el drenador.
set -uo pipefail
ROOT="/home/thony70807/Proyectos/El precio de moverse en Cuba"
export TIMEOUT=300
export LOCK_NAME=revolico
# Si el drenador tiene el lock, esperar hasta 3 min en vez de omitir la corrida.
export LOCK_WAIT=180
# Descubrir solo encola enlaces; la descarga la hace el carril de colas.
# Una página basta para no superar MAX_EN_VUELO y mantener el plazo de 300 s.
exec "$ROOT/Data/_state/run_step.sh" revolico \
  "$ROOT/Auxiliares/.venv-py/bin/python" \
  "$ROOT/Auxiliares/herramientas/scrape_revolico_pipeline.py" \
  --descubrir --max-pages 1
