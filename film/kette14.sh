#!/bin/bash
cd "$(dirname "$0")"
until [ -f ../el/r16/m_mix.wav ]; do sleep 2; pgrep -f "[v]c16.py" >/dev/null || break; done
bash vorschau14.sh 1A 2A 3A 4A 5A > v14a.log 2>&1 & bash vorschau14.sh 1B 1C 2B 3B 4B 5B > v14b.log 2>&1 & wait; cat v14a.log v14b.log; echo ENDE
