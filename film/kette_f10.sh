cd "$(dirname "$0")"; . ./env.sh; until grep -q ENDE fertig10.log 2>/dev/null; do sleep 2; done
Z=/home/user/polnische-baustelle
CRF=20 $PY final10.py fin10 1A 2A 3A 4B 5B 6A 7B 8B 9A && (cd fin10 && $PY ../music.py) && CRF=23 $CPY comp10.py fin10 fin10/v.mp4 fin10/cover.jpg && ffmpeg -v error -y -i fin10/v.mp4 -c copy -metadata title="Haben wir immer so gemacht" -metadata comment="KI-generiert" -movflags +faststart $Z/Reel08_Haben-wir-immer-so-gemacht.mp4
for h in .75 1.75 2.75; do W=270 H=480 SPP=16 TH=1 $BPY anim10.py fin10/tb.json fin10/tb still $h & done > fin10/tb.log 2>&1; wait; ls -la fin10/tb $Z | grep -E "s0|Reel08"; echo FERTIG
