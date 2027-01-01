#!/bin/bash
# vorschau.sh VAR.. : ein Standbild je Einstellung + echter Ton -> page14/VAR.mp4
cd "$(dirname "$0")"; . ./env.sh; export CRF=27; mkdir -p page14
for v in "$@"; do
$PY plan14.py $v w14/$v || continue; rm -rf w14/$v/f w14/$v/s; mkdir -p w14/$v/f
T=$($PY - $v <<'P'
import json,sys
T=json.load(open(f"w14/{sys.argv[1]}/timing.json")); o=[]
for a,b,s,k in T["shots"]:
    if s=="fuss": o.append(a+.33); continue
    if s=="sr": o.append(a+.9*(b-a)); continue
    c=[i/12 for i in range(int(a*12)+1,int(b*12)) if b-a>.4]; o.append(max(c,key=lambda t:T["env"][min(len(T["env"])-1,int(t*12+.5))]*(a+.2<t<b-.1)) if c and k.get("krach") is None and not k.get("kran") and s!="spalt" else a+(b-a)*(.35 if k.get("krach") is None else .93))
print(*[f"{x:.2f}" for x in o]); json.dump(o,open(f"w14/{sys.argv[1]}/still.json","w"))
P
)
W=360 H=640 SPP=6 TH=2 $BPY anim14.py w14/$v/timing.json w14/$v/s still $T > w14/$v/s.log 2>&1
$PY - $v <<'P'
import json,sys,os
d=f"w14/{sys.argv[1]}/"; T=json.load(open(d+"timing.json")); o=json.load(open(d+"still.json"))
for i in range(int(T["dur"]*12)):
    n=next((j for j,q in enumerate(T["shots"]) if q[0]<=i/12+1e-6<q[1]),len(o)-1); os.symlink(os.path.abspath(d+f"s/s{float('%.2f'%o[n]):05.2f}.png"),d+f"f/f{i:04d}.png")
P
(cd w14/$v; $PY ../../music14.py > m.log 2>&1); $CPY comp14.py w14/$v page14/$v.mp4 page14/$v.jpg; done
