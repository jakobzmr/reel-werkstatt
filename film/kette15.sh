#!/bin/bash
cd "$(dirname "$0")"
bash vorschau15.sh 1A 2A 3A 5A 4A > v15a.log 2>&1 & bash vorschau15.sh 1C 1B 2B 3B 4B 5B > v15b.log 2>&1 & wait; cat v15a.log v15b.log; echo ENDE
