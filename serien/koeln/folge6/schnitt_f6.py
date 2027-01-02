# schnitt_f6.py VAR[,VAR..] ORDNER : Schnittplan "Die Hochzeit" (gewaehlt: 1B 2A 3A 4A 5A 6A 7B 8A). ROH = Ordner mit W/M/D/C/P/B/G.mp3 (P Pfarrer, B Braut, G Braeutigam)
import os
H=os.path.dirname(os.path.abspath(__file__)); q=open(H+"/../folge1/schnitt_f1.py").read().replace('os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json"','H+"/saetze_f6.json"').replace("len(c)>34 else 0",'len(c)>30 and "(" not in c else 0'); vor,rest=q.split("def szene(V):"); exec(vor)
def teil(i,fr,s2,post=.14,k2={},**k):   # ein Satz ueber zwei Einstellungen: ab Anteil fr Bild s2
    s1=k.pop("s"); say(i,s1,post=post,**k); a,b,_,kk=D["shots"].pop(); m=round(a+(b-a)*fr,3); D["shots"]+=[[a,m,s1,kk],[m,b,s2,k2]]
def szene(V):
    N=int(V[:-1])
    if N==1: mus(.95); D["pov"].append([round(t+1.3,3),round(t+5.2,3),"2002|Rohrbruch bei der Trauung"]); fx("welle",.0); fx("platsch",.05); txt("PLATSCH!",.12,1.15); cut("kirche",1.5); say("B0","braut",post=.12); say("P0","pfarrer",w=1,post=.35)
    if N==2: mus(.3); fx("klonk",.05); say("D0","unten",post=.12); say("W0","williu",post=.2)
    if N==3: mus(.95); say("P1","pfarrer",post=.10); mus(0); fx("klonk",.0); teil("W1",.42,"schock",s="williu",rohr=1,post=.15)
    if N==4: say("G0","brm",post=.10); fx("klonk",.0); teil("W2",.46,"starr",s="williu",rohr=1,v=1,post=.3)
    if N==5: mus(.6); say("W3","kerze",post=.12); fx("pust",.0); say("P2","kerze",aus=1,post=.45)
    if N==6: say("P3","pfarrer",post=.15); mus(0); say("C0","can",post=.15); fx("grille",.0); cut("ring",1.15)
    if N==7: mus(.95); say("G1","brm",stolz=1,post=.05); mus(0); fx("kratz",.0); cut("starr",.8,w=1); say("W4","willik",post=.10); fx("knirsch",.0); fx("welle",.22); fx("platsch",.25); txt("PLATSCH!",.3,1.15); cut("hoch",1.45)
    if N==8: mus(.3); teil("M0",.55,"marlies",s="marlies",k2=dict(v=1),post=.25); mus(0); say("M1","marlies",g=1,post=.35); fx("tusch",.0); cut("ende",1.75)
exec(rest[rest.index("for v in V.split"):])
