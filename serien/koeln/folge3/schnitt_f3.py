# schnitt_f3.py VAR[,VAR..] ORDNER : Schnittplan "Auftrag in Duesseldorf". Werkzeug (say, cut, fx ...) aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/J/D/C.mp3
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f3.json"'); vor,rest=q.split("def szene(V):"); exec(vor)
def szene(V):
    N=int(V[:-1]); A=V[-1]=="A"
    if N==1:
        mus(.35); D["pov"].append([round(t,3),round(t+4.2,3),"2002|Rohrbruch im Ausland"])
        if A: fx("tel",.05); cut("marlies",.75); say("M0","marlies",yell=1,post=.2); mus(0); say("W0","willi_b",post=.25); say("M1","marlies",g=1,post=.15); cut("willi_b",.7,starr=1)
        else: fx("tel",.05); cut("marlies",.75); say("W1","willi_b",post=.12); say("M2","marlies",g=1,post=.2); mus(0); say("W2","willi_b",an=0,post=.35)
    if N==2:
        mus(1); fx("motor",.0); cut("fahrt",1.7); mus(0); fx("brems",.0); cut("schild",.95)
        if A: say("W3","grenze",post=.25); say("D0","dragan_g",post=.35)
        else: say("C0","can_g",post=.15); say("W4","grenze",g=1,post=.3)
    if N==3:
        mus(.42); fx("klingel",.0); cut("tuer",.75)
        if A: say("J0","jansen_t",g=1,post=.2); say("W5","willi_t",post=.3)
        else: say("J1","jansen_t",g=2,post=.2); say("W6","willi_t",wehr=1,post=.3)
    if N==4:
        mus(.42); fx("sprueh",.0); cut("bad",1.1); say("W7","rauche",post=.2)
        if A: fx("strahl",.25); cut("rauche",1.0,strahl=1); say("C1","can",post=.3)
        else: fx("zipp",.05); cut("rauche",.5,feuer=1); say("D1","dragan",g=1,post=.12); cut("rauche",1.0,weg=1)
    if N==5:
        mus(.3); fx("klopf",.1); fx("klopf",.42); fx("ratsche",.75); cut("fliese",1.25); mus(0); fx("engel",.0); cut("wand",1.6,was="fass" if A else "dom")
        if A: say("D2","dragan",g=2,post=.2); say("W8","willi",g=2,an=.6,nah=1,post=.3)
        else: say("C2","can",g=1,post=.2); say("W9","knien",post=.35)
    if N==6:
        mus(0)
        if A: say("J2","jansen",beicht=1,post=.25); mus(-1); say("W10","willi",an=0,post=.2); say("J3","jansen",wein=1,post=.2); say("W11","trost",post=.45)
        else: say("J4","jansen",leis=1,post=.2); say("W12","willi",g=2,an=0,post=.2); mus(-1); say("J5","jansen",wein=1,post=.45)
    if N==7:
        mus(0); fx("klingel",.05); cut("starren",1.0)
        if A: say("J6","jansen",leis=1,post=.2); say("W13","qual",post=.3); fx("grille",.05); cut("starren",1.35,still=1); say("C3","can",post=.3)
        else: say("C4","can_tuer",post=.2); fx("wisch",.1); fx("platsch",.42); txt("PLATSCH!",.42,1.0); cut("fall",1.2); say("D3","dragan",g=1,post=.4)
    if N==8:
        mus(.42)
        if A: say("M3","marlies",g=2,post=.15); mus(0); say("W14","willi_b",an=0,post=.35); fx("tusch",.0); cut("marlies",1.7,g=2,still=1)
        else: fx("motor",0); say("J7","bulli",post=.12); fx("tel",.0); say("M4","marlies",g=1,post=.2); say("W15","bulli",post=.35); mus(1); fx("motor",0); cut("fahrt",1.9,heim=1)
exec(rest[rest.index("for v in V.split"):])
