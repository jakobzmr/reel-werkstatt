# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r14/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Das wird DIESES JAHR noch fertig!'), 'k1': ('ka', 1, 'Es IST noch dieses Jahr!'), 'k2': ('ka', 2, 'Feierabend ist NÄCHSTES JAHR!'), 'k3': ('ka', 3, 'Guten Rutsch!'), 'k4': ('ka', 4, 'Dann bist du jetzt FEST angestellt!'), 'k5': ('ka', 5, 'Marek! Was sind deine Vorsätze?!'), 'k6': ('ka', 6, 'Das schaffst du nie!'), 'k7': ('ka', 7, 'Das war der Vorsatz für LETZTES Jahr!'), 'k8': ('kb', 0, 'Marek! Strom an!'), 'k9': ('kb', 1, 'Marek! Nicht das ROTE!'), 'k10': ('kb', 2, 'Das kostet extra!'), 'k11': ('kb', 3, 'FERTIG! Dieses Jahr!'), 'k12': ('kb', 4, 'Dann haben wir ja noch ein GANZES JAHR!'), 'k13': ('kb', 5, 'Sie haben nicht gesagt, WELCHES Jahr!'), 'k14': ('kb', 6, 'Das wird dieses Jahr noch fertig!'), 'm1': ('m', 0, 'Kurwa, Chef! Noch zehn Minuten.'), 'm2': ('m', 1, 'Kurwa, Chef! Ist Silvester!'), 'm3': ('m', 2, 'Kurwa, ja! Ich nur Probezeit.'), 'm4': ('m', 3, 'Kurwa, Chef! Feierabend machen.'), 'm5': ('m', 4, 'Kurwa, Chef! Vorletztes auch.'), 'm6': ('m', 5, 'Kurwa, Chef! Welches Kabel?'), 'm7': ('m', 6, 'Kurwa, ja! Ich nehm alle.'), 'm8': ('m', 7, 'Kurwa, Chef! Zu spät.'), 'm9': ('m', 8, 'Kurwa, nein! Bis nächstes Silvester.'), 'm10': ('m', 9, 'Kurwa, Chef! Frohes Neues.'), 'z0': ('za', 0, 'Äh… Chef? Welches Jahr?'), 'z1': ('za', 1, 'Äh… also in zehn Minuten.'), 'z2': ('za', 2, 'Äh… Chef? Der Boden ist noch nass!'), 'z3': ('za', 3, 'Äh… bin gut reingerutscht.'), 'z4': ('za', 4, 'Äh… Chef? Ich steck im Estrich fest!'), 'z5': ('za', 5, 'Äh… drei… zwei… eins…'), 'z6': ('za', 6, 'Äh… es ist null Uhr eins.'), 'z7': ('za', 7, 'Äh… frohes Neues?'), 'f0': ('fa', 0, 'Sie haben gesagt: DIESES JAHR!'), 'f1': ('fa', 1, 'Und wo ist mein BAD?!'), 'f2': ('fa', 2, 'Oh, wie schön! Feuerwerk!'), 'f3': ('fa', 3, 'Oh! Ist das Feuerwerk inklusive?'), 'f4': ('fa', 4, 'Das ist ja gar nicht FERTIG!')}
ZV=os.environ.get("STIMME","A").lower()
def wav(w,i):
    if i in X:
        f,n,c=X[i]; f=f.replace("?",ZV); x,sr=sf.read(R4+f+("_mix" if w=="M" else "")+".wav"); q=Z[f]; a_=max(0,q[n][0]-.06); b_=q[n][1]+.14; x=x[int(a_*sr):int(b_*sr)].copy(); g=int(.03*sr); x[-g:]*=np.linspace(1,0,g)
    
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),"same")); k=np.where(e>.04*e.max())[0]; x=x[max(0,k[0]-int(.03*sr)):k[-1]+int(.06*sr)]
    # lange Pausen im Satz kuerzen
    e=np.sqrt(np.convolve(x**2,np.ones(int(.03*sr))/int(.03*sr),"same")); q=e<.05*e.max(); keep=np.ones(len(x),bool); n=0
    for j,z in enumerate(q):
        n=n+1 if z else 0
        if n>.20*sr: keep[j]=False
    x=x[keep]; x=resample_poly(x,SR//400,int(sr)//400) if sr%400==0 else np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x); return c,x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
def say(w,i,shot,pre=.05,post=.10,**k):
    global t; c,x=wav(w,i); a=t+pre; n=int(a*SR); vo[n:n+len(x)]+=x; b=a+len(x)/SR; D["lines"].append([round(a,3),round(b,3),w,c]); cut(shot,b+post-t,**k); return a,b
def cut(shot,d,**k):
    global t; D["shots"].append([round(t,3),round(t+d,3),shot,k]); t+=d
def brr(d,shot,**k): D["drill"].append([t+.05,t+d-.1,1 if shot=="hall" else 0]); D["txt"].append([t+.05,t+d-.1,"BRRRMMM"]); cut(shot,d,shake=1,**k)
def mid(fr,shot,**k):
    a,b,s,q=D["shots"].pop(); m=round(a+(b-a)*fr,3); D["shots"]+=[[a,m,s,q],[m,b,shot,k]]


N=int(V[:-1]); A=V[-1]=="A"; B0=dict(ep="silvester")
def cu(s,d,**q): cut(s,d,**{**B0,**q})
def k(i,s="kg",**q): say("K",f"k{i}",s,**{**B0,**q})
def m(i,s="mg",**q): say("M",f"m{i}",s,**{**B0,**q})
def z(i,s="zg",**q): say("Z",f"z{i}",s,**{**B0,**q})
def f(i,s="fg",**q): say("F",f"f{i}",s,**{**B0,**q})
def fx(n,d=0): D["sfx"].append([n,t+d])
def bumm(w): fx("crack",.0); fx("slam",.12); fx("bonk",.14); fx("party",.5); cu("weit",1.5,wer=w,boom=.12)
D["pov"]=[0,99,{1:"Silvester, 23:50 Uhr",2:"23:54 Uhr",3:"23:58 Uhr",4:"23:59 Uhr",5:"0:01 Uhr"}[N]]
if V=="1A": k(0,yell=1); z(0,gz=1); m(1,post=.15)
if V=="1B": f(0,gf=1,zoom=1); k(1,an=.7); m(1,post=.15)
if V=="1C": m(2,zoom=1); k(2,yell=1); z(1,gz=2,post=.2)
if V=="2A": z(2,"weit",wer="KZM",gz=1); k(3,yell=1); fx("crawl",.0); fx("slam",.3); cu("zl",.9,rutsch=1); z(3,"zl",post=.25)
if V=="2B": z(4,"zs",gz=2); k(4,an=.1); m(3,post=.2)
if V=="3A": k(5,"weit",wer="KM",yell=1); m(4,g=1); k(6,an=.1,post=.2)
if V=="3B": f(1,"weit",wer="KFM",gf=1); k(7,an=.4); m(5,post=.2)
if V=="4A": k(8,yell=1); m(6,kabel=1); z(5,gz=1); m(7,kabel=1,zoom=1); bumm("KFM"); f(2,dunkel=1,post=.2)
if V=="4B": k(9,yell=1); m(8,kabel=1,zoom=1); bumm("KFM"); f(3,dunkel=1); k(10,an=.1,dunkel=1,post=.2)
if N==5:
    B0["dunkel"]=1
    if A: k(11,yell=1); z(6,gz=1); k(12,an=.05); m(9,nein=1,post=.1)
    else: f(4,"weit",wer="KFM",gf=1); k(13,an=.1); m(10); z(7,gz=2,post=.1)
    T1=t; fx("party",-.3); fx("slam",.55); cu("tot",1.7); D["povs"]=[[0,T1,"0:01 Uhr"],[T1,99,"Folgen! Fertig wird es eh nie."]]
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
