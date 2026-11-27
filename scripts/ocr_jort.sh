#!/bin/bash
# OCR de fascicules anciens du JORT (édition arabe scannée), avec mise en cache.
# Usage : scripts/ocr_jort.sh liste.txt dossier_sortie [processus]
#   liste.txt : une ligne par fascicule « chemin_pdf premiere_page derniere_page »
# Nécessite tesseract avec les langues ara et fra (sudo apt install tesseract-ocr-ara).
set -e
liste="$1"; out="$2"; n="${3:-6}"
mkdir -p "$out"
une() {
  pdf="$1"; f="$2"; l="$3"; out="$4"; b=$(basename "$pdf" .pdf)
  for p in $(seq "$f" "$l"); do
    t="$out/${b}_p$(printf %03d "$p")"; [ -s "$t.txt" ] && continue
    pdftoppm -f "$p" -l "$p" -r 200 -gray -png -singlefile "$pdf" "$t" 2>/dev/null
    OMP_THREAD_LIMIT=1 tesseract "$t.png" "$t" -l ara+fra --psm 3 >/dev/null 2>&1 || true
    rm -f "$t.png"
  done
}
export -f une
xargs -P "$n" -L 1 bash -c 'une "$0" "$1" "$2" '"$out" < "$liste"
