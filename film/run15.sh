#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig15.log
for v in "$@"; do $PY plan15.py $v w15/$v; rm -rf w15/$v/f; mkdir -p w15/$v/f; for i in 0 1; do W=360 H=640 SPP=6 TH=2 $BPY anim15.py w15/$v/timing.json w15/$v/f seg $i 2 > w15/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w15/$v/f/f????.png | wc -l)" >> fertig15.log; done; echo ENDE >> fertig15.log; cat fertig15.log
