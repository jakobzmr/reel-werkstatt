#!/bin/bash
# fertig_f7.sh : gerenderte Bilder ($W1/fertig/f, timing.json, vo.wav) mit Ton zu $W1/folge7.mp4, Titelbild als erste zwei Bilder, Tonspitze begrenzt
D="$(cd "$(dirname "$0")" && pwd)"; cd "$W1"
(cd fertig; $PY $D/musik_f7.py) && $PY $D/../folge1/comp_f1.py fertig roh.mp4 roh.jpg || exit 1
ffmpeg -v error -y -i roh.mp4 -i $D/titelbild_folge7.jpg -filter_complex "[1:v]scale=720:1280[t];[0:v][t]overlay=enable='lt(t,0.16)',format=yuv420p" -c:v libx264 -crf 17 -preset fast -af "aresample=192000,volume=1.15,alimiter=limit=0.75:attack=2:release=60:level=disabled,aresample=48000" -c:a aac -b:a 256k -movflags +faststart folge7.mp4
