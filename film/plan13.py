# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r15/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Ab heute wird hier NICHT mehr geflucht!'), 'k1': ('ka', 1, 'EIN EURO!'), 'k2': ('ka', 2, 'Neues Jahr, neue Regeln!'), 'k3': ('ka', 3, 'Jedes „Kurwa“ kostet EINEN Euro!'), 'k4': ('ka', 4, 'Das war ein ZITAT!'), 'k5': ('ka', 5, 'KEINE Flatrate!'), 'k6': ('ka', 6, 'Es ist acht Uhr ZEHN!'), 'k7': ('ka', 7, 'Sag doch einfach: Ach, du meine Güte!'), 'k8': ('ka', 8, 'FÜNF Euro!'), 'k9': ('kb', 0, 'Welche KURVE?!'), 'k10': ('kb', 1, 'Das Rohr ist doch GERADE!'), 'k11': ('kb', 2, 'Vierzigtausend.'), 'k12': ('kb', 3, 'Wofür denn das?'), 'k13': ('kb', 4, 'Siehst du, Marek? Es geht auch OHNE!'), 'k14': ('kb', 5, 'KUUURWAAAAAAA!'), 'k15': ('kb', 6, 'Davon fahren wir in den Urlaub!'), 'k16': ('kb', 7, 'ZWEI Euro!'), 'm1': ('m', 0, 'Kurwa, Chef! Mein Daumen!'), 'm2': ('m', 1, 'Kurwa, Chef! Ist zu teuer!'), 'm3': ('m', 2, 'Kurwa, Chef! Gibt Flatrate?'), 'm4': ('m', 3, 'Kurwa, Chef! Ist erst Frühstück!'), 'm5': ('m', 4, 'Ach, du meine Güte… KURWA!'), 'm6': ('m', 5, 'Kurwa, Chef! Warum?'), 'm7': ('m', 6, 'Kurwa, Chef! Ich meine KURVE!'), 'm8': ('m', 7, 'Kurwa, Chef! Jetzt nicht mehr!'), 'm9': ('m', 8, 'Kurwa, Chef! Gute Frau!'), 'm10': ('m', 9, 'Kurwa, Chef! Aussprache perfekt!'), 'm11': ('m', 10, 'Kurwa, Chef! Nach Polen!'), 'z0': ('za', 0, "Äh… Chef? Sie haben's gerade gesagt."), 'z1': ('za', 1, 'Äh… Chef? Die Kasse ist voll.'), 'z2': ('za', 2, 'Äh… das macht einen Euro.'), 'z3': ('za', 3, 'Äh… Chef? Das sind sechshundert Euro!'), 'f0': ('fa', 0, 'Herr Krause? Was kostet denn mein Bad?'), 'f1': ('fa', 1, 'KURWA!'), 'f2': ('fa', 2, 'Hier! Fünfzig Euro im Voraus!'), 'f3': ('fa', 3, 'Für die RECHNUNG!')}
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


N=int(V[:-1]); A=V[-1]=="A"; B0=dict(ep="neujahr",voll={1:.02,2:.60 if V[-1]=="A" else .92,3:.90,4:.94,5:.97}[N])
def cu(s,d,**q): cut(s,d,**{**B0,**q})
def k(i,s="kg",**q): say("K",f"k{i}",s,**{**B0,**q})
def m(i,s="mg",**q): say("M",f"m{i}",s,**{**B0,**q})
def z(i,s="zg",**q): say("Z",f"z{i}",s,**{**B0,**q})
def f(i,s="fg",**q): say("F",f"f{i}",s,**{**B0,**q})
def fx(n,d=0): D["sfx"].append([n,t+d])
E_=dict({1:0,2:41,3:50,4:88,5:599})[N]; PV=[]
def topf(s): PV.append([t,s])
def eur(n=1,d=-.35):   # Muenze faellt, Zaehler springt
    global E_; E_+=n; fx("pling",d); PV.append([t+d,f"Kurwa-Kasse: {E_} Euro"])
if N>1: topf(f"Kurwa-Kasse: {E_} Euro")
else: topf("Jedes „Kurwa“ = 1 Euro")
if V=="1A": fx("bonk",.0); m(1,rot=1,zoom=1,daumen=1,pre=.0); eur(); k(1,yell=1); m(2); eur(); k(16,yell=1,post=.15)
if V=="1B": fx("slam",.0); k(0,yell=1,pre=.14); m(6,post=.1); eur(1,-.3); k(1,yell=1); k(2,an=.2,post=.15)
if V=="1C": k(3,yell=1,pre=.0); eur(); z(0,gz=1); k(4,an=.9,post=.2)
if V=="2A": fx("slam",.22); fx("bonk",.24); cu("fuss",.9); fx("crack",.2); cu("mg",1.3,rot=1,zoom=.5); m(3,rot=1); eur(); k(5,yell=1,post=.2)
if V=="2B": z(1,gz=1); k(6,yell=1); m(4); eur(); fx("cash",-.1); cu("kasse",1.1,muenze=5,wackel=1)
if V=="3A": k(7,an=0,gk=1); m(5,zoom=1,rot=.6); eur(); k(8,yell=1); eur(4,-.2); fx("cash",0); cu("kasse",1.0,muenze=5)
if V=="3B": m(7); k(9,an=.8); k(10,yell=1); m(8,rohr=1,post=.2); eur(2,-.5)
if V=="4A": f(0,gf=0); k(11,an=0); f(1,gf=1,zoom=1); eur(1,-.25); z(2,gz=1,post=.25)
if V=="4B": f(2,"weit",wer="KFM",gf=1); eur(50,-.3); k(12,an=.1); f(3,gf=1,zoom=1); m(9,post=.2); eur(1,-.5)
if N==5:
    k(13,an=0,gk=1,hammer=1); fx("slam",.0); fx("bonk",.02); cu("kg",.75,rot=.8,an=1,hammer=1,gk=1)
    k(14,yell=1,hammer=1,rot=1); eur(1,-2.4); topf("Kurwa-Kasse: KAPUTT")
    fx("slam",.05); fx("party",.1); fx("cash",.3); cu("weit",1.3,wer="KZM",boom=.05,gz=2); B0["weg"]=1; B0["regen"]=1
    if A: m(10,g=1,post=.15)
    else: z(3,gz=2); k(15,an=0); m(11,g=1,post=.15)
    topf("Folgen! Kostet keinen Euro."); fx("cash",.0); cu("tot",1.7)
D["povs"]=[[a,(PV[n+1][0] if n+1<len(PV) else 99),s] for n,(a,s) in enumerate(PV)]
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
