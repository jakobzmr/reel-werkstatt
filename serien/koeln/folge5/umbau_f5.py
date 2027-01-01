# umbau_f5.py timing.json : teilt lange Einstellungen in mehrere Blickwinkel (v = Kamera, t0/t1 = Zeiten der ganzen Einstellung). Ton und Dauer bleiben gleich
import json,sys
T=json.load(open(sys.argv[1])); neu=[]
TEIL={("canh",4.899):[1.15],("helga",10.677):[1.25],("krause",19.709):[.85],("dreizwei",23.224):[1.1,2.2],("krause",28.834):[1.1],("marlies",32.324):[1.55]}
for a,b,s,k in T["shots"]:
    c=[a]+[round(a+x,3) for x in TEIL.get((s,a),[])]+[b]
    for i in range(len(c)-1): neu.append([c[i],c[i+1],s,dict(k,v=i,t0=a,t1=b) if len(c)>2 else k])
T["shots"]=neu; json.dump(T,open(sys.argv[1],"w")); print(len(neu),"Einstellungen")
