#!/bin/bash
# fertig_x1.sh : gerenderte Bilder ($W1/fertig/f, timing.json) mit Ton zu $W1/x1.mp4, Titelbild als erste zwei Bilder, Tonspitze begrenzt
D="$(cd "$(dirname "$0")" && pwd)"; cd "$W1"; cp w/ganz/vo.wav fertig/
(cd fertig; $PY $D/musik_x1.py) && $PY $D/../folge1/comp_f1.py fertig roh.mp4 roh.jpg || exit 1
ffmpeg -v error -y -i roh.mp4 -i $D/titelbild.jpg -filter_complex "[1:v]scale=720:1280[t];[0:v][t]overlay=enable='lt(t,0.16)',format=yuv420p" -c:v libx264 -crf 17 -preset fast -af "aresample=192000,alimiter=limit=0.82:attack=2:release=60:level=disabled,aresample=48000" -c:a aac -b:a 192k -movflags +faststart x1.mp4
