#!/usr/bin/env bash
# Usage: tools/build_pdf.sh <part number>   -> traden/pdf/Traden-<N>부.pdf (all episodes of that part)
set -euo pipefail
cd "$(dirname "$0")/.."
part="$1"
mkdir -p pdf
tmp="$(mktemp -d)"
: > "$tmp/all.md"
for f in $(ls del${part}/ep*.md | sort); do
  cat "$f" >> "$tmp/all.md"
  printf '\n\n<div style="page-break-after: always"></div>\n\n' >> "$tmp/all.md"
done
pandoc "$tmp/all.md" -f markdown+hard_line_breaks -t html5 -s --metadata pagetitle="Traden part ${part}" \
  -c tools/style.css --embed-resources -o "$tmp/all.html"
node tools/pdf.js "$tmp/all.html" "$(pwd)/pdf/Traden-${part}부.pdf"
echo "built pdf/Traden-${part}부.pdf ($(pdfinfo pdf/Traden-${part}부.pdf | grep Pages))"
