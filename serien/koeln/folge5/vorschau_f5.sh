#!/bin/bash
# vorschau_f5.sh VAR.. : je Einstellung ein Standbild + echter Ton -> $W1/seite/VAR.mp4. Umgebung: W1 GAME SPIEL ROH PY BPY
D="$(cd "$(dirname "$0")" && pwd)"; cd "$W1"; mkdir -p seite
for v in "$@"; do
$PY $D/schnitt_f5.py $v w/$v || continue; rm -rf w/$v/f w/$v/s; mkdir -p w/$v/f
T=$($PY - $v <<'P'
import json,sys
T=json.load(open(f"w/{sys.argv[1]}/timing.json")); o=[]
for a,b,s,k in T["shots"]:
    c=[i/12 for i in range(int(a*12)+1,int(b*12)) if a+.12<i/12<b-.08]; x=max(c,key=lambda t:T["env"][min(len(T["env"])-1,int(t*12+.5))]) if c else (a+b)/2
    o.append(a+(b-a)*(.62 if s in("krach","weg") else .24 if s=="platsch" else .6 if s=="haus" else .8) if s in("krach","platsch","weg","haus","ende","alle","paar","nasswilli") else x)
print(*[f"{x:.2f}" for x in o]); json.dump(o,open(f"w/{sys.argv[1]}/still.json","w"))
P
)
W=720 H=1280 SPP=${SPP:-3} TH=1 $BPY $D/szenen_f5.py w/$v/timing.json w/$v/s still $T > w/$v/s.log 2>&1
$PY - $v <<'P'
import json,sys,os
d=f"w/{sys.argv[1]}/"; T=json.load(open(d+"timing.json")); o=json.load(open(d+"still.json"))
for i in range(int(T["dur"]*12)):
    n=next((j for j,q in enumerate(T["shots"]) if q[0]<=i/12+1e-6<q[1]),len(o)-1); os.symlink(os.path.abspath(d+f"s/s{float('%.2f'%o[n]):05.2f}.png"),d+f"f/f{i:04d}.png")
P
(cd w/$v; $PY $D/musik_f5.py > m.log 2>&1 || tail -3 m.log); $PY $D/../folge1/comp_f1.py w/$v seite/$v.mp4 seite/$v.jpg; done
