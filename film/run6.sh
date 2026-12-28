#!/bin/bash
# run5.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig6.log
for v in "$@"; do $PY plan6.py $v w6/$v; rm -rf w6/$v/f; mkdir -p w6/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim6.py w6/$v/timing.json w6/$v/f seg $i 2 > w6/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w6/$v/f/f????.png | wc -l)" >> fertig6.log; done; echo ENDE >> fertig6.log; cat fertig6.log
