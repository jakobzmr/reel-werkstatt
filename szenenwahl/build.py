import json,sys,os,numpy as np,soundfile as sf,subprocess
from math import gcd
from scipy.signal import resample_poly
SR=48000; dummy='dummy' in sys.argv; PICK=[a for a in sys.argv[1:] if a!='dummy']
TX={"B0":"Marek! Um drei Uhr kommt die Kundin! Dann steht die Küche!","B0b":"Marek! Was ist das denn hier? In einer Stunde kommt die Kundin!",
"M0":"Spokojnie, Szefie! Küche ist fast fertig. Muss ich nur noch, kurwa, schnell machen Siphon.","M0b":"Szefie, bez stresu! Erst Kaffee, dann Küche.","M0c":"Um drei? Kurwa, um drei ich bin schon zu Hause!",
"M6":"Kurwa mać, ist eng hier!","M6b":"Kurwa, wo ist Licht?",
"B1":"Hören Sie das, Frau Schmidt? Der Mann ist eine Maschine!","B1b":"Hören Sie das, Frau Schmidt? Der macht nicht mal Pause!",
"B2":"Na, Marek? Alles im Lot?","B3":"Machst du heute Überstunden?","B4":"Und? Willst du mehr Geld?","B3b":"Marek! Kommst du auch am Samstag?","B4b":"Und… Feierabend?",
"B5":"Moment mal. Das ist doch kein Bohrer.","B5b":"Akku leer? Moment mal… Und wer bohrt dann weiter?",
"M1":"Mamo… jeszcze pięć minut…","M1b":"Kurwa… nie teraz…",
"B6":"","B6b":"Feierabend!","M2":"Kurwa! Szefie! Nie, nie! Ich teste nur Schrank!","M2b":"Kurwa! Schon? Dann bis morgen, Szefie!","M2c":"Kurwa! Eee… Amen.",
"B7":"Du hast geschlafen!","M3":"No kurwa, hören Sie mal, wie leise ist Schrank!","M4":"Soft-Close. Prima Qualität.","M3b":"Nein, Szefie! Ich hab nur Augen kontrolliert. Von innen.","M4b":"Alles dicht, kurwa.",
"B8":"Kurwa! Rutsch mal, Marek.","M5":"Proszę, Szefie. Ist noch Platz.","K0":"Hallo? Herr Krause?","K1":"Ach… sind die fleißig!","K2":"Und der bleibt da drin?","B9":"Kurwa… Der ist eingebaut."}
SUB={"M1":"(Mama… noch fünf Minuten…)","M1b":"(… nicht jetzt …)","M0b":None}
CUT={} if dummy else json.load(open("cuts.json"))   # id -> [wav,start,end,tempo]
MAXP={"B9":.5,"B4b":.4,"B5b":.3,"M1b":.3,"M2c":.35,"B8":.55,"M1":.3,"K1":.3,"B5":.3}
def isl(x,sr):
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same")); q=np.where(e>.03*e.max())[0]; br=np.where(np.diff(q)>.12*sr)[0]
    return list(zip(np.r_[q[0],q[br+1]],np.r_[q[br],q[-1]]))
