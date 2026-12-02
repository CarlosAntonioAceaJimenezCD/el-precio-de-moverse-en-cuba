#!/usr/bin/env bash
# Regresión de la recolección activa: configuración, sintaxis y cola llena.
set -euo pipefail

cd "$(dirname "$0")/../.."
UNIT=$HOME/.config/systemd/user

grep -q '"--descubrir"' Auxiliares/herramientas/scrape_revolico_pipeline.py
grep -q 'if args.descubrir:' Auxiliares/herramientas/scrape_revolico_pipeline.py
grep -q 'discover(args.max_pages, parar_si_lleno=True)' Auxiliares/herramientas/scrape_revolico_pipeline.py
printf 'OK 1: flag --descubrir con parada por cola llena\n'

grep -q -- '--descubrir --max-pages 1' Data/_state/job_revolico.sh
grep -q '^export TIMEOUT=0$' Data/_state/job_revolico.sh
grep -q '^export LOCK_WAIT=240$' Data/_state/job_revolico.sh
printf 'OK 2: job sin reloj y con espera de lock\n'

grep -q '^export TIMEOUT=1800$' Data/_state/job_revolico_colas.sh
grep -q '^TimeoutStartSec=infinity$' "$UNIT/precio-revolico.service"
grep -q '^TimeoutStartSec=32m$' "$UNIT/precio-revolico-colas.service"
printf 'OK 3: límites de seguridad\n'

grep -q 'OnCalendar=\*:5,15,25,35,45,55:00' "$UNIT/precio-revolico.timer"
grep -q 'OnCalendar=\*:0/10:00' "$UNIT/precio-revolico-colas.timer"
printf 'OK 4: timers sin solape\n'

grep -qF 'VENV_PY = AUX / ".venv-py/bin/python"' Auxiliares/herramientas/actualizar_revolico.py
test -x Auxiliares/.venv-py/bin/python
printf 'OK 5: venv vigente\n'

python3 -m py_compile Auxiliares/herramientas/scrape_revolico_pipeline.py \
  Auxiliares/herramientas/actualizar_revolico.py
bash -n Data/_state/run_step.sh Data/_state/job_revolico.sh Data/_state/job_revolico_colas.sh
systemd-analyze verify "$UNIT/precio-revolico.service" "$UNIT/precio-revolico.timer" \
  "$UNIT/precio-revolico-colas.service" "$UNIT/precio-revolico-colas.timer"
timeout 0 true
timeout -k 30 0 sleep 1
printf 'OK 6: sintaxis, unidades y timeout 0 sin límite\n'

timeout 10 python3 Auxiliares/herramientas/test_backpressure_descubrimiento.py
printf 'OK 7: cola llena sin espera ni red\n'
printf '7 comprobaciones superadas\n'
