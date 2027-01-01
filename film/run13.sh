#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig13.log
for v in "$@"; do $PY plan13.py $v w13/$v; rm -rf w13/$v/f; mkdir -p w13/$v/f; for i in 0 1; do W=270 H=480 SPP=6 TH=2 $BPY anim13.py w13/$v/timing.json w13/$v/f seg $i 2 > w13/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w13/$v/f/f????.png | wc -l)" >> fertig13.log; done; echo ENDE >> fertig13.log; cat fertig13.log
