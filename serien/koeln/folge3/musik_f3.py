# musik_f3.py (im Ordner mit timing.json und vo.wav): Schunkelwalzer, Heimwehlied und Geraeusche fuer "Auftrag in Duesseldorf". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); a="    if v and b>a: walzer(a,b,v)"; z='v=sf.read("vo.wav")[0]'; assert a in q and z in q; vor,rest=q.split(a); mitte,ende=rest.split(z); exec(vor.rsplit("P=T[",1)[0])
HM=[67,72,74,76, 74,72,69,72, 67,72,74,76, 79,76,74,74, 76,77,79,81, 79,76,72,76, 74,72,71,74, 72,72,72,72]; HA=[(48,(64,67)),(41,(65,69)),(48,(64,67)),(43,(62,65)),(41,(65,69)),(48,(64,67)),(43,(62,65)),(48,(64,67))]
def heim(a,b):   # leises, langsames Akkordeon, eigene Melodie
    k=0
    while a+k*.42<b:
        x=a+k*.42; l=min(.44,b-x); put(mu,x,akk(HM[k%32],l,.030)*(1+.12*np.sin(2*np.pi*5*tt(l))),.55)
        if k%4==0: L=min(1.65,b-x); put(mu,x,tuba(HA[(k//4)%8][0]-12,L,.09)); [put(mu,x,akk(m,L,.010),.4) for m in HA[(k//4)%8][1]]
        k+=1
P=T["mus"]+[[T["dur"],0]]
for (a,v),(b,_) in zip(P,P[1:]):
    if b>a and v>0: walzer(a,b,v)
    if b>a and v<0: heim(a,b)
exec(mitte)
for n,x in T["sfx"]:
    if n=="motor": d=1.7; t=tt(d); ph=np.cumsum(46+9*np.sin(2*np.pi*.5*t)+2*np.sin(2*np.pi*11*t))/SR; put(fx,x,flt((np.exp(-(ph%1)*7)-.15)*(1+.3*nz(d)),[60,900],"band")*env(len(t),.15,.3)*.42)
    elif n=="brems": t=tt(.7); fr=2300-500*t+60*np.sin(2*np.pi*33*t); put(fx,x,flt(np.sin(2*np.pi*np.cumsum(fr)/SR)+.5*nz(.7),[1200,5000],"band")*env(len(t),.02,.3)*.14); put(fx,x+.62,thud(.35))
    elif n=="klingel": put(fx,x,ring(660,1.0,.13,((1,1),(2,.4),(3,.2)))); put(fx,x+.36,ring(523,1.3,.13,((1,1),(2,.4),(3,.2))))
    elif n=="ratsche": [put(fx,x+q*.05,flt(nz(.05),[900,4500],"band")*np.exp(-tt(.05)*70)*.4) for q in range(6)]
    elif n=="sprueh": d=1.6; put(fx,x,flt(nz(d),[1500,8000],"band")*env(int(d*SR),.1,.6)*.075); put(fx,x+.15,flt(nz(.5),[300,1500],"band")*env(int(.5*SR),.05,.3)*.10)
    elif n=="strahl": d=.75; put(fx,x,flt(nz(d),[900,7000],"band")*env(int(d*SR),.02,.35)*.30); put(fx,x+.1,flt(nz(.25),[2500,9000],"band")*np.exp(-tt(.25)*12)*.3)
    elif n=="engel": [put(mu,x+i*.06,akk(m,1.5,.022)*np.exp(-tt(1.5)*1.2),.2+.15*i) for i,m in enumerate((60,64,67,72,76))]; [put(fx,x+.1*i,ring(1568+i*260,1.2,.035),.2+.15*i) for i in range(5)]
    elif n=="platsch": put(fx,x,thud(.7)); d=.9; put(fx,x,flt(nz(d),[400,5000],"band")*np.exp(-tt(d)*6)*.9); [put(fx,x+.25+q*.07,np.sin(2*np.pi*np.cumsum(500+200*q+1500*tt(.06)/.06)/SR)*env(int(.06*SR),.004,.02)*.06,.2+.1*q) for q in range(7)]
exec(z+ende)
