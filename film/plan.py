# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F={"8A":("Ach, sind die fleißig!",Q+"K4.wav",2.2,4.1),"8B":("Und der bleibt da drin?",Q+"K4.wav",4.15,None)}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*40); t=0.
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
if V=="1A": D["pov"]=[0,2.6,"pov: Kundin kommt um drei."]; say("K","1A","krause",pre=.25,yell=1); cut("back",1.0)
if V=="1B": D["pov"]=[0,2.8,"pov: Kundin kommt gleich."]; say("K","1B","krause",pre=.25,yell=1); say("M","1B","back",pre=.1)
if V[0]=="2":
    say("M",V,"inside",awake=1)
    if V=="2B": D["sfx"].append(["yawn",t]); cut("inside",1.1,awake=1,yawn=1)
    cut("krause",.8,look=1)
    D["sfx"].append(["yawn",t]) if V!="2B" else 0; cut("inside",1.3,fall=1)
if V[0]=="3":
    brr(1.1,"back"); say("K","3A1","hall",pre=.15); brr(1.0,"hall",point=1); say("K","3A2" if V=="3A" else "3B2","hall",smile=1)
if V[0]=="4":
    say("K",V+"1","wide",pre=.2); D["sfx"].append(["crick",t+.1]); cut("back",1.3); say("K",V+"2","krause",ask=1); D["sfx"].append(["cash" if V=="4A" else "party",t+.1]); brr(1.5,"wide",happy=1)
if V=="5A": brr(.9,"drill"); say("K","5A","krause",look=1); D["snore"].append([t+.05,t+.95]); cut("inside",1.1,peek=1); say("M","5A","inside",peek=1)
if V=="5B": cut("drill",.7); say("K","5B","krause",look=1); D["snore"].append([t+.05,t+.95]); cut("inside",1.1,peek=1); say("M","5B","inside",peek=1)
if V[0]=="6":
    say("K","6B" if V=="6B" else "6A","yell",pre=.08,post=.0,yell=1); D["sfx"].append(["bonk",t+.12]); D["txt"].append([t+.12,t+.6,"BONK!"]); cut("inside",.65,bonk=1,awake=1); say("M",V,"inside",pre=.05,awake=1,panic=1)
    cut("krause",.7,look=1,yell=.3)
if V[0]=="7":
    say("K","7","krause",yell=1); say("M",V,"two",pre=.35)
    if V=="7A": D["sfx"].append(["open",t+.1]); cut("door",1.2)
    cut("krause",.9,look=1)
if V=="8A":
    say("K","8A","krause",pre=.5,look=1); cut("both",.7); D["drill"].append([t,t+.9,0]); D["txt"].append([t,t+.9,"BRRRMMM"]); D["snore"].append([t+1.0,t+1.8]); cut("both",1.9,shake=1); say("F","8A","kundin",pre=.2); D["drill"].append([t,t+1.3,0]); D["txt"].append([t,t+1.3,"BRRRMMM"]); cut("both",1.6,shake=1,lady=1)
if V=="8B":
    cut("back",.5,lady=1); say("F","8B","kundin",pre=.1); say("K","8B","krause",pre=.55,look=1); D["drill"].append([t+.1,t+1.4,0]); D["txt"].append([t+.1,t+1.4,"BRRRMMM"]); cut("back",1.7,lady=1,shake=1)
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.55]] if V[0] in "1238" else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
