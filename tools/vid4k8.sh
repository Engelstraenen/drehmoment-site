#!/bin/zsh
# 4K-Master aus ~/Library/Caches/video-upscale/work/drehmoment/F<n>-4k.mp4 -> neu/assets/video/f<n>.mp4 (3840, Desktop) + f<n>-m.mp4 (1920, Handy)
# Scroll-Filme ALL-INTRA (-g 1), 24 fps (Quelle Seedance 24 fps; fps=24 entfernt Doppelbilder aus 60-fps-Upscale)
cd "${0:A:h}/.."
n=$1; src=~/Library/Caches/video-upscale/work/drehmoment/F$n-4k.mp4; out=neu/assets/video/f$n
ffmpeg -v error -y -i $src -an -vf "fps=24,unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset medium -crf ${CRF:-26} -g 1 -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out.mp4
ffmpeg -v error -y -i $src -an -vf "fps=24,scale=1920:-2:flags=lanczos,unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset medium -crf 24 -g 1 -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out-m.mp4
ls -la $out.mp4 $out-m.mp4 | awk '{print $5, $9}'
