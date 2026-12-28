# musik_f2.py (im Ordner mit timing.json und vo.wav): Orgel, Weltuntergang und Geraeusche fuer "Der Dom ist fertig". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); a="    if v and b>a: walzer(a,b,v)"; z='v=sf.read("vo.wav")[0]'; assert a in q and z in q; vor,rest=q.split(a); mitte,ende=rest.split(z); exec(vor.rsplit("P=T[",1)[0])
def pfeife(m,d,v): t=tt(d); return sum(g*np.sin(2*np.pi*f(m)*h*t*(1+.0008*h)) for h,g in((.5,.5),(1,1),(2,.6),(3,.25),(4,.3),(6,.12)))*env(len(t),.05,.12)*v
OA=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(40,(59,64,67)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,65)),(48,(60,64,67))]   # eigene Folge
OM=[72,74,76,72, 74,71,67,74, 72,76,81,76, 79,76,71,67, 77,76,74,72, 76,79,84,79, 77,74,71,74, 72,67,64,72]
def orgel(a,b,v):
    k=int(a/.36)
    while k*.36<b:
        x=k*.36; n=(k//4)%8
        if x>=a-.36:
            put(mu,x,pfeife(OM[k%32],.40,.050*v),.6)
            if k%4==0: put(mu,x,pfeife(OA[n][0]-12,1.5,.085*v),.5); [put(mu,x,pfeife(q,1.5,.028*v),.4) for q in OA[n][1]]
        k+=1
def unter(a,b):   # tiefes Grollen mit schiefen Orgeltoenen
    d=b-a; n=int(d*SR); t=np.arange(n)/SR; g=np.sin(2*np.pi*32.7*t)+.7*np.sin(2*np.pi*34.6*t)+.5*np.sin(2*np.pi*65.4*t)+.35*np.sin(2*np.pi*92.5*t); g=np.tanh(g*1.3)*(.8+.2*np.sin(2*np.pi*.9*t)); g+=flt(r.standard_normal(n),160)*2.2; put(mu,a,g*env(n,.15,.12)*.13)
    k=0
    while k*1.1<d: [put(mu,a+k*1.1,pfeife(q,1.0,.030),.3+.1*i) for i,q in enumerate((60,63,66,69))]; k+=1
P=T["mus"]+[[T["dur"],0]]
for (a,v),(b,_) in zip(P,P[1:]):
    if b>a and v>0: orgel(a,b,v)
    if b>a and v<0: unter(a,b)
exec(mitte)
def glocke(fq,d,v): t=tt(d); return sum(g*np.sin(2*np.pi*fq*p*t)*np.exp(-t*z) for p,g,z in((.5,.6,.9),(1,1,1.3),(1.19,.6,1.8),(1.5,.4,2.2),(2,.6,2.6),(2.74,.3,4),(3.76,.2,6)))*env(len(t),.003,.2)*v
for n,x in T["sfx"]:
    if n=="tropf": t=tt(.13); put(fx,x,np.sin(2*np.pi*np.cumsum(700+1500*(t/.13)**1.6)/SR)*np.exp(-t*20)*env(len(t),.002,.03)*.34); put(fx,x+.09,np.sin(2*np.pi*1900*tt(.08))*np.exp(-tt(.08)*45)*.10,.65); put(fx,x+.23,np.sin(2*np.pi*1700*tt(.08))*np.exp(-tt(.08)*45)*.04,.3)
    elif n=="gong": put(fx,x,glocke(196,2.4,.13))
    elif n=="glocke": [put(fx,x+q*.62,glocke((131,123,131,117)[q],2.2,.15),.3+.4*(q%2)) for q in range(4)]
    elif n=="kette": [put(fx,x+q*.19,ring(2600+500*(q%3),.16,.05),.3+.05*q) for q in range(7)]
    elif n=="ratsche": [put(fx,x+q*.055+(.12 if q>5 else 0),flt(nz(.03),[1500,6000],"band")*np.exp(-tt(.03)*110)*.45) for q in range(11)]
    elif n=="donner": t=tt(1.8); put(fx,x,flt(nz(1.8),300)*np.exp(-t*2.0)*(.7+.3*np.sin(2*np.pi*7*t))*2.2); put(fx,x,flt(nz(.12),[800,6000],"band")*np.exp(-tt(.12)*30)*.5)
    elif n=="bumm": put(fx,x,thud(1.0)); t=tt(1.3); put(fx,x,flt(nz(1.3),420)*np.exp(-t*3.2)*2.4)
    elif n=="quietsch": put(fx,x,creak(1.0,.45)); put(fx,x+1.1,creak(.5,.35))
    elif n=="bohr": t=tt(.85); ph=np.cumsum(210+70*np.clip(t/.2,0,1)+8*np.sin(2*np.pi*13*t))/SR; put(fx,x,flt(((ph%1)-.5)*1.2+nz(.85)*.12,[200,6000],"band")*env(len(t),.05,.05)*.22)
    elif n=="krach":
        put(fx,x,thud(1.0)); t=tt(1.1); put(fx,x,flt(nz(1.1),[150,2500],"band")*np.exp(-t*5)*1.1)
        for q in range(12): put(fx,x+.08+q*q*.007+.02*q,flt(nz(.06),[400,3500],"band")*np.exp(-tt(.06)*60)*(.5-.03*q),(q*.37)%1)
    elif n=="engel": [put(mu,x+i*.05,pfeife(q,1.25,.06),.2+.15*i) for i,q in enumerate((60,64,67,72,76))]; put(fx,x+.35,glocke(392,1.6,.07))
exec((z+ende).replace("verb(v,.35,.10)","verb(v,.6,.14)"))
