# schnitt_f2.py VAR[,VAR..] ORDNER : Schnittplan "Der Dom ist fertig". Werkzeug (say, cut, fx ...) kommt aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/O/D/C.mp3
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f2.json"'); vor,rest=q.split("def szene(V):"); exec(vor)
def tropf(n=1,d=.85,**k):
    for i in range(n): fx("tropf",.52); cut("hahn",d,tropf=1,**k)
def szene(V):
    N=int(V[:-1]); A=V[-1]=="A"
    if N==1:
        mus(0); D["pov"].append([round(t,3),round(t+4.2,3),"2002|Notruf vom Dom"])
        if A: fx("tel",.05); cut("marlies",.75); say("M0","marlies",post=.2); say("M1","marlies",yell=1,post=.2)
        else: fx("tropf",.35); say("O0","dom_tel",post=.2); say("M2","marlies",post=.25); say("M3","marlies",yell=1,post=.2)
    if N==2:
        mus(1); fx("gong",.0); cut("aussen",1.1)
        if A: say("O1","schweizer",post=.2); say("W0","willi",post=.3)
        else: say("O2","schweizer",post=.12); say("D0","dragan",post=.12); say("W1","willi",post=.3)
    if N==3:
        mus(.35); tropf(); say("O3" if A else "O4","schweizer",zeig=1,post=.2)
        if A: say("W2","rohr",post=.2); say("C0","can",post=.3)
        else: say("W3","willi",g=2,an=.2,post=.2); say("D1","dragan",lach=1,post=.1); cut("starren",.7)
    if N==4:
        mus(.35); say("W4","rauche",post=.15); fx("zipp",.05); cut("rauche",.5,feuer=1); mus(0); say("O5" if A else "O6","schweizer",wut=1,post=.12); say("W5" if A else "W6","willi",g=1,post=.1); mus(.6); fx("kette",.0); cut("mess",1.3)
        if not A: say("O7","schweizer",post=.35)
    if N==5:
        mus(0); fx("ratsche",.0); cut("schraub",.75,dreh=1); say("C1" if A else "C2","schraub",post=.1); fx("tropf",.45); cut("hahn",1.3,tropf=1,letzt=1); cut("starren",.55)
        mus(-1); fx("donner",.0); fx("glocke",.15); cut("himmel",1.25); say("O8","schweizer",rot=1,panik=1,post=.12)
        if A: say("W7","willi",rot=1,g=2,post=.15); say("D2","dragan",rot=1,post=.3)
        else: say("W8","willi",rot=1,g=1,post=.05); fx("bumm",.05); txt("BUMM!",.05,.7); cut("himmel",.85); say("D3","dragan",rot=1,post=.3)
    if N==6:
        mus(-1); fx("glocke",0)
        if A: say("W9","willi",rot=1,g=2,an=1,post=.1); fx("quietsch",.1); say("D4","ziehen",rot=1,post=.15); say("W10","willi",rot=1,g=2,an=1,post=.2)
        else: say("W11","willi",rot=1,g=2,an=1,post=.12); say("D5","ziehen",rot=1,ruhe=1,post=.2); say("W12","willi",rot=1,an=.3,post=.1); cut("can",.75,rot=1,bohr=1)
    if N==7:
        mus(-1)
        if A: cut("lehn",.9,rot=1)
        else: say("C4","can",rot=1,bohr=1,post=.1); fx("bohr",0); cut("bohren",.8,rot=1)
        fx("krach",.42); txt("KRACH!",.42,1.0); cut("speier",1.15,rot=1); mus(0); fx("engel",.0); cut("himmel",1.2,blau=1); fx("tropf",.25)
        if A: say("C3","can",trum=1,post=.12); say("O9","umarm",post=.3)
        else: say("W13","stolz",post=.35)
    if N==8:
        mus(.35)
        if A: say("M4","marlies",g=2,post=.15); say("O10","dom_tel",post=.12); say("M5","marlies",g=3,post=.15)
        else: say("M6","marlies",g=2,post=.12); say("O11","dom_tel",post=.12); say("M7","marlies",g=2,post=.2)
        mus(0); fx("gong",.55); tropf(1,1.6,ende=1)
exec(rest[rest.index("for v in V.split"):])
