#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig8.log
for v in "$@"; do $PY plan8.py $v w8/$v; rm -rf w8/$v/f; mkdir -p w8/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim8.py w8/$v/timing.json w8/$v/f seg $i 2 > w8/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w8/$v/f/f????.png | wc -l)" >> fertig8.log; done; echo ENDE >> fertig8.log; cat fertig8.log
