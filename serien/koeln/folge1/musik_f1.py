import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; T=json.load(open("timing.json")); N=int(T["dur"]*SR); r=np.random.default_rng(4)
mu=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2))
tt=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:r.standard_normal(int(d*SR))
def flt(x,f,b="low",o=2): return sosfilt(butter(o,f,b,fs=SR,output="sos"),x)
def put(b,t,x,p=.5):
    i=int(t*SR); 
    if i<0 or i>=N: return
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*np.cos(p*np.pi/2)*1.41; b[i:i+len(x),1]+=x*np.sin(p*np.pi/2)*1.41
env=lambda n,a,z:np.clip(np.arange(n)/SR/a,0,1)*np.clip((n-np.arange(n))/SR/z,0,1)
f=lambda m:440*2**((m-69)/12)
def bass(m,d,v): t=tt(d); return np.tanh(2*(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)))*np.exp(-t*4)*env(len(t),.004,.03)*v
def pluck(m,d,v): t=tt(d); return sum(np.sin(2*np.pi*f(m)*h*t)/h**1.3*np.exp(-t*(6+h*2.5)) for h in(1,2,3,4,5))*env(len(t),.002,.03)*v
def clar(m,d,v): t=tt(d); vib=1+.004*np.sin(2*np.pi*5.5*t); return sum(np.sin(2*np.pi*f(m)*h*t*vib)/h for h in(1,3,5,7))*env(len(t),.02,.05)*v
kick=lambda v:np.sin(2*np.pi*(48*tt(.25)+5*(1-np.exp(-tt(.25)*30))))*np.exp(-tt(.25)*14)*v
tok=lambda fq,v:np.sin(2*np.pi*fq*tt(.08))*np.exp(-tt(.08)*70)*v
# Karnevalsmusik, eigene Melodie: Schunkelwalzer mit Tuba, Akkordeon, Trompete, Trommel
B=60/176
def tuba(m,d,v): t=tt(d); return np.tanh(1.8*(np.sin(2*np.pi*f(m)*t)+.5*np.sin(4*np.pi*f(m)*t)+.2*np.sin(6*np.pi*f(m)*t)))*np.exp(-t*3)*env(len(t),.012,.05)*v
def akk(m,d,v): t=tt(d); return sum(np.sign(np.sin(2*np.pi*f(m)*q*t))*.5+np.sin(2*np.pi*f(m)*q*t) for q in(1,1.006))*env(len(t),.012,.05)*v
def tromp(m,d,v): t=tt(d); vib=np.cumsum(1+.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.2,0,1))/SR; return sum(np.sin(2*np.pi*f(m)*h*vib)*np.exp(-h*.38) for h in range(1,9))*env(len(t),.018,.05)*v
AKK=[(48,(64,67,72)),(48,(64,67,72)),(43,(62,65,71)),(43,(62,65,71)),(43,(62,65,71)),(43,(62,65,71)),(48,(64,67,72)),(48,(64,67,72)),(48,(64,67,70)),(48,(64,67,70)),(53,(65,69,72)),(53,(65,69,72)),(50,(66,69,72)),(43,(62,65,71)),(48,(64,67,72)),(48,(64,67,72))]
MEL=[(0,79,2),(2,76,1),(3,79,1),(4,81,1),(5,79,1),(6,77,2),(8,74,1),(9,77,3),(12,77,2),(14,74,1),(15,77,1),(16,79,1),(17,77,1),(18,76,2),(20,72,1),(21,76,3),(24,79,2),(26,76,1),(27,82,1),(28,81,1),(29,79,1),(30,81,2),(32,77,1),(33,84,3),(36,81,1),(37,78,1),(38,74,1),(39,79,1),(40,77,1),(41,74,1),(42,72,3)]
def walzer(a,b,v):   # Takt laeuft ueber die ganze Folge durch, damit Schnitte nicht stolpern
    global mu
    tmp=mu; mu=np.zeros_like(tmp); k=int(a/B)
    while k*B<b:
        x=k*B; bar=(k//3)%16; R,A=AKK[bar]
        if k%3==0: put(mu,x,tuba(R-12+(7 if bar%2 else 0),B*1.3,.17)); put(mu,x,kick(.20))
        else:
            for m in A: put(mu,x,akk(m,B*.55,.016),.66)
            put(mu,x,flt(nz(.09),2200,"high")*np.exp(-tt(.09)*45)*.055,.35)
        k+=1
    n=int(a/(48*B))
    while n*48*B<b:
        for p,m,d in MEL:
            y=(n*48+p)*B
            if a-.3<y<b: put(mu,y,tromp(m,d*B*.9,.055),.42); put(mu,y,tromp(m-(4 if m in(76,81,83,74) else 3),d*B*.9,.028),.6)
        n+=1
    g=np.zeros(len(mu)); i,j=int(a*SR),min(len(mu),int(b*SR)); g[i:j]=1; g=np.convolve(g,np.ones(960)/960,"same"); w=mu*g[:,None]*(v if v<.9 else .5)
    if v<.9: w=sosfilt(butter(2,900 if v<.4 else 1500,"low",fs=SR,output="sos"),w,axis=0)*1.35   # durch die Tuer oder aus dem Radio
    mu=tmp+w
P=T["mus"]+[[T["dur"],0]]
for (a,v),(b,_) in zip(P,P[1:]):
    if v and b>a: walzer(a,b,v)
thud=lambda v:np.sin(2*np.pi*(60*tt(.4)+4*(1-np.exp(-tt(.4)*22))))*np.exp(-tt(.4)*11)*v+flt(nz(.4),900)*np.exp(-tt(.4)*30)*v*1.5
def ring(fq,d,v,ps=((1,1),(2.76,.5),(5.4,.25))): t=tt(d); return sum(a*np.sin(2*np.pi*fq*p*t)*np.exp(-t*(3+p*2)) for p,a in ps)*v
def creak(d,v): t=tt(d); fr=330+130*np.sin(2*np.pi*.8*t)+40*np.sin(2*np.pi*4*t); ph=np.cumsum(fr/8)/SR; return flt(np.exp(-(ph%1)*9)*(.6+.4*nz(d)),[500,3500],"band")*env(len(t),.05,.1)*v
for n,x in T["sfx"]:
    if n=="tel":
        for j in range(2): t=tt(.34); put(fx,x+j*.40,(np.sign(np.sin(2*np.pi*22*t))*.5+.5)*(np.sin(2*np.pi*1480*t)+.6*np.sin(2*np.pi*1870*t))*env(len(t),.004,.05)*.07,.35)
    elif n=="steps":
        for i in range(4): put(fx,x+i*.15,flt(nz(.09),700)*np.exp(-tt(.09)*45)*.45,.8-.1*i)
    elif n=="klopf": put(fx,x,ring(310,.6,.20,((1,1),(2.3,.6),(4.1,.3)))+0); put(fx,x,tok(240,.5))
    elif n=="zipp": put(fx,x,flt(nz(.07),[2500,7000],"band")*np.exp(-tt(.07)*30)*.5); put(fx,x+.10,flt(nz(.4),[300,1500],"band")*env(int(.4*SR),.04,.3)*.12)
    elif n=="pust": put(fx,x,flt(nz(.38),[700,3500],"band")*np.sin(np.pi*tt(.38)/.38)**2*.32)
    elif n=="wisch": put(fx,x,flt(nz(.22),[900,4000],"band")*np.sin(np.pi*tt(.22)/.22)**2*.22)
    elif n=="plopp": t=tt(.16); put(fx,x,np.sin(2*np.pi*np.cumsum(240+900*(t/.16)**2)/SR)*env(len(t),.004,.03)*.15); put(fx,x+.06,flt(nz(.2),[500,2500],"band")*np.exp(-tt(.2)*18)*.06)
    elif n=="spirale": t=tt(1.2); ph=np.cumsum(70+45*np.clip(t/.3,0,1)+5*np.sin(2*np.pi*7*t))/SR; put(fx,x,flt(((ph%1)-.5)+flt(nz(1.2),[700,4000],"band")*.4*(.5+.5*np.sin(2*np.pi*11*t)),[120,5000],"band")*env(len(t),.08,.12)*.15)
    elif n=="klonk": put(fx,x,ring(523,1.3,.32,((1,1),(2.41,.7),(3.9,.4),(6.2,.2)))); put(fx,x,thud(.5))
    elif n=="kratz": t=tt(.55); s_=np.sin(2*np.pi*5.2*t); put(fx,x,flt(nz(.55),[600,5000],"band")*np.abs(s_)*env(len(t),.005,.2)*.42+np.sin(2*np.pi*np.cumsum(420+380*s_)/SR)*env(len(t),.005,.2)*.10)
    elif n=="schnapp":
        for q in range(4): put(fx,x+q*.03,flt(nz(.42),[900+q*250,3200+q*500],"band")*(tt(.42)/.42)**1.5*env(int(.42*SR),.02,.04)*.20,.2+.2*q)
    elif n=="grille":
        for j in range(3): t=tt(.16); put(fx,x+j*.42,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*36*t)>0)*env(len(t),.01,.04)*.06,.7)
    elif n=="streich": put(fx,x,flt(nz(.9),[1200,5000],"band")*(.6+.4*np.sin(2*np.pi*9*tt(.9)))*env(int(.9*SR),.08,.15)*.16,.6)
    elif n=="tusch":   # dreimal Taetaeae
        for j in range(3):
            y=x+j*.52; ch=[(60,64,67,72),(60,65,69,72),(60,64,67,76)][j]
            for m in ch: put(mu,y,tromp(m,.10,.075),.45); put(mu,y+.14,tromp(m,.34 if j<2 else .7,.085),.45)
            put(mu,y+.14,tuba(36,.35,.25)); put(fx,y+.14,thud(.45)); put(fx,y+.14,flt(nz(.5),4000,"high")*np.exp(-tt(.5)*9)*.16)
v=sf.read("vo.wav")[0]; v=np.pad(v,(0,max(0,N-len(v))))[:N]
def verb(x,d,w): i=r.standard_normal(int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*7/d); i/=np.sqrt((i**2).sum()); return x+w*fftconvolve(x,i)[:len(x)]
v=verb(v,.35,.10)
e=np.convolve(np.abs(v),np.ones(4800)/4800,"same"); duck=1-.62*np.clip(e/.03,0,1); duck=np.convolve(duck,np.ones(7200)/7200,"same")
de=np.convolve(np.abs(fx[:N]).mean(1),np.ones(4800)/4800,"same"); d2=1-.35*np.clip(de/.05,0,1)
mix=v[:,None]*1.0+mu[:N]*(duck*d2)[:,None]*.95+fx[:N]*(1-.45*np.clip(e/.03,0,1))[:,None]
mix=np.tanh(mix*1.15); mix/=max(1,abs(mix).max()/.95); sf.write("mix.wav",mix,SR); print("peak",abs(mix).max())
