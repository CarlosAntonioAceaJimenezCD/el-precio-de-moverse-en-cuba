#!/usr/bin/env bash
# Publica texto y código sin arrastrar los datos derivados del capturador.
# Uso: publicar.sh "mensaje" [ruta ...]
# Sin rutas, toma los archivos modificados y nuevos de texto/código/config.
set -euo pipefail

cd "$(dirname "$0")/../.."
mensaje=${1:?Uso: publicar.sh "mensaje" [ruta ...]}
shift

rutas=("$@")
if ((${#rutas[@]} == 0)); then
  mapfile -t rutas < <(
    {
      git diff --name-only --diff-filter=ACMR HEAD
      git ls-files --others --exclude-standard
    } | sort -u |
      grep -E '(\.(md|py|sh|yml|yaml|json|html)$|^\.git(attributes|ignore)$)' |
      grep -v '^Data/Revolico/' || true
  )
fi

if ((${#rutas[@]} == 0)); then
  printf 'Nada que publicar.\n' >&2
  exit 0
fi

git add -- "${rutas[@]}"
bash Auxiliares/herramientas/hooks/pre-commit
git commit -m "$mensaje"
git push origin main
