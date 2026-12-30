#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig12.log
for v in "$@"; do $PY plan12.py $v w12/$v; rm -rf w12/$v/f; mkdir -p w12/$v/f; for i in 0 1; do W=270 H=480 SPP=6 TH=2 $BPY anim12.py w12/$v/timing.json w12/$v/f seg $i 2 > w12/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w12/$v/f/f????.png | wc -l)" >> fertig12.log; done; echo ENDE >> fertig12.log; cat fertig12.log
