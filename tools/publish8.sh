#!/bin/zsh
# DREHMOMENT: neu/ als EIN Commit nach gh-pages + main von Engelstraenen/drehmoment-site (V2.77/V2.78, nie subtree split).
set -e
cd "${0:A:h}/.."
python3 tools/build8.py
touch neu/.nojekyll
[ -z "$(find neu -size +90M)" ] || { echo "Datei > 90 MB in neu/"; exit 1; }
git add -A neu tools konzepte verlauf CLAUDE.md .gitignore && git commit -qm "${1:-DREHMOMENT aktualisiert}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
T=$(git rev-parse "HEAD:neu")
C=$(git commit-tree "$T" -m "DREHMOMENT Seite")
[ ${#C} -eq 40 ] || { echo "Commit-Hash ungültig: $C"; exit 1; }
git -c http.postBuffer=524288000 push -q -f site "${C}:refs/heads/gh-pages"
git -c http.postBuffer=524288000 push -q -f site "HEAD:refs/heads/main"
echo "gh-pages = $C"
