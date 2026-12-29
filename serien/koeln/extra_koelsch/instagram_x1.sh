#!/bin/bash
# instagram_x1.sh : Fassung mit hochdeutschen Untertiteln aus $W1/insta (f, mix.wav, timing.json mit untertitel_hd.json) -> $W1/insta.mp4
D="$(cd "$(dirname "$0")" && pwd)"; cd "$W1"; $PY $D/../folge1/comp_f1.py insta insta_roh.mp4 insta.jpg || exit 1
ffmpeg -v error -y -i insta_roh.mp4 -i $D/titelbild_instagram.jpg -filter_complex "[1:v]scale=720:1280[t];[0:v][t]overlay=enable='lt(t,0.16)',format=yuv420p" -c:v libx264 -crf 17 -preset fast -af "aresample=192000,alimiter=limit=0.75:attack=2:release=60:level=disabled,aresample=48000" -c:a aac -b:a 256k -movflags +faststart insta.mp4
