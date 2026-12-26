#!/bin/bash
# run.sh VAR.. : Clips rendern, vertonen, zusammensetzen -> page/VAR.mp4
cd "$(dirname "$0")"; mkdir -p page
for v in "$@"; do $PY plan2.py $v w/$v >/dev/null; for i in 0 1; do SPP=2 TH=2 $BPY anim2.py w/$v/timing.json w/$v/f seg $i 2 > w/$v/r$i.log 2>&1 & done; wait
(cd w/$v; $PY ../../music.py > m.log 2>&1); $CPY comp.py w/$v page/$v.mp4 page/$v.jpg && echo "$v $(date +%T)" >> fertig.log; done; echo ENDE >> fertig.log
