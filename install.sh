#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ref=${1:-main}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone --quiet https://github.com/OnRail76/Vortice-6.git "$tmp/v6"
git -C "$tmp/v6" checkout --quiet "$ref"
[ ! -e upstream ] || { echo 'upstream ya existe; no se sobrescribe' >&2; exit 1; }
mkdir upstream
cp -a "$tmp/v6/banco_de_trabajo_atari8bits" upstream/banco
cp -a "$tmp/v6/VORTICE6/fuentes" upstream/referencia
cp "$tmp/v6/LICENSE" upstream/LICENSE
git -C "$tmp/v6" rev-parse HEAD > upstream/COMMIT
printf 'Banco importado. Revisión: '; cat upstream/COMMIT