def clip(i):
    if dummy: return np.zeros(int((len(TX[i])/15+.4)*SR))
    f,a,b,k=CUT[i]; x,sr=sf.read(f); x=x if x.ndim==1 else x[:,0]; x=x[int(a*sr):int(b*sr) if b else None]
    x=resample_poly(x,SR//gcd(SR,sr),sr//gcd(SR,sr))
    if k!=1: sf.write("a_.wav",x,SR); subprocess.run(["ffmpeg","-v","error","-y","-i","a_.wav","-af",f"rubberband=tempo={k}","b_.wav"],check=True); x=sf.read("b_.wav")[0]
    o=[];pv=None
    for a,b in isl(x,SR):
        a=max(0,a-int(.04*SR)); b=min(len(x),b+int(.07*SR))
        if pv is not None: o.append(np.zeros(int(min(MAXP.get(i,.18)*SR,max(0,a-pv)))))
        s=x[a:b].copy(); n=min(len(s)//2,int(.012*SR)); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); o.append(s); pv=b
    y=np.concatenate(o); y=y/np.sqrt((y[abs(y)>.02]**2).mean())*{"B6":.2,"M1":.085,"M1b":.085}.get(i,.13); return np.tanh(y*1.1)/1.1
t=0; shots=[];lines=[];drill=[];snore=[];tags=[];mus=[];sfx=[];bounds=[]
CL={}
def shot(k,**o): shots.append(dict(k=k,t=round(t,3),o=o)); return shots[-1]["o"]
def say(i,gap=0):
    global t
    if i not in CL: CL[i]=clip(i)
    t+=gap; d=len(CL[i])/SR; lines.append(dict(id=i,s=t,e=t+d)); t+=d
def dr(at,d,w=0): drill.append([at,at+d,w])
def sno(at,d=.85): snore.append([at,at+d])
def gr(a,b,lead=1,v=1): mus.append(["g",a,b,lead,v])
def lu(a,b): mus.append(["l",a,b])
def fxs(n,at): sfx.append([n,at])
def s1(v):
    global t; a=t; shot("hook"); fxs("slam",t+.05); say("B0" if v=="A" else "B0b",.2); t+=.12; gr(a,t)
def s2(v):
    global t; a=t; o=shot("marek"); say({"A":"M0","B":"M0b","C":"M0c"}[v],.25); gr(a,t+.1,1,.8); o["yawn"]=.1+t-a; fxs("yawn",t+.1); y=t+.4; t+=1.2
    if v=="B": o["sip"]=1
    c=t; o=shot("crawl"); fxs("crawl",c); say("M6b" if v=="B" else "M6",.75); o["zz"]=t-c+.25; t+=1.1; lu(y,t)
def s3(v):
    global t; a=t; shot("inside"); tags.append(["5 MINUTEN SPÄTER",t,t+1.5]); sno(t+.5); dr(t+1.25,.75); sno(t+2.25); dr(t+3.0,.75); lu(a+.05,a+3.9); t+=3.95
    h=t; shot("hall"); dr(t+.05,.7,3); say("B1" if v=="A" else "B1b",.8); dr(t+.05,.6,3); t+=.7; gr(h,t)
def s4(v):
    global t; a=t; fxs("steps",t+.02)
    if v=="A": shot("quiz"); say("B2",.35); dr(t+.15,.55); t+=.85
    b=t; o=shot("quiz",z=1.1,g="hips",crick=9); say("B3" if v=="A" else "B3b",.05 if v=="A" else .45); o["crick"]=t-b+.25; fxs("crick",t+.25); gr(a,t+.02); t+=1.75
    shot("quiz",z=1.02,money=1 if v=="A" else 2,wide=1); say("B4" if v=="A" else "B4b",.05); dr(t+.12,1.75); fxs("cash" if v=="A" else "party",t+.12); gr(t+.12,t+2.0,1,1.1); t+=2.0
def s5(v):
    global t; shot("boss",smile=1,lx=-.5,ly=.8,g="hips"); dr(t+.15,.95,2); sno(t+1.25,.95); t+=2.15
    shot("boss",sus=1,a=.9,z=1.18,frown=1,lx=-.5,ly=.8); say("B5" if v=="A" else "B5b",.15); sno(t+.1,.8) if v=="B" else 0; t+=.25 if v=="A" else 1.0
    a=t; shot("found",open=1); fxs("open",t); sno(t+.55,.7); say("M1" if v=="A" else "M1b",1.25); t+=.3; lu(a+.1,t-.05)
def s6(v):
    global t
    if v=="B": shot("boss",lx=-.5,ly=.8,smile=1,creep=.14,z=1.15); say("B6b",.35); t+=.15
    else: shot("boss",yell=1,a=1.1,g="fists",creep=.15); say("B6",.05); t+=.02
    o=shot("bonk"); fxs("bonk",t+.18); say({"A":"M2","B":"M2b","C":"M2c"}[v],.75); o["amen"]=v=="C"; t+=.3 if v!="C" else .6
def s7(v):
    global t; shot("boss",a=1.1,g="point",frown=1); say("B7",.08); t+=.25
    a=t; o=shot("cool"); say("M3" if v=="A" else "M3b",.15); c=t+.35; t+=.25; say("M4" if v=="A" else "M4b",.1); k=max(c+1.7,t+.15); o["close"]=c-a; o["klick"]=k-a; fxs("close",c); fxs("klick",k); t=k+.8
def s8(v):
    global t
    if v=="A":
        shot("boss",look=1,droop=.75,a=.1,creep=.05); fxs("sigh",t+.15); say("B8",1.35); t+=.3
        shot("crack"); fxs("crack",t); say("M5",.4); t+=.3
        a=t; o=shot("end",two=1); fxs("walk",t); tags.append(["15:00 UHR",t,t+1.5]); dr(t+.3,.6,0); dr(t+1.05,.6,1); say("K0",.95); dr(t+.1,.5,0); dr(t+.65,.5,1); t+=1.1; lu(a+.1,t); w=t; o["awe"]=t-a; say("K1",.1)
        for j in range(4): dr(t+.1+j*.5,.42,j%2)
        t+=2.3; gr(w+.05,t-.35,1,1.05); fxs("fin",t-.38)
    else:
        a=t; o=shot("end2"); fxs("walk",t); tags.append(["15:00 UHR",t,t+1.5]); dr(t+.4,.6,0); sno(t+1.2,.7); say("K2",1.3); dr(t+.1,.6,0); t+=.8; lu(a+.1,t)
        shot("boss",look=1,droop=.75,a=.1,creep=.05); fxs("sigh",t+.1); say("B9",1.2); w=t; t+=.35
        shot("end2",z=1.04,late=1); dr(t+.1,.6,0); dr(t+.9,.6,0); t+=2.0; gr(w+.05,t-.35,1,1.05); fxs("fin",t-.38)
for p in PICK: bounds.append([p,t]); {"1":s1,"2":s2,"3":s3,"4":s4,"5":s5,"6":s6,"7":s7,"8":s8}[p[0]](p[1])
dur=t; N=int(dur*SR); vo=np.zeros(N); 
for l in lines: a=int(l["s"]*SR); c=CL[l["id"]]; vo[a:a+len(c)]+=c[:N-a]
fr=int(SR/30); env=[float(np.sqrt((vo[i*fr:(i+2)*fr]**2).mean())) for i in range(int(dur*30)+2) if i*fr<N]; env=[min(1,e/.16) for e in env]
if dummy: env=[.5+.5*np.sin(i*1.3) for i in range(len(env))]
caps=[]
for l in lines:
    tx=TX[l["id"]]
    if not tx: continue
    a=l["s"]; W=tx.split(); vs=np.cumsum([0]+[len(w)+1.5+(3 if w[-1] in ".!?…" else 0) for w in W]); tt=l["s"]+vs/vs[-1]*(l["e"]-l["s"])
    ch=[[]]
    for w,x in zip(W,tt):
        ch[-1].append(dict(w=w,t=float(x)))
        if l["id"][:2]!="M1" and (sum(len(q["w"])+1 for q in ch[-1])>26 or (w[-1] in ".!?" and len(ch[-1])>1)): ch.append([])
    ch=[c for c in ch if c]
    for j,c in enumerate(ch): caps.append(dict(w=l["id"][0],s=c[0]["t"],e=ch[j+1][0]["t"] if j+1<len(ch) else l["e"]+.12,words=c,sub=SUB.get(l["id"])))
json.dump(dict(dur=dur,shots=shots,lines=lines,drill=drill,snore=snore,tags=tags,mus=mus,sfx=sfx,bounds=bounds,env=env,caps=caps),open("timing.json","w"))
sf.write("vo.wav",vo,SR); print("dur",round(dur,1)); [print(l["id"],round(l["s"],2),round(l["e"]-l["s"],2)) for l in lines] if not dummy else 0
