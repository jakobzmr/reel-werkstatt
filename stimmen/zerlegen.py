# zerlegt Aufnahmen anhand der Wortzeiten in Saetze -> r4/<name><nr>.json-Liste
import json,re,sys
J=json.JSONDecoder().raw_decode((lambda t:t[t.index("{"):])(open(sys.argv[1]).read()))[0]
N=dict(a.split("=") for a in sys.argv[2:]); R={}
for m in J["media"]:
    s=re.search(r"content_generation/([^/]+)/",m["url"]).group(1)
    if s not in N: continue
    seg=[[]]; tag=None
    for w in m["words"]:
        x=w["text"]
        if tag is None and x[0] in "[<": tag=""
        if tag is not None:
            tag+=x+" "
            if x[-1] in "]>":
                if "long pause" in tag or "break" in tag: seg.append([])
                tag=None
            continue
        seg[-1].append(w)
    R[N[s]]=[[q[0]["start"],q[-1]["end"]," ".join(w["text"] for w in q)] for q in seg if q]
    for i,q in enumerate(R[N[s]]): print(N[s],i,*q)
json.dump(R,open("r4/zeiten.json","w"))
