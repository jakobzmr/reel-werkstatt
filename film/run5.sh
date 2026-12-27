#!/bin/bash
# run5.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig5.log
for v in "$@"; do $PY plan5.py $v w5/$v; rm -rf w5/$v/f; mkdir -p w5/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim5.py w5/$v/timing.json w5/$v/f seg $i 2 > w5/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w5/$v/f/f????.png | wc -l)" >> fertig5.log; done; echo ENDE >> fertig5.log; cat fertig5.log
