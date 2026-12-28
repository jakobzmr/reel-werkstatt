#!/bin/bash
# fertig_f2.sh VAR.. : gerenderte Szenen (fertig/VAR/f) zu einem Video mit durchlaufender Musik -> $W1/folge2.mp4. Umgebung wie vorschau_f2.sh
D="$(cd "$(dirname "$0")" && pwd)"; cd "$W1"; rm -rf fertig/ganz; mkdir -p fertig/ganz/f; L=$(IFS=,; echo "$*")
$PY $D/schnitt_f2.py $L fertig/ganz || exit 1
$PY - "$@" <<'P'
import json,os,sys
g=json.load(open("fertig/ganz/timing.json")); o=0; S=[]
for v in sys.argv[1:]:
    d=json.load(open(f"fertig/{v}/timing.json"))["dur"]; S.append((o,d,v)); o+=d
assert abs(o-g["dur"])<.05,(o,g["dur"])
for i in range(int(g["dur"]*12)):
    a,d,v=next(q for q in reversed(S) if q[0]<=i/12+1e-6); n=min(int((i/12-a)*12+.5),int(d*12)-1); f=f"fertig/{v}/f/f{n:04d}.png"; assert os.path.getsize(f)>1000,f; os.symlink(os.path.abspath(f),f"fertig/ganz/f/f{i:04d}.png")
P
[ $? = 0 ] || exit 1
(cd fertig/ganz; $PY $D/musik_f2.py) && $PY $D/../folge1/comp_f1.py fertig/ganz folge2.mp4 folge2.jpg
# Titelbild als allererste zwei Bilder (0,17 s): TikTok nimmt sonst bei privaten Konten ein beliebiges Standbild als Vorschau. Der Ton verschiebt sich nicht.
if [ -f folge2.mp4 ]; then G=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=s=x:p=0 folge2.mp4)
ffmpeg -v error -y -i folge2.mp4 -i $D/titelbild_folge2.jpg -filter_complex "[1:v]scale=${G/x/:}[t];[0:v][t]overlay=enable='lt(t,0.16)',format=yuv420p" -c:v libx264 -crf 17 -preset slow -c:a copy -movflags +faststart folge2_t.mp4 && mv folge2_t.mp4 folge2.mp4; fi
