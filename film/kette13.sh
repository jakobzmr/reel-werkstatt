#!/bin/bash
cd "$(dirname "$0")"
until [ -f ../el/r15/m_mix.wav ]; do sleep 2; pgrep -f "[v]c15.py" >/dev/null || break; done
bash vorschau13.sh 1A 2A 3A 4A 5A > v13a.log 2>&1 & bash vorschau13.sh 1B 1C 2B 3B 4B 5B > v13b.log 2>&1 & wait; cat v13a.log v13b.log; echo ENDE
