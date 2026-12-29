#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig11.log
for v in "$@"; do $PY plan11.py $v w11/$v; rm -rf w11/$v/f; mkdir -p w11/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim9.py w11/$v/timing.json w11/$v/f seg $i 2 > w11/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w11/$v/f/f????.png | wc -l)" >> fertig11.log; done; echo ENDE >> fertig11.log; cat fertig11.log
