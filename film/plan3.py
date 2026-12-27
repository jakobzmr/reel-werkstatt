# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
def wav(w,i):
    if w=="F": c,p,a,b=F[i]; x,sr=sf.read(p); x=x if x.ndim==1 else x.mean(1); x=x[int(a*sr):int(b*sr) if b else None]
    else: c=(K if w=="K" else M)[i][0]; x,sr=sf.read(f"{LD}{w}{i}.wav")
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),"same")); k=np.where(e>.04*e.max())[0]; x=x[max(0,k[0]-int(.03*sr)):k[-1]+int(.06*sr)]
    # lange Pausen im Satz kuerzen
    e=np.sqrt(np.convolve(x**2,np.ones(int(.03*sr))/int(.03*sr),"same")); q=e<.05*e.max(); keep=np.ones(len(x),bool); n=0
    for j,z in enumerate(q):
        n=n+1 if z else 0
        if n>.28*sr: keep[j]=False
    x=x[keep]; x=resample_poly(x,SR//400,int(sr)//400) if sr%400==0 else np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x); return c,x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
def say(w,i,shot,pre=.12,post=.18,**k):
    global t; c,x=wav(w,i); a=t+pre; n=int(a*SR); vo[n:n+len(x)]+=x; b=a+len(x)/SR; D["lines"].append([round(a,3),round(b,3),w,c]); cut(shot,b+post-t,**k); return a,b
def cut(shot,d,**k):
    global t; D["shots"].append([round(t,3),round(t+d,3),shot,k]); t+=d
def brr(d,shot,**k): D["drill"].append([t+.05,t+d-.1,1 if shot=="hall" else 0]); D["txt"].append([t+.05,t+d-.1,"BRRRMMM"]); cut(shot,d,shake=1,**k)
def mid(fr,shot,**k):
    a,b,s,q=D["shots"].pop(); m=round(a+(b-a)*fr,3); D["shots"]+=[[a,m,s,q],[m,b,shot,k]]
if V=="1A": D["pov"]=[0,9,"pov: Handwerker sieht den Pfusch vom Vorgänger."]; say("K","1A","kr",pre=.06,auf=1,an=.5); mid(.42,"werk",zeig=1); D["sfx"].append(["crack",t]); cut("pfusch",.8)
if V=="1B": D["pov"]=[0,9,"pov: Handwerker sieht den Pfusch vom Vorgänger."]; D["sfx"].append(["crack",.05]); cut("pfusch",.55); say("K","1B","kr",pre=.02,yell=1); mid(.62,"werk",zeig=1)
if V=="2A": say("K","2A","werk",zeig=1); mid(.5,"kr",nein=1,an=.8)
if V=="2B": say("K","2B","kr",yell=1); D["sfx"].append(["crack",t]); cut("pfusch",.6)
if V=="3A": say("M","3A","mk",g=1); cut("kr",.75,nick=1)
if V=="3B": say("M","3B","mk",nein=1); cut("kr",.75,nick=1)
if V=="3C": say("M","3C","mk",g=1); cut("kr",.75,nick=1)
if V=="4A": cut("lady",.35); say("F","1","lady",pre=.05,post=.45); D["sfx"].append(["crick",t+.35]); cut("trio",2.1)
if V=="4B": cut("lady",.3); say("F","2","lady",pre=.05); D["sfx"].append(["klick",t+.42]); cut("schild",1.25); D["sfx"].append(["crick",t+.25]); cut("trio",1.8)
if V=="5A": say("K","5A","kr",look=1,an=0); D["sfx"]+=[["crack",t+.05],["slam",t+.45+.37]]; cut("werk",1.5,fall=.45)
if V=="5B": say("K","5B","kr",an=0,look=1); say("M","5B","mk",g=2,nein=1)
if V=="5C": say("K","5C","kr",an=0,look=1,nick=1); D["sfx"]+=[["crack",t+.05],["slam",t+.45+.37]]; cut("werk",1.5,fall=.45)
if V=="6A": say("F","3","lady",zeig=1); say("K","6A","kr",pre=.3,an=.2); D["sfx"].append(["cash",t]); cut("lady",1.0,zoom=1)
if V=="6B": D["pov"]=[0,9,"Zwei Wochen später"]; cut("pfusch",.6,ab=1); say("K","1A","kr",pre=.05,auf=1,an=.5); say("F","4","lady",pre=.0,post=.25,zeig=1,zoom=1)
if V[0]=="0": say("F","1","lady",pre=.15); say("F","3","lady",pre=.1,post=.4,zeig=1)
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if V[0] in "1236" else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
