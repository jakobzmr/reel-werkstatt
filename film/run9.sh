#!/bin/bash
# run8.sh VAR.. : bewegte Bilder rendern
cd "$(dirname "$0")"; . ./env.sh; rm -f fertig9.log
for v in "$@"; do $PY plan9.py $v w9/$v; rm -rf w9/$v/f; mkdir -p w9/$v/f; for i in 0 1; do SPP=2 TH=2 $BPY anim9.py w9/$v/timing.json w9/$v/f seg $i 2 > w9/$v/r$i.log 2>&1 & done; wait; echo "$v $(date +%T) $(ls w9/$v/f/f????.png | wc -l)" >> fertig9.log; done; echo ENDE >> fertig9.log; cat fertig9.log
