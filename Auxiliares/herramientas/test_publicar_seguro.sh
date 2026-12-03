#!/usr/bin/env bash
# Regresión del guardia de publicación: sin red y sin tocar el índice real.
set -euo pipefail

cd "$(dirname "$0")/../.."
tmp=$(mktemp -d)
tmp_part=""
trap 'rm -rf "$tmp" docs/_test_publicar_tmp.md ${tmp_part:+"$tmp_part"}' EXIT
export GIT_INDEX_FILE="$tmp/index"
git read-tree HEAD

# El derivado se crea dentro del test: las carpetas `revolico_parts_*` reales
# son restos temporales y no forman parte del repositorio ni del estado vivo.
tmp_part=$(mktemp -d Data/Revolico/revolico_parts_test_XXXXXX)
parte=$tmp_part/revolico.sqlite.part001
printf 'derivado temporal de prueba\n' > "$parte"
hook=Auxiliares/herramientas/hooks/pre-commit

# 1. El add normal de un derivado debe fallar por .gitignore.
if git add -- "$parte" 2>"$tmp/err"; then
  printf 'FALLO 1: git add aceptó un derivado de SQLite\n' >&2
  exit 1
fi
printf 'OK 1: .gitignore rechaza el derivado\n'

# 2. Incluso forzando el add, el hook debe rechazar el commit.
git add -f -- "$parte"
if bash "$hook" >"$tmp/err" 2>&1; then
  printf 'FALLO 2: el pre-commit aceptó un derivado\n' >&2
  exit 1
fi
grep -q 'no se versionan' "$tmp/err"
printf 'OK 2: pre-commit rechaza el derivado forzado\n'

# 3. Un archivo de texto pequeño sí debe pasar, y rápido.
git read-tree HEAD
printf '# temporal\n' > docs/_test_publicar_tmp.md
git add -- docs/_test_publicar_tmp.md
inicio=$(date +%s%N)
bash "$hook"
fin=$(date +%s%N)
ms=$(((fin - inicio) / 1000000))
((ms < 3000)) || { printf 'FALLO 3: el hook tardó %d ms\n' "$ms" >&2; exit 1; }
printf 'OK 3: texto aceptado en %d ms\n' "$ms"

# 4. El tamaño del commit está muy por debajo del límite de 32 MiB.
bytes=$(git diff --cached --raw --diff-filter=ACMR | awk '{print $4}' |
  git cat-file --batch-check='%(objectsize)' | awk '{s+=$1} END{print s+0}')
((bytes < 33554432)) || { printf 'FALLO 4: %d B\n' "$bytes" >&2; exit 1; }
printf 'OK 4: blobs del commit = %d B\n' "$bytes"
printf '4 pruebas superadas\n'
