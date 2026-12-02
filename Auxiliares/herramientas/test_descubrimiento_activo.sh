#!/usr/bin/env bash
# Regresión estática de la recolección activa: sin red y sin escribir la BD.
set -euo pipefail

cd "$(dirname "$0")/../.."
UNIT=$HOME/.config/systemd/user

grep -q '"--descubrir"' Auxiliares/herramientas/scrape_revolico_pipeline.py
grep -q 'if args.descubrir:' Auxiliares/herramientas/scrape_revolico_pipeline.py
printf 'OK 1: flag --descubrir y su rama\n'

grep -q -- '--descubrir --max-pages 1' Data/_state/job_revolico.sh
grep -q 'export LOCK_WAIT=180' Data/_state/job_revolico.sh
printf 'OK 2: job de descubrimiento\n'

grep -qF 'VENV_PY = AUX / ".venv-py/bin/python"' Auxiliares/herramientas/actualizar_revolico.py
test -x Auxiliares/.venv-py/bin/python
printf 'OK 3: venv vigente\n'

grep -q 'OnCalendar=\*:5,35:00' "$UNIT/precio-revolico.timer"
grep -q 'OnCalendar=\*:0/10:00' "$UNIT/precio-revolico-colas.timer"
printf 'OK 4: timers sin solape\n'

python3 -m py_compile Auxiliares/herramientas/scrape_revolico_pipeline.py \
  Auxiliares/herramientas/actualizar_revolico.py
bash -n Data/_state/run_step.sh Data/_state/job_revolico.sh Data/_state/job_revolico_colas.sh
systemd-analyze verify "$UNIT/precio-revolico.service" "$UNIT/precio-revolico.timer" \
  "$UNIT/precio-revolico-colas.service" "$UNIT/precio-revolico-colas.timer"
printf 'OK 5: sintaxis y unidades\n'
printf '5 comprobaciones superadas\n'
