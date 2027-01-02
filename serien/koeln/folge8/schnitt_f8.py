# schnitt_f8.py VAR[,VAR..] ORDNER : Schnittplan "Der Schluessel steckt" (gewaehlt: 1A 2A 3A 4A 5A 6B 7A 8B). ROH = Ordner mit W/M/D/C/O/L/K.mp3 (O = Frau Schmitz, L = Dr. Lindlar, K = Koebes)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f8.json"').replace("len(c)>34 else 0",'len(c)>44 and "(" not in c else 0'); vor,rest=q.split("def szene(V):"); exec(vor)
def szene(V):
    N=int(V[:-1])
    if N==1: D["pov"].append([round(t+.1,3),round(t+4.3,3),"2002|Ausgesperrt. Und alle wissen es besser"]); fx("klonk",.05); cut("innen",.45); say("C0","innen",post=.10); fx("schnapp",.1); cut("key",.85); say("W0","innenw",post=.35)
    if N==2: fx("wisch",0); cut("totale",1.1); say("W1","zange",post=.05); fx("krach",.12); txt("TÜÜT! TÜÜT!",.25,1.75); [fx("hupe",.22+.36*i) for i in range(4)]; cut("alarm",1.8)
    if N==3: mus(.3); fx("steps",0); cut("kommen",1.15); say("L0","lindlar",post=.10); say("K0","koebes",post=.35)
    if N==4: mus(0); fx("tel",.05); cut("zelle",1.05); say("M0","marlies",post=.15); fx("klonk",.35); cut("hoerer",1.1)
    if N==5: say("W2","rauche",post=.15); fx("schnapp",.05); cut("kippen",1.05); say("D0","dragan",post=.40)
    if N==6: mus(.9); fx("klonk",.3); fx("klonk",.95); cut("fest",2.5); mus(.4); say("K1","bier",post=.08); say("D1","motor",post=.25)
    if N==7: mus(.55); fx("steps",.0); fx("steps",.65); cut("oma",1.45); mus(0); fx("kratz",.0); fx("schnapp",.42); cut("auf",1.25); say("O0","omak",post=.25); fx("grille",.1); cut("still",1.6)
    if N==8: fx("wisch",0); mus(.3); cut("abend",1.1); mus(0); fx("rumms",.42); txt("KLICK!",.50,1.15); cut("zu",1.2); cut("key",.75); say("D2","dragane",post=.30); fx("tusch",0); cut("ende",1.5)
exec(rest[rest.index("for v in V.split"):])
