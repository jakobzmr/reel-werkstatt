#!/bin/bash
# umschnitt.sh 3|4 : schneidet Folge N mit schnellerem Anfang neu -> $W1/kurz.mp4
D="$(cd "$(dirname "$0")" && pwd)"; N=$1; cd "$W1"; $PY $D/umschnitt.py $N || exit 1
(cd kurz; $PY $D/folge$N/musik_f$N.py) && $PY $D/folge1/comp_f1.py kurz kurz_roh.mp4 kurz.jpg || exit 1
ffmpeg -v error -y -i kurz_roh.mp4 -i $D/folge$N/titelbild_folge$N.jpg -filter_complex "[1:v]scale=720:1280[t];[0:v][t]overlay=enable='lt(t,0.16)',format=yuv420p" -c:v libx264 -crf 17 -preset fast -af "aresample=192000,alimiter=limit=0.75:attack=2:release=60:level=disabled,aresample=48000" -c:a aac -b:a 256k -movflags +faststart kurz.mp4
