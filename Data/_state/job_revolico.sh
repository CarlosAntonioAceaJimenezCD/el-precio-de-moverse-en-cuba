#!/usr/bin/env bash
# Descubrimiento de páginas nuevas de Revolico. Comparte lock con el drenador.
set -uo pipefail
ROOT="/home/thony70807/Proyectos/El precio de moverse en Cuba"
# Sin límite de reloj: el descubrimiento se detiene por contrapresión de colas.
export TIMEOUT=0
export LOCK_NAME=revolico
# Si el drenador tiene el lock, esperar hasta 4 min; más tiempo haría omitir
# el turno siguiente del drenaje.
export LOCK_WAIT=240
# Descubrir solo encola enlaces; la descarga la hace el carril de colas.
# Una página basta para no superar MAX_EN_VUELO y mantener el plazo de 300 s.
exec "$ROOT/Data/_state/run_step.sh" revolico \
  "$ROOT/Auxiliares/.venv-py/bin/python" \
  "$ROOT/Auxiliares/herramientas/scrape_revolico_pipeline.py" \
  --descubrir --max-pages 1
