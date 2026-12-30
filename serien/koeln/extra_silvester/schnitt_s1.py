# schnitt_s1.py S ORDNER : Schnittplan "Silvester 1999", eine Fassung. Werkzeug (say, cut, fx ...) aus folge1/schnitt_f1.py. ROH = Ordner mit W/M/D/O.mp3
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_s1.json"').replace("len(c)>34 else 0",'len(c)>34 and "(" not in c else 0'); vor,rest=q.split("def szene(V):"); exec(vor)
D["blitz"]=[]; D["sepia"]=[]
def jahr(s,d): D["pov"].append([round(t,3),round(t+d,3),s])
def szene(V):
    mus(.3); jahr("1999|Silvester, 23:59 Uhr",6.2); fx("alarm",0); cut("alarm",.75); fx("alarm",.2); fx("alarm",1.4); say("M0","marlies"); say("W0","willi",post=.12)
    x=t; [txt(z,a+.05,b) for z,a,b in(("3",0,.70),("2",.78,1.55),("1",1.66,2.35))]; [fx("tok",a) for a in(.05,.85,1.7)]; say("D0","zaehl",post=.05)
    mus(0); fx("knall",0); fx("zeit",.05); txt("BUMM!",.05,.7); D["blitz"].append(round(t+.42,3)); cut("knall",.5); a=t
    jahr("1900|Alle sind 100 Jahre zurück",5.4); fx("glocke",.1); cut("weit",1.15); fx("tippen",.1); fx("tippen",1.0); say("M1","tippen",post=.2); say("D1","pferd",post=.1); fx("wieher",.0); cut("wiehern",.95)
    fx("klopf",.0); say("O0","schmitz",pre=.2,post=.1); say("W1","willi00",post=.2); fx("zisch",0); say("W2","rauche",post=.1); fx("zisch",0); say("D2","gas",post=.12)
    fx("knall",0); fx("zeit",.1); txt("BUMM!",.05,.8); D["blitz"].append(round(t+.60,3)); cut("bumm",.7); D["sepia"].append([round(a,3),round(t,3)])
    jahr("2000|Neujahr, 0:01 Uhr",5.2); fx("grille",.0); say("W3","nix",pre=.45,post=.35); say("O1","schmitz2",post=.2); mus(1); fx("rakete",0); fx("rakete",.9); fx("rakete",1.7); fx("tusch",.1); fx("wieher",1.3); txt("GUTEN RUTSCH!",1.35,3.2); say("W4","prosit",pre=.1,post=.1); D["shots"][-1][1]=round(t+1.6,3); globals()["t"]=t+1.6
exec(rest[rest.index("for v in V.split"):])
