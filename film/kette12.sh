#!/bin/bash
cd "$(dirname "$0")"
until [ -f ../el/r14/m_mix.wav ]; do sleep 2; pgrep -f "[v]c14.py" >/dev/null || break; done
bash vorschau12.sh 1A 2A 3A 4A 5A > v12a.log 2>&1 & bash vorschau12.sh 1B 1C 2B 3B 4B 5B > v12b.log 2>&1 & wait; cat v12a.log v12b.log; echo ENDE
