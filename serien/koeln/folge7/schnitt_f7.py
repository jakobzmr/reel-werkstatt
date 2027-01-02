# schnitt_f7.py VAR[,VAR..] ORDNER : Schnittplan "Wo Sie schon mal da sind" (gewaehlt: 1B 2A 3A 4B 5B 6A 7A 8B). ROH = Ordner mit W/M/D/C/O.mp3 (O = Frau Schmitz)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f7.json"').replace("len(c)>34 else 0",'len(c)>44 and "(" not in c else 0'); vor,rest=q.split("def szene(V):"); exec(vor)
def szene(V):
    N=int(V[:-1])
    if N==1: mus(.3); D["pov"].append([round(t+.1,3),round(t+4.4,3),"2002|Wir sollten nur den Hahn reparieren"]); fx("zipp",.25); cut("chaos",1.7); mus(0); say("C0","canw",post=.15); say("W0","buegel",post=.35)
    if N==2: fx("wisch",.0); fx("tropfen",.25); txt("3 STUNDEN VORHER",.05,1.45); cut("hahn",1.5); say("W1","kueche",post=.10); say("O0","schmitzk",post=.30)
    if N==3: mus(.3); fx("knirsch",.1); fx("knirsch",.75); cut("birne",1.45); say("O1","oben",post=.10); fx("kratz",.05); cut("katze",1.15)
    if N==4: fx("steps",.0); fx("steps",.6); cut("treppe",1.25); mus(0); fx("krach",.05); txt("RUMMS!",.08,.85); cut("klavier",1.0); say("O2","fenster",post=.25); say("D0","draganl",post=.35)
    if N==5: say("W2","rauche",post=.12); mus(.3); say("O3","torte",post=.10); fx("pust",.25); cut("kerzen",1.35)
    if N==6: mus(0); say("C1","baum",pre=.30,post=.25); say("W3","publikum",post=.30)
    if N==7: say("O4","foto",post=.10); fx("klonk",.0); cut("blitz",.55); fx("tropfen",.1); cut("hahn",.95,v=1); say("W4","schrei",post=.25)
    if N==8: say("M0","marlies",pre=.35,post=.30); fx("tusch",.0); cut("ende",1.9)
exec(rest[rest.index("for v in V.split"):])
