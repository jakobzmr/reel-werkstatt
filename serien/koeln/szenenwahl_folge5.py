# baut szenenwahl_folge5/index.html aus drehbuch und Schnittplaenen: szenenwahl_folge5.py ORDNER_MIT_w
import json,sys,os
W=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_folge5/"; os.makedirs(O,exist_ok=True)
N=dict(W="Willi",M="Marlies",O="Frau Schmitz",K="Herr Krause",D="Dragan",C="Can",L="Dr. Lindlar",H="Helga",X="Alle")
T=["Dritter Stock","Im Keller","Zweiter Stock","Erster Stock","Eesch ens ein rauche","Unten angekommen","Die Rechnung"]
Z={"1A":"Die Wanne kracht durch die Decke auf den Esstisch.","1B":"Die Wanne kracht durch die Decke auf den Esstisch.","2A":"Can hat den Vorschlaghammer noch in der Hand.","2B":"Can hat den Vorschlaghammer noch in der Hand.","3A":"Krauses Frau liegt beim Nachbarn im Bett.","3B":"Krauses Frau liegt beim Nachbarn im Bett. Der trägt Krauses Bademantel.","4A":"Die Wanne landet in der Arztpraxis.","4B":"Die Wanne landet in der Arztpraxis.","5A":"Die Wanne landet hinter Willi. Die Welle löscht alles.","5B":"Dragan zählt die Sekunden. Die Welle löscht alles.","6A":"Dragan zeigt auf das Loch in der Wanne.","6B":"Alle triefen.","7A":"Herr Krause steht im Handtuch im Büro.","7B":"Helga ruft durch alle Löcher nach unten."}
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
H=open(os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_vorlage.html").read().replace("Szenenwahl Notdienst an Weiberfastnacht","Szenenwahl Die Badewanne").replace("die erste Folge der Sketchserie Pütz & Sohn, Notdienst an Weiberfastnacht","die fünfte Folge der Sketchserie Pütz & Sohn, Die Badewanne").replace("<h1>Notdienst an Weiberfastnacht","<h1>Die Badewanne").replace("Folge 1 von","Folge 5 von").replace("puetz_f1","puetz_f5").replace("jeder der acht Szenen","jeder der sieben Szenen").replace("__SC__",json.dumps(SC,ensure_ascii=False)).replace("__LEN__",json.dumps(L))
open(O+"index.html","w").write(H); print("kuerzeste",sum(min(L[f"{i}A"],L[f"{i}B"]) for i in range(1,8)),"laengste",sum(max(L[f"{i}A"],L[f"{i}B"]) for i in range(1,8)))
