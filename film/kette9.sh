#!/bin/bash
cd "$(dirname "$0")"
bash vorschau9.sh 1A 2A 3A 4A 5A 6A 7A 8A 9A 10A > v9a.log 2>&1 & bash vorschau9.sh 1B 2B 3B 4B 5B 6B 7B 8B 9B 10B > v9b.log 2>&1 & wait; cat v9a.log v9b.log; echo ENDE
