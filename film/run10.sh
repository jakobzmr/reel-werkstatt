#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig10.log
for v in "$@"; do $PY plan10.py $v w10/$v; rm -rf w10/$v/f; mkdir -p w10/$v/f; for i in 0 1; do W=270 H=480 SPP=6 TH=2 $BPY anim10.py w10/$v/timing.json w10/$v/f seg $i 2 > w10/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w10/$v/f/f????.png | wc -l)" >> fertig10.log; done; echo ENDE >> fertig10.log; cat fertig10.log
