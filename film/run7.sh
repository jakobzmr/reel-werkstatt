#!/bin/bash
# run7.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig7.log
for v in "$@"; do $PY plan7.py $v w7/$v; rm -rf w7/$v/f; mkdir -p w7/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim7.py w7/$v/timing.json w7/$v/f seg $i 2 > w7/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w7/$v/f/f????.png | wc -l)" >> fertig7.log; done; echo ENDE >> fertig7.log; cat fertig7.log
