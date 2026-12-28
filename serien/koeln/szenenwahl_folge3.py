# baut szenenwahl_folge3/index.html aus drehbuch und Schnittplaenen: szenenwahl_folge3.py ORDNER_MIT_w
import json,sys,os
W=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_folge3/"; os.makedirs(O,exist_ok=True)
N=dict(W="Willi",M="Marlies",J="Herr Jansen",D="Dragan",C="Can",X="Alle")
T=["Der Auftrag","Die Grenze","Beim Kunden","Eesch ens ein rauche","Hinter der Fliese","Das Geständnis","Der Nachbar klingelt","Das Ende"]
Z={"2A": "Der Bulli bremst vor dem Ortsschild.", "2B": "Der Bulli bremst vor dem Ortsschild.", "4A": "Der Wasserstrahl trifft genau die Zigarette.", "4B": "Willi steckt die Zigarette wortlos wieder ein.", "5A": "Hinter der Fliese: ein Fässchen Kölsch.", "5B": "Hinter der Fliese: ein kleiner beleuchteter Dom.", "6A": "Willi nimmt ihn in den Arm.", "7A": "Alle erstarren. Willi muss das Wort sagen.", "7B": "Willi fällt um. Platsch.", "8A": "Rechnung mit Schmerzensgeld.", "8B": "Sie nehmen Herrn Jansen mit nach Köln."}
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
H=open(os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_vorlage.html").read().replace("Szenenwahl Notdienst an Weiberfastnacht","Szenenwahl Auftrag in Düsseldorf").replace("die erste Folge der Sketchserie Pütz & Sohn, Notdienst an Weiberfastnacht","die dritte Folge der Sketchserie Pütz & Sohn, Auftrag in Düsseldorf").replace("<h1>Notdienst an Weiberfastnacht","<h1>Auftrag in Düsseldorf").replace("Folge 1 von","Folge 3 von").replace("puetz_f1","puetz_f3").replace("__SC__",json.dumps(SC,ensure_ascii=False)).replace("__LEN__",json.dumps(L))
open(O+"index.html","w").write(H); print("kuerzeste",sum(min(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)),"laengste",sum(max(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)))
