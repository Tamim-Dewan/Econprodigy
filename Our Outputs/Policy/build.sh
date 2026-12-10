#!/usr/bin/env bash
# Build the brief, then show the fonts actually embedded and the word count.
set -e
cd "$(dirname "$0")"
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
echo; echo "== fonts embedded in main.pdf (should say TimesNewRoman for the real font) =="
pdffonts main.pdf | head -12
echo; python3 count_words.py main.pdf
