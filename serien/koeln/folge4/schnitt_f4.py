# schnitt_f4.py VAR[,VAR..] ORDNER : Schnittplan "Loss et laufe!". Werkzeug (say, cut, fx ...) aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/J/S/D/C.mp3 (J = Jupp, S = Stadionsprecher)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f4.json"'); vor,rest=q.split("def szene(V):"); exec(vor)
PEGEL={1:0,2:0,3:.03,4:.10,5:.20,6:.55,7:.66,8:0}   # Wasserstand im Keller je Szene
def knall(d=.8,s=2): fx("bumm",.0); fx("fontaene",.05); cut("platzt",d,leck=s)
def tor(i,st): fx("jubel",.1); say(i,"tafel",jubel=1,st=st,post=.45)
def szene(V):
    n=len(D["shots"]); szene_(V); N=int(V[:-1])
    for q in D["shots"][n:]: q[3].setdefault("w",PEGEL[N]); q[3].setdefault("leck",1 if N in(3,4,5,6,7) else 0)
def szene_(V):
    N=int(V[:-1]); A=V[-1]=="A"
    if N==1:
        mus(.35); D["pov"].append([round(t,3),round(t+4.2,3),"2002|Rohrbruch im Stadion"])
        fx("tel",.05); cut("marlies",.75)
        if A: say("M0","marlies",post=.35); mus(0); say("M1","marlies",g=1,post=.4)
        else: say("M2","marlies",yell=1,post=.2); mus(0); say("W0","willi_b",post=.35)
    if N==2:
        mus(0); fx("menge",.0); cut("tafel",1.5,st="00")
        if A: say("J0","jupp",weint=1,post=.2); say("D0","dragan",post=.35)
        else: say("C0","can",post=.12); say("J1","jupp",weint=1,post=.2); say("W1","willi",post=.12); say("J2","jupp",g=1,post=.3)
    if N==3:
        mus(0)
        if A: fx("ratsche",.05); fx("ratsche",.42); cut("dreh",.8,leck=0)
        else: fx("ratsche",.1); cut("reiss",.75,leck=0)
        txt("KRACKS!",.0,.75); knall(.85); tor("S0","10")
        if A: say("W2","willi",an=1,post=.15); say("D1","dragan",post=.15); fx("jubel",.1); say("J3","jupp",jubel=1,post=.35)
        else: say("C1","can",rohr=1,post=.35); say("W3","willi",an=0,idee=1,post=.35)
    if N==4:
        mus(.3); say("W4","rauche",post=.1); mus(0); fx("maeh",.0); fx("schnapp",.35); cut("klau",1.15)
        if A: say("C2","can",g=1,post=.12); fx("kau",.0); cut("bock",.9); say("J4","jupp",stolz=1,post=.35)
        else: say("J5","jupp",post=.15); fx("kau",.0); fx("maeh",.85); cut("bock",1.5)
    if N==5:
        mus(0); fx("ratsche",.05); fx("ratsche",.40); cut("dreh",.8,leck=.5)
        if A: say("D2","dragan",leck=0,post=.15); fx("raunen",.2); say("S1","tafel",st="11",post=.35); say("W5","willi",an=.6,g=2,leck=0,post=.1)
        else: say("D3","dragan",leck=0,post=.15); fx("raunen",.4); say("S2","laut",leck=0,post=.3); say("W6","willi",an=.6,g=1,leck=0,post=.1)
        knall(1.0,2.2)
    if N==6:
        mus(.42)
        if A: fx("platsch",.0); cut("tribuene",1.5); say("J6","jupp",panik=1,post=.15); say("W7","willi",an=0,post=.4)
        else: say("C3","can",g=1,post=.1); fx("plaetscher",.0); cut("praes",1.9); say("W8","willi",an=0,post=.4)
    if N==7:
        mus(0); fx("menge",.0); say("S3","laut",post=.2)
        if A: say("D4","dragan",stolz=1,post=.25); say("D5","dragan",nah=1,post=.2); fx("wisch",.05); fx("klonk",.33); cut("hammer",.6)
        else: say("C4","can",g=1,post=.12); fx("creak",.0); say("W9","hahn",post=.15)
        txt("KLONK!" if A else "WUSCH!",.0,.7); knall(.9,3); tor("S4","21"); mus(1); fx("jubel",.0); cut("alle",1.9,leck=2)
    if N==8:
        mus(.35)
        if A: say("M3","marlies",g=2,post=.2); mus(0); say("J7","jupp_b",post=.35); fx("tusch",.0); fx("maeh",1.0); cut("bock_b",1.9,zettel=1)
        else: fx("tel",.0); cut("marlies",.6); say("M4","marlies",g=1,post=.2); mus(0); say("W10","willi_b",dd=1,post=.35); fx("tusch",.0); fx("maeh",1.0); cut("bock_b",1.9)
exec(rest[rest.index("for v in V.split"):])
