# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines2 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L2/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f2.json"))
F={k:(a,Q+b,c,d) for k,(a,b,c,d) in F.items()}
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
O1=[0,0]
D["pov"]=[0,3.0,"pov: Kundin hat Reklamation."]
say("F","1","tel",pre=.2); brr(.9,"tel",um=1)
say("K","h1","buero",pre=.12); say("F","2","tel",pre=.08); cut("buero",.55,look=1); say("K","h2","buero",pre=.05)
brr(1.2,"front"); say("K","v1","kr",pre=.1); D["sfx"].append(["knock",t+.1]); cut("front",1.15,knock=1); say("M","b","front",pre=.05,schreck=1)
op=t; D["sfx"].append(["open",t+.05]); cut("offen",1.0,op=[0,1],blinz=1,sp=1.6); say("M","z","offen",pre=.05,op=1)
re=t; say("K","m1","kr",yell=1); say("M","mo","offen",op=1,pre=.2); say("K","m2","kr",yell=1,pre=.08); say("M","mi","offen",op=1); cut("kr",.75,look=1); say("K","s1","kr",pre=.02,nick=1)
say("F","3","lady",zeig=1); D["sfx"].append(["chew",t+.05]); cut("offen",.9,op=1,kau=1); say("M","w","offen",op=1,pre=.05)
say("F","4","lady"); say("K","e1","kr",pre=.3)
lu=t; say("M","g","offen",op=1,pre=.15); D["sfx"]+=[["close",t],["klick",t+1.25]]; cut("offen",1.4,op=[1,0],schlaf=1,sp=1.1); D["snore"].append([t+.1,t+.9]); cut("front",1.0,cam=1); brr(1.3,"front",cam=1)
D["dur"]=round(t,3); D["mus"]=[["g",0,op-.1,1,.5],["g",re,lu,1,.5],["l",lu,t+.5]]; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
