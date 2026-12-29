# musik_f4.py (im Ordner mit timing.json und vo.wav): Schunkelwalzer, Stadion und Geraeusche fuer "Loss et laufe!". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); z='v=sf.read("vo.wav")[0]'; assert z in q; mitte,ende=q.split(z); exec(mitte)
def masse(d,v,hoch=0):   # viele Kehlen: Rauschen durch Vokalbaender, langsam wabernd
    t=tt(d); x=sum(flt(nz(d),[a,b],"band")*g for a,b,g in((350,800,1),(900,1500,.7+.4*hoch),(2200,3200,.25+.3*hoch))); return x*(.8+.2*np.sin(2*np.pi*1.3*t+1))*v
def meckern(x,v,h=1.0):   # Geissbock
    d=.75; t=tt(d); f0=(330+40*np.sin(np.pi*t/d))*h*(1+.05*np.sin(2*np.pi*8.5*t)); ph=np.cumsum(f0)/SR; s=((ph%1)*2-1)*(.55+.45*np.sign(np.sin(2*np.pi*8.5*t))); s=flt(s,[600,1100],"band")+.8*flt(s,[1700,2600],"band"); put(fx,x,s*env(len(t),.03,.2)*v,.6)
for n,x in T["sfx"]:
    if n=="menge": d=2.6; put(fx,x,masse(d,.10)*env(int(d*SR),.3,.9),.5)
    elif n=="jubel":
        d=2.5; [put(fx,x,masse(d,.34,1)*env(int(d*SR),.10,1.3),w) for w in(.2,.8)]
        for h,m in enumerate((58,62)): t=tt(.9); put(fx,x+.25+h*.28,flt(np.sign(np.sin(2*np.pi*f(m)*t)),2200)*env(len(t),.03,.2)*.035,.25+.5*h)   # Troeten
    elif n=="raunen": d=1.9; t=tt(d); put(fx,x,flt(masse(d,.30),900)*np.clip(1.1-t/d,0,1)*env(len(t),.15,.6))
    elif n=="bumm": put(fx,x,thud(1.0)); put(fx,x,ring(210,.8,.30,((1,1),(2.3,.6),(3.7,.4)))); put(fx,x,flt(nz(.25),[600,6000],"band")*np.exp(-tt(.25)*16)*.7)
    elif n=="fontaene": d=1.5; put(fx,x,flt(nz(d),[500,8000],"band")*env(int(d*SR),.04,.7)*.26); put(fx,x,flt(nz(d),300)*env(int(d*SR),.05,.6)*.5)
    elif n=="ratsche": [put(fx,x+q_*.05,flt(nz(.05),[900,4500],"band")*np.exp(-tt(.05)*70)*.4) for q_ in range(6)]
    elif n=="maeh": meckern(x,.42)
    elif n=="kau": [put(fx,x+q_*.23,flt(nz(.10),[500,2600],"band")*np.exp(-tt(.10)*32)*.34) for q_ in range(4)]
    elif n=="creak": put(fx,x,creak(1.1,.30))
    elif n=="platsch": put(fx,x,thud(.5)); d=.9; put(fx,x,flt(nz(d),[400,5000],"band")*np.exp(-tt(d)*6)*.6)
    elif n=="plaetscher": [put(fx,x+.1+q_*.21,flt(nz(.25),[400,2500],"band")*np.sin(np.pi*tt(.25)/.25)**2*.22,.2+.08*q_) for q_ in range(8)]
for a,b,s,k in T["shots"]:   # Dauerrauschen, solange das Rohr laeuft
    if k.get("leck",0)>0 and s not in("tafel","laut"): d=b-a; put(fx,a,flt(nz(d),[700,6000],"band")*env(int(d*SR),.03,.03)*.028*min(2,k["leck"]),.6)
exec(z+ende)
