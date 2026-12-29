# schnitt_x1.py ganz ORDNER : Schnittplan "Koelsch us dem Hahn" (ohne Folgennummer). Werkzeug aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/D/C/O/K/S.mp3 (O = Frau Schmitz, S = Pascal)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_x1.json"'); vor,rest=q.split("def szene(V):"); exec(vor)
def szene(V):
    mus(.30); D["pov"].append([0,4.6,"2002|Kölsch aus dem Wasserhahn"])
    fx("zapf",.0); cut("hahn",1.0); say("O0","schmitz",post=.15); say("M0","marlies",post=.12); say("O1","schmitz",g=1,post=.12); mus(0); say("M1","marlies",g=1,post=.35)
    fx("ratsche",.05); fx("ratsche",.45); cut("rohre",1.0); say("W0","willi",g=2,an=1,post=.12); say("C0","can",rohr=1,post=.12); say("D0","dragan",post=.3)
    say("W1","rauche",post=.05); fx("sprueh",.0); txt("PFFFT!",.05,.8); cut("strahl",.95); say("D1","dragan",g=1,post=.3)
    mus(.42); fx("stoss",.0); cut("party",.7); say("O2","party",post=.15); fx("tel",.0); cut("marlies",.45); mus(0); say("M2","marlies",g=1,post=.3)
    say("C1","can",post=.4); say("W2","willi",nah=1,post=.45)
    mus(.42); cut("zapfen",.7); mus(0); say("K0","koebes",post=.25); mus(.42); say("S0","pascal",post=.2)
    mus(0); fx("kratz",.0); cut("starr",1.35); say("K1","koebes_n",post=.2); say("S1","pascal",g=1,post=.35); say("W3","willi_br",post=.45)
    say("M3","marlies",g=2,post=.2); mus(.35); say("M4","marlies",g=2,post=.25); say("W4","willi_b",post=.1); fx("tusch",.0); fx("stoss",.35); cut("ende",1.9)
exec(rest[rest.index("for v in V.split"):])
