#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig14.log
for v in "$@"; do $PY plan14.py $v w14/$v; rm -rf w14/$v/f; mkdir -p w14/$v/f; for i in 0 1; do W=360 H=640 SPP=6 TH=2 $BPY anim14.py w14/$v/timing.json w14/$v/f seg $i 2 > w14/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w14/$v/f/f????.png | wc -l)" >> fertig14.log; done; echo ENDE >> fertig14.log; cat fertig14.log
