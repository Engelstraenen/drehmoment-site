#!/bin/zsh
# 720P-Drafts nacheinander lokal auf 4K hochrechnen (Real-ESRGAN x2plus + bicubic, Masterfile V2.85).
# Wartet, bis keine andere Sitzung die GPU nutzt.
C=~/Library/Caches/video-upscale
cd "${0:A:h}/.."
for n in "$@"; do
  while pgrep -f upscale_vid.py >/dev/null; do sleep 60; done
  echo "$(date +%H:%M) start $n"
  $C/venv/bin/python $C/upscale_vid.py --gewichte $C/RealESRGAN_x2plus.pth --in assets-roh/video/$n.mp4 --out assets-roh/video4k/$n.mp4 --breite 3840 && echo "$(date +%H:%M) fertig $n"
done
