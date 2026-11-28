#!/bin/zsh
# Liest Zeilen "DM8-ID URL" von stdin, lädt fehlende nach assets-roh/v8/<ID>.png
cd "${0:A:h}/.."
while read id url; do f=assets-roh/v8/${id#DM8-}.png; [[ -s $f ]] && continue; curl -s -o $f "$url" && echo "$id $(sips -g pixelWidth -g pixelHeight $f | tail -2 | awk '{print $2}' | xargs)"; done
