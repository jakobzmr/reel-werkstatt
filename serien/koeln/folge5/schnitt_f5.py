# schnitt_f5.py VAR[,VAR..] ORDNER : Schnittplan "Die Badewanne". Werkzeug (say, cut, fx ...) aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/D/C/O/L/K/H.mp3 (O = Frau Schmitz, L = Lindlar, K = Krause, H = Helga)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f5.json"').replace("len(c)>34 else 0",'len(c)>34 and "(" not in c else 0'); vor,rest=q.split("def szene(V):"); exec(vor)
def rein(e,d=1.0,**k): fx("knirsch",.0); fx("krach",.28); fx("platsch",.36); txt("KRACH!",.30,.92); cut("krach",d,e=e,**k)
def raus(e,haus=1,**k):   # Boden gibt nach, Fall durchs Puppenhaus ins naechste Stockwerk
    fx("knirsch",.0); fx("krach",.10); fx("pfeif",.15); cut("weg",.50,e=e,**k)
    if haus: cut("haus",.45,e=e-1,**k)
def szene(V):
    N=int(V[:-1]); A=V[-1]=="A"
    if N==1:
        mus(0); D["pov"].append([round(t+1.0,3),round(t+4.6,3),"2002|Er wollte nur baden"]); rein(3)
        if A: say("K1","krause",e=3,auf=1,post=.25); say("O0","schmitz",e=3,post=.25)
        else: say("O1","schmitz",e=3,g=1,post=.15); say("K2","krause",e=3,post=.2)
        raus(3,B=1)
    if N==2:
        mus(.3); fx("riesel",.0)
        if A: say("C0","canh",post=.15); mus(0); say("W0","willi",post=.3)
        else: say("C1","canh",g=1,post=.2); mus(0); say("W1","willi",post=.3)
        fx("knirsch",.05); fx("riesel",.1); cut("alle",.95,rie=1)
    if N==3:
        B=0 if A else 1; mus(0); rein(2,B=B)
        if A: say("K3","krause",e=2,hr=.75,auf=1,post=.12); say("H0","helga",e=2,post=.1); say("K4","krause",e=2,post=.15)
        else: say("H1","helga",e=2,B=1,post=.12); say("K6","krause",e=2,B=1,hr=.75,auf=1,post=.12); fx("grille",.1); cut("paar",1.0,e=2,B=1)
        raus(2,B=B)
    if N==4:
        mus(0); rein(1,.95)
        if A: say("L0","arzt",e=1,post=.18); say("K7","krause",e=1,post=.15)
        else: say("L1","arzt",e=1,post=.18); say("K8","krause",e=1,post=.15)
        raus(1,haus=0)
    if N==5:
        mus(.3); fx("riesel",.0); say("W2","rauche",rie=1,post=.12); mus(0)
        if A: say("D0","dragan",g=1,post=.2)
        else: fx("knirsch",.9); [txt(z_,.1+i_*1.1,.95+i_*1.1) for i_,z_ in enumerate("321")]; say("D1","dreizwei",rie=1,post=.05)
        fx("pfeif",.0); fx("krach",.2); fx("welle",.25); txt("PLATSCH!",.26,1.0); cut("platsch",1.1); fx("tropfen",.1); cut("nasswilli",1.15)
    if N==6:
        mus(0); fx("tropfen",.0); fx("tropfen",1.2)
        if A: say("K9","krause",post=.3); say("D2","draganl",post=.45)
        else: say("W3","unten",post=.2); say("K10","krause",post=.45)
    if N==7:
        mus(.3)
        if A: say("M0","marlies",post=.2); mus(0); say("K11","krauseb",post=.25); say("M1","marlies",g=1,post=.35)
        else: say("M2","marlies",post=.15); mus(0); say("M3","marlies",g=1,post=.25); say("H2","loch",post=.25)
        fx("tusch",.0); cut("ende",1.7,B=1)
exec(rest[rest.index("for v in V.split"):])
