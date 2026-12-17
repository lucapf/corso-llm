#!/usr/bin/env bash
# md2pdf.sh: Markdown to PDF that keeps Unicode symbols (→ √ ᵀ Σ ┌─┐ ✓ ✗ …).
#
# Usage:   ./md2pdf.sh QKV.md [more.md ...]    (writes QKV.pdf next to QKV.md)
#
# How it works: pandoc turns the Markdown into a web page, then headless
# Chromium prints that page to an A4 PDF. For every character, the browser
# picks an installed font that has it, so no LaTeX font setup is needed.
set -euo pipefail

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

for md in "$@"; do
  name=$(basename "${md%.*}")
  out=$(realpath -m "${md%.*}.pdf")

  pandoc "$md" --standalone --embed-resources \
    --resource-path="$(dirname "$md")" \
    --metadata pagetitle="$name" \
    -V header-includes='<style>@page{size:A4;margin:2cm} @media print{body{max-width:none;padding:0}}</style>' \
    -o "$tmp/$name.html"

  rm -f "$out"
  chromium --headless --no-pdf-header-footer --user-data-dir="$tmp/profile" \
    --print-to-pdf="$out" "$tmp/$name.html" >/dev/null 2>&1 || true

  if [ -s "$out" ]; then echo "wrote $out"; else echo "failed: $md" >&2; exit 1; fi
done
