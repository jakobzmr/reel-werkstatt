#!/bin/bash
# vorschau.sh VAR.. : ein Standbild je Einstellung + echter Ton -> page7/VAR.mp4
cd "$(dirname "$0")"; . ./env.sh; mkdir -p page7
for v in "$@"; do
$PY plan7.py $v w7/$v || continue; rm -rf w7/$v/f w7/$v/s; mkdir -p w7/$v/f
T=$($PY - $v <<'P'
import json,sys
T=json.load(open(f"w7/{sys.argv[1]}/timing.json")); o=[]
for a,b,s,k in T["shots"]:
    c=[i/12 for i in range(int(a*12)+1,int(b*12)) if b-a>.4]; o.append(max(c,key=lambda t:T["env"][min(len(T["env"])-1,int(t*12+.5))]*(a+.2<t<b-.1)) if c and k.get("fall") is None and not k.get("lauf") else a+(b-a)*(.35 if k.get("fall") is None else .93))
print(*[f"{x:.2f}" for x in o]); json.dump(o,open(f"w7/{sys.argv[1]}/still.json","w"))
P
)
SPP=2 TH=2 $BPY anim7.py w7/$v/timing.json w7/$v/s still $T > w7/$v/s.log 2>&1
$PY - $v <<'P'
import json,sys,os
d=f"w7/{sys.argv[1]}/"; T=json.load(open(d+"timing.json")); o=json.load(open(d+"still.json"))
for i in range(int(T["dur"]*12)):
    n=next((j for j,q in enumerate(T["shots"]) if q[0]<=i/12+1e-6<q[1]),len(o)-1); os.symlink(os.path.abspath(d+f"s/s{float('%.2f'%o[n]):05.2f}.png"),d+f"f/f{i:04d}.png")
P
(cd w7/$v; $PY ../../music.py > m.log 2>&1); $CPY comp7.py w7/$v page7/$v.mp4 page7/$v.jpg; done
