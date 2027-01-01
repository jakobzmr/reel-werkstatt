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
# Baustellen-Groove: Holzblock + Hammer als Schlagzeug, schleichender Bass, Klarinette
B=60/112
mel=[(0,69,.5),(.75,72,.25),(1,71,.5),(1.5,69,.5),(2.5,64,.5),(3,65,.25),(3.5,64,.5),(4,62,.5),(4.75,65,.25),(5,64,.5),(5.5,62,.5),(6.5,59,.5),(7,60,.25),(7.5,57,.5)]
root=[45,45,50,50,45,45,40,40]
def groove(a,b,lead=1,v=1):
    k=0
    while a+k*B/2<b-.05:
        x=a+k*B/2; bt=k/2; R=root[int(bt//2)%8]
        if k%2==0: put(mu,x,bass(R+(7 if k%4==2 else 0),B*.8,.17*v)); put(mu,x,kick(.22*v) if k%4==0 else tok(640,.14*v)+flt(nz(.08),1800,"high")*np.exp(-tt(.08)*60)*.05*v)
        else:
            for m in(R+24,R+27+(R==40),R+31): put(mu,x,pluck(m,.22,.022*v),.65)
        put(mu,x,tok([1500,1100,1250,1100][k%4],.035*v),.3); k+=1
    if lead:
        L=8*B; n=0
        while a+n*L<b:
            for p,m,d in mel:
                if a+n*L+p*B+d*B<b: put(mu,a+n*L+p*B,clar(m,d*B*.85,.03*v),.4)
            n+=1
def lull(a,b):  # Schlaflied auf der Spieluhr
    q=[76,79,79,76,79,79,76,79,84,83,81,81,79]; du=[.5,.5,1.5]*2+[.5,.5,1,1,1,.5,1.5]; x=a;i=0
    while x<b-.2: put(mu,x,pluck(q[i%13],1.1,.06),.45); put(mu,x,pluck(q[i%13]+12,.6,.015),.6); x+=du[i%13]*.42; i+=1
for q in T["mus"]:
    if q[0]=="g": groove(q[1],q[2],q[3],q[4])
    else: lull(q[1],q[2])
def drill(d,die=0,big=0):
    t=tt(d); n=len(t); sp=np.clip(t/.09,0,1)*np.clip((d-t)/.12,0,1)**.6
    if die: sp=np.clip(t/.06,0,1)*(1-t/d)**.8*(.55+.45*np.sign(np.sin(2*np.pi*5.2*t)))
    if big: sp*=.8+.2*np.sin(2*np.pi*3.3*t)
    ph=np.cumsum(60+145*sp)/SR; y=((ph%1)-.5)+.45*np.sin(2*np.pi*ph*9)+.3*np.sin(2*np.pi*ph*14+1)+flt(nz(d),[900,5000],"band")*.35
    return flt(np.tanh(y[:n]*1.6),[140,6500],"band")*np.sqrt(np.clip(sp,0,1))*.17
for a,b,w in T["drill"]:
    y=drill(b-a,w==2,b-a>1.5)
    if w==3: y=flt(y,1100)*1.5
    put(fx,a,y,{1:.32}.get(w,.5))
def snore(d):
    t=tt(d); fr=30+7*np.sin(2*np.pi*1.1*t)+1.5*flt(nz(d),6)*8; ph=np.cumsum(fr)/SR; g=np.exp(-((ph%1)*4.2))
    y=flt(nz(d),[180,900],"band")*g*2.6+flt(nz(d),[1100,2400],"band")*g*.8+np.sin(2*np.pi*ph*3)*g*.35
    return y*env(len(t),d*.35,.12)*.30
def pfff(d=.6): return flt(nz(d),[400,1800],"band")*env(int(d*SR),.08,.4)*.07
for a,b in T["snore"]: put(fx,a,snore(b-a)); put(fx,b+.12,pfff())
thud=lambda v:np.sin(2*np.pi*(60*tt(.4)+4*(1-np.exp(-tt(.4)*22))))*np.exp(-tt(.4)*11)*v+flt(nz(.4),900)*np.exp(-tt(.4)*30)*v*1.5
def ring(fq,d,v,ps=((1,1),(2.76,.5),(5.4,.25))): t=tt(d); return sum(a*np.sin(2*np.pi*fq*p*t)*np.exp(-t*(3+p*2)) for p,a in ps)*v
def creak(d,v): t=tt(d); fr=330+130*np.sin(2*np.pi*.8*t)+40*np.sin(2*np.pi*4*t); ph=np.cumsum(fr/8)/SR; return flt(np.exp(-(ph%1)*9)*(.6+.4*nz(d)),[500,3500],"band")*env(len(t),.05,.1)*v
for n,x in T["sfx"]:
    if n=="slam": put(fx,x,thud(.7)); put(fx,x+.05,flt(nz(.25),2500)*np.exp(-tt(.25)*18)*.25)
    elif n=="yawn": put(fx,x,flt(nz(1.1),[300,1500],"band")*np.sin(np.pi*tt(1.1)/1.1)**2*.10)
    elif n=="crawl":
        for i in range(4): put(fx,x+.08+i*.17,flt(nz(.12),[300,2200],"band")*env(int(.12*SR),.02,.08)*.16,.4+.06*i)
        put(fx,x+.68,thud(.28))
    elif n=="steps":
        for i in range(3): put(fx,x+i*.13,flt(nz(.09),700)*np.exp(-tt(.09)*45)*.45,.8-.08*i)
    elif n=="crick":
        for j in range(3): t=tt(.16); put(fx,x+j*.42,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*36*t)>0)*env(len(t),.01,.04)*.05,.7)
    elif n=="cash":
        for j in range(6): put(fx,x+.1+j*.26,ring(2093+j*140,.6,.035),.3+.07*j)
    elif n=="party":
        for j in range(3):
            put(fx,x+.1+j*.5,thud(.25)); 
            for q in range(4): put(fx,x+.16+j*.5+q*.04,flt(nz(.05),3000,"high")*np.exp(-tt(.05)*70)*.3,.2+.2*q)
    elif n=="pling": put(fx,x,ring(1568,.9,.10)); put(fx,x+.11,ring(2093,1.1,.12))
    elif n=="kritz":
        for j in range(2): put(fx,x+j*.11,flt(nz(.09),[1800,6000],"band")*env(int(.09*SR),.02,.03)*.11,.6)
    elif n=="open": put(fx,x,creak(.55,.35))
    elif n=="bonk":
        put(fx,x,thud(.95)); put(fx,x,ring(415,1.6,.22))
        for j in range(5): put(fx,x+.3+j*.13,ring(2300+300*(j%3),.3,.025),.3+.1*j)
    elif n=="close": put(fx,x,flt(nz(1.7),[500,1700],"band")*np.linspace(1,.1,int(1.7*SR))*env(int(1.7*SR),.1,.2)*.05)
    elif n=="knock":
        for i in range(3): put(fx,x+i*.33,tok(210,.8)+flt(nz(.08),1500)*np.exp(-tt(.08)*70)*.5)
    elif n=="chew":
        for i in range(4): put(fx,x+i*.2,flt(nz(.1),[600,3500],"band")*env(int(.1*SR),.01,.06)*.16)
    elif n=="klick": put(fx,x,tok(2100,.4)); put(fx,x+.03,tok(900,.25))
    elif n=="sigh": put(fx,x,flt(nz(.9),[250,900],"band")*np.sin(np.pi*tt(.9)/.9)*.05)
    elif n=="crack": put(fx,x,creak(.4,.3))
    elif n=="walk":
        for i in range(4): put(fx,x+.1+i*.21,tok(700,.12)+flt(nz(.08),2500)*np.exp(-tt(.08)*60)*.12,.9-.1*i)
    elif n=="hupe":
        for a_,d_ in((0,.16),(.22,.5)): q=tt(d_); put(fx,x+a_,np.tanh(3*(np.sin(2*np.pi*392*q)+np.sin(2*np.pi*494*q)))*env(len(q),.01,.03)*.13)
    elif n=="motor": q=tt(1.5); fr=46+50*q; ph=np.cumsum(fr)/SR; put(fx,x,flt(np.tanh(3*np.sin(2*np.pi*ph)+1.5*np.sin(4*np.pi*ph))+.5*nz(1.5),700)*env(len(q),.08,.7)*.22)
    elif n=="reifen": q=tt(.7); put(fx,x,(np.sin(2*np.pi*np.cumsum(1250+120*np.sin(2*np.pi*11*q)-260*q)/SR)*.6+flt(nz(.7),[1000,3200],"band")*.6)*env(len(q),.03,.3)*.15)
    elif n=="gong": put(fx,x,ring(660,1.2,.10)); put(fx,x+.35,ring(523,1.4,.10))
    elif n=="fin":
        for q in(45,57,60,64,69): put(mu,x,pluck(q,.5,.05))
v=sf.read("vo.wav")[0]; v=np.pad(v,(0,max(0,N-len(v))))[:N]
def verb(x,d,w): i=r.standard_normal(int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*7/d); i/=np.sqrt((i**2).sum()); return x+w*fftconvolve(x,i)[:len(x)]
v=verb(v,.35,.10)
e=np.convolve(np.abs(v),np.ones(4800)/4800,"same"); duck=1-.62*np.clip(e/.03,0,1); duck=np.convolve(duck,np.ones(7200)/7200,"same")
de=np.convolve(np.abs(fx[:N]).mean(1),np.ones(4800)/4800,"same"); d2=1-.35*np.clip(de/.05,0,1)
mix=v[:,None]*1.0+mu[:N]*(duck*d2)[:,None]*.95+fx[:N]*(1-.45*np.clip(e/.03,0,1))[:,None]
mix=np.tanh(mix*1.15); mix/=max(1,abs(mix).max()/.95); sf.write("mix.wav",mix,SR); print("peak",abs(mix).max())
