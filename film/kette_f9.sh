cd "$(dirname "$0")"; . ./env.sh; until grep -q ENDE fertig9.log; do sleep 2; done
WD=w9 $PY final9.py fin9 1B 2B 3A 4A 5A 6A 7A 8A 9A 10A && (cd fin9 && $PY ../music.py) && $CPY comp9.py fin9 fin9/720.mp4 fin9/cover.jpg && bash w8/ende.sh fin9 /home/user/polnische-baustelle/Reel07_Halt-mal-kurz.mp4 "Halt mal kurz"
for h in .4 1.4; do W=1080 H=1920 SPP=4 TH=2 $BPY anim9.py fin9/tb.json fin9/tb still $h & done > fin9/tb.log 2>&1; wait; ls fin9/tb; echo FERTIG
