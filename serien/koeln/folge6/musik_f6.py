# musik_f6.py (im Ordner mit timing.json und vo.wav): Kirchenorgel und Geraeusche fuer "Die Hochzeit". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); z='v=sf.read("vo.wav")[0]'; assert z in q; mitte,ende=q.split(z); kopf,rumpf=mitte.split('P=T["mus"]+'); exec(kopf)
# Hochzeitsmusik: "Treulich gefuehrt" (Wagner, gemeinfrei), selbst gesetzt fuer eine Orgel aus Sinuspfeifen
BT=60/96
def orgel(m,d,v): t=tt(d); return sum(a*np.sin(2*np.pi*f(m)*h*(1+e_)*t+h) for h,a in((.5,.30),(1,1),(2,.62),(3,.30),(4,.34),(6,.12),(8,.14)) for e_ in(-.0009,.0011))*env(len(t),.022,.07)*v
LIED=[(0,65,1),(1,70,.75),(1.75,70,.25),(2,70,2),(4,65,1),(5,72,.75),(5.75,69,.25),(6,70,2),(8,65,1),(9,70,.75),(9.75,75,.25),(10,75,1),(11,74,.75),(11.75,72,.25),(12,70,1),(13,69,.75),(13.75,70,.25),(14,72,2),
      (16,65,1),(17,70,.75),(17.75,70,.25),(18,70,2),(20,65,1),(21,72,.75),(21.75,69,.25),(22,70,2),(24,65,1),(25,70,.75),(25.75,74,.25),(26,77,1),(27,74,.75),(27.75,70,.25),(28,67,1),(29,72,.75),(29.75,74,.25),(30,70,2)]
HARM=[(0,46,(58,62,65)),(4,41,(57,60,63)),(6,46,(58,62,65)),(8,46,(58,62,65)),(10,51,(58,63,67)),(12,46,(58,62,65)),(14,41,(57,60,65)),(16,46,(58,62,65)),(20,41,(57,60,63)),(22,46,(58,62,65)),(24,46,(58,62,65)),(28,48,(58,63,67)),(29,41,(57,60,63)),(30,46,(58,62,65))]
def walzer(a,b,v):   # Stelle im Lied haengt an der Filmzeit ab Anfang, Schnitte stolpern nicht
    global mu
    w=np.zeros_like(mu); n0=int(a/(32*BT))
    for n in range(n0,int(b/(32*BT))+1):
        o=n*32*BT
        for p_,m,d in LIED:
            if a-d*BT<o+p_*BT<b and o+p_*BT>=0: put(w,o+p_*BT,orgel(m,d*BT*.94,.040),.45); put(w,o+p_*BT,orgel(m+12,d*BT*.94,.016),.6)
        for j,(p_,g,ak) in enumerate(HARM):
            e_=HARM[j+1][0] if j+1<len(HARM) else 32; d=e_-p_
            if a-d*BT<o+p_*BT<b: put(w,o+p_*BT,orgel(g-12,d*BT*.97,.050),.5); [put(w,o+p_*BT,orgel(m,d*BT*.95,.013),.35+.1*i_) for i_,m in enumerate(ak)]
    x=r.standard_normal(int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*4); x/=np.sqrt((x**2).sum()); w=w+.30*np.stack([fftconvolve(w[:,c_],x)[:len(w)] for c_ in(0,1)],1)   # Kirchenhall
    g=np.zeros(len(mu)); i,j=int(a*SR),min(len(mu),int(b*SR)); g[i:j]=1; g=np.convolve(g,np.ones(960)/960,"same"); w=w*g[:,None]*min(v,1)
    if v<.5: w=sosfilt(butter(2,480,"low",fs=SR,output="sos"),w,axis=0)*2.6   # dumpf durch den Kirchenboden
    mu=mu+w
exec('P=T["mus"]+'+rumpf)
for n,x in T["sfx"]:
    if n=="krach":
        put(fx,x,thud(1.1)); put(fx,x,flt(nz(.5),[300,5000],"band")*np.exp(-tt(.5)*9)*.75); put(fx,x,ring(190,.9,.22,((1,1),(2.3,.6),(3.7,.4))))
        for q_ in range(9): y=x+.04+r.uniform(0,.45); put(fx,y,flt(nz(.06),[900+300*q_,5000],"band")*np.exp(-tt(.06)*60)*.45,r.uniform(.2,.8))   # Splitter
    elif n=="knirsch": put(fx,x,creak(.55,.34)); put(fx,x,flt(nz(.5),200)*env(int(.5*SR),.2,.05)*.9)
    elif n=="riesel": d=1.6; put(fx,x,flt(nz(d),[2500,9000],"band")*env(int(d*SR),.3,.6)*(.4+.6*(r.random(int(d*SR))>.6))*.05,.6)
    elif n=="pfeif": t=tt(.55); put(fx,x,np.sin(2*np.pi*np.cumsum(1500-1500*t)/SR)*env(len(t),.03,.12)*.10)
    elif n=="platsch": d=.8; put(fx,x,flt(nz(d),[400,5000],"band")*np.exp(-tt(d)*6)*.45)
    elif n=="welle": d=1.5; [put(fx,x,flt(nz(d),[250,6000],"band")*env(int(d*SR),.06,.9)*np.exp(-tt(d)*1.4)*.40,w) for w in(.25,.75)]; put(fx,x,flt(nz(d),300)*env(int(d*SR),.05,.8)*.8)
    elif n=="tropfen": [put(fx,x+q_*.27,np.sin(2*np.pi*np.cumsum(700+130*(q_%3)+2600*tt(.07))/SR)*env(int(.07*SR),.003,.05)*.09,.25+.12*q_) for q_ in range(5)]
exec(z+ende)
