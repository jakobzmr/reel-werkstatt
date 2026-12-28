# baut szenenwahl_folge1/index.html aus drehbuch und Schnittplaenen: szenenwahl_folge1.py ORDNER_MIT_w
import json,sys,os
W=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_folge1/"; os.makedirs(O,exist_ok=True)
N=dict(W="Willi",M="Marlies",K="Köbes",R="Pirat",S="Pascal",D="Dragan",C="Can",X="Alle")
T=["Der Anruf","Die Schlange vorm Klo","Der Fachmann horcht","Eesch ens ein rauche","Was im Rohr steckt","Klonk","Der Verräter","Das Firmenschild"]
Z={"1A":"","1B":"","4A":"Der Pirat pustet ihm das Feuerzeug aus.","4B":"Der Köbes nimmt ihm die Zigarette weg.","7A":"Stille. Die Kuh hustet.","7B":"Der Pirat verpetzt die Kuh.","8A":"Willi streicht wortlos „& Sohn“ durch.","8B":"Erst die Rechnung, dann das Schild."}
SC=[]; L={}
for i,t in enumerate(T,1):
    V=[]
    for x in "AB":
        d=json.load(open(f"{W}/{i}{x}/timing.json")); L[f"{i}{x}"]=d["dur"]; q=[]
        for a,b,w,c in d["lines"]:
            if q and q[-1][0]==N[w] and w!="X": q[-1][1]+=" "+c
            else: q.append([N[w],c])
        V.append([Z.get(f"{i}{x}",""),q])
    SC.append([t,V])
H=open(os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_vorlage.html").read().replace("__SC__",json.dumps(SC,ensure_ascii=False)).replace("__LEN__",json.dumps(L))
open(O+"index.html","w").write(H); print("kuerzeste",sum(min(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)),"laengste",sum(max(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)))
