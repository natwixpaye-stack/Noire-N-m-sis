#!/usr/bin/env bash
# Alternative si le workflow GitHub ne peut pas telecharger le Drive:
# decoupez le ZIP en volumes <=90 Mio, uploadez-les sur Drive, partagez les liens.
set -euo pipefail
SRC="${1:?usage: split_bundle.sh bundle.zip dossier_sortie}"
OUT="${2:?}"; mkdir -p "$OUT"
split -b 90m -d "$SRC" "$OUT/vol-"
( cd "$OUT" && sha256sum vol-* > SHA256SUMS.txt )
echo "Volumes dans $OUT — reconstruire: cat vol-* > bundle.zip && sha256sum -c SHA256SUMS.txt"
