# baut szenenwahl_folge2/index.html aus drehbuch und Schnittplaenen: szenenwahl_folge2.py ORDNER_MIT_w
import json,sys,os
W=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_folge2/"; os.makedirs(O,exist_ok=True)
N=dict(W="Willi",M="Marlies",O="Domschweizer",D="Dragan",C="Can",X="Alle")
T=["Der Anruf","Ankunft am Dom","Der Hahn","Eesch ens ein rauche","Fertig","Wieder kaputt machen","Die Rettung","Die Rechnung"]
Z={"3B":"Dragan lacht. Zum ersten Mal.","4A":"Der Messdiener schwenkt das Weihrauchfass.","4B":"Der Messdiener schwenkt das Weihrauchfass.","5A":"Der letzte Tropfen. Himmel rot, Glocken.","5B":"Der letzte Tropfen. Himmel rot, Glocken, BUMM.","6A":"Dragan zieht mit der Zange am Hahn.","7A":"Can lehnt sich an. Der Wasserspeier kracht runter.","7B":"Can bohrt. Der Wasserspeier kracht runter.","8A":"Am Ende tropft es wieder.","8B":"Am Ende tropft es wieder."}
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
H=open(os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_vorlage.html").read().replace("Szenenwahl Notdienst an Weiberfastnacht","Szenenwahl Der Dom ist fertig").replace("die erste Folge der Sketchserie Pütz & Sohn, Notdienst an Weiberfastnacht","die zweite Folge der Sketchserie Pütz & Sohn, Der Dom ist fertig").replace("<h1>Notdienst an Weiberfastnacht","<h1>Der Dom ist fertig").replace("Folge 1 von","Folge 2 von").replace("puetz_f1","puetz_f2").replace("__SC__",json.dumps(SC,ensure_ascii=False)).replace("__LEN__",json.dumps(L))
open(O+"index.html","w").write(H); print("kuerzeste",sum(min(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)),"laengste",sum(max(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)))
