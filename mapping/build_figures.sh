#!/usr/bin/env bash
# Step 10: compile the TikZ figures to PDF (for the paper) and SVG (for the website).
# Needs pdflatex with pgfplots (TeX Live, or TinyTeX: tlmgr install pgfplots standalone)
# and pdftocairo (poppler-utils). Run from the repository root.
set -euo pipefail
# Fixed dates make the PDFs byte-identical between runs (pdfTeX reads these variables).
export SOURCE_DATE_EPOCH=1764547200   # 2025-12-01 00:00 UTC
export FORCE_SOURCE_DATE=1
cd "$(dirname "$0")/figures"
for sa in *-sa.tex; do
  name="${sa%-sa.tex}"
  pdflatex -interaction=nonstopmode -halt-on-error "$sa" > /dev/null
  mv "$name-sa.pdf" "$name.pdf"
  pdftocairo -svg "$name.pdf" "$name.svg"
  echo "built $name.pdf, $name.svg"
done
rm -f ./*-sa.aux ./*-sa.log
