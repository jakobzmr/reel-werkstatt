#!/bin/bash
# run.sh VAR.. : Clips rendern, vertonen, zusammensetzen -> page3/VAR.mp4
cd "$(dirname "$0")"; mkdir -p page3
for v in "$@"; do $PY plan3.py $v w3/$v >/dev/null; for i in 0 1; do SPP=2 TH=2 $BPY anim3.py w3/$v/timing.json w3/$v/f seg $i 2 > w3/$v/r$i.log 2>&1 & done; wait
(cd w3/$v; $PY ../../music.py > m.log 2>&1); $CPY comp.py w3/$v page3/$v.mp4 page3/$v.jpg && echo "$v $(date +%T)" >> fertig.log; done; echo ENDE >> fertig.log
