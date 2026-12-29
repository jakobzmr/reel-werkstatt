# baut szenenwahl_folge4/index.html aus drehbuch und Schnittplaenen: szenenwahl_folge4.py ORDNER_MIT_w
import json,sys,os
W=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_folge4/"; os.makedirs(O,exist_ok=True)
N=dict(W="Willi",M="Marlies",J="Jupp",S="Stadionsprecher",D="Dragan",C="Can",X="Alle")
T=["Der Anruf","In den Katakomben","Es knallt","Eesch ens ein rauche","Dicht","Land unter","Letzte Minute","Die Rechnung"]
Z={"2A":"Oben steht es 0:0. Jupp weint schon.","2B":"Oben steht es 0:0. Jupp weint schon.","3A":"Dragan dreht. Das Rohr platzt. Oben fällt das 1:0.","3B":"Can reißt das Rohr ab. Oben fällt das 1:0.","4A":"Der Geißbock frisst Willi die Zigarette weg.","4B":"Der Geißbock frisst Willi die Zigarette weg und kaut genüsslich.","5A":"Dicht. Sofort fällt das 1:1.","5B":"Dicht. Sofort gibt es Elfmeter für die Gäste.","6A":"Die Ehrentribüne steht unter Wasser.","6B":"Der Präsident treibt mit seinem Kölsch durch den Keller.","7A":"Dragan nimmt den Hammer. Fontäne. 2:1.","7B":"Willi dreht den Haupthahn auf. Fontäne. 2:1.","8A":"Der Geißbock frisst die Rechnung.","8B":"Der nächste Auftrag kommt aus Düsseldorf."}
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
H=open(os.path.dirname(os.path.abspath(__file__))+"/szenenwahl_vorlage.html").read().replace("Szenenwahl Notdienst an Weiberfastnacht","Szenenwahl Loss et laufe!").replace("die erste Folge der Sketchserie Pütz & Sohn, Notdienst an Weiberfastnacht","die vierte Folge der Sketchserie Pütz & Sohn, Loss et laufe!").replace("<h1>Notdienst an Weiberfastnacht","<h1>Loss et laufe!").replace("Folge 1 von","Folge 4 von").replace("puetz_f1","puetz_f4").replace("__SC__",json.dumps(SC,ensure_ascii=False)).replace("__LEN__",json.dumps(L))
open(O+"index.html","w").write(H); print("kuerzeste",sum(min(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)),"laengste",sum(max(L[f"{i}A"],L[f"{i}B"]) for i in range(1,9)))
