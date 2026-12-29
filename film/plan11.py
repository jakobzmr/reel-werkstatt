# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r10/"; Z=json.load(open(R4+"zeiten.json"))
X={'k20': ('kn', 0, 'Marek! Halt fest! Sonst ist das HAUS weg!'), 'k21': ('kn', 2, 'Zwei Minuten! Ich hol nur schnell Kaffee!'), 'k0': ('ka', 0, 'Marek! Halt mal kurz!'), 'k1': ('ka', 1, 'Zwei Minuten!'), 'k2': ('ka', 2, 'Marek! Halt mal kurz! Bin gleich wieder da!'), 'k3': ('ka', 3, 'Ach! DU hast den!'), 'k4': ('ka', 4, 'Ich hab doch gesagt: KURZ!'), 'k5': ('ka', 5, 'Marek! Da bist du ja! Ich such dich seit zwanzig Jahren!'), 'k6': ('ka', 6, 'Rumstehen! Das hab ich gern!'), 'k7': ('kb', 0, 'Lass los! Den Balken brauchen wir gar nicht.'), 'k8': ('kb', 1, 'Lass los! Der war für die andere Baustelle.'), 'k9': ('kb', 2, 'Marek? Halt mal kurz!'), 'k10': ('kb', 3, 'Das war vorher schon so!'), 'm1': ('m', 0, 'Kurwa, Chef! Wie kurz?'), 'm2': ('m', 1, 'Kurwa, Chef… Gleich ist gleich?'), 'm3': ('m', 2, 'Kurwa… Kurz ist aber lang.'), 'm4': ('m', 3, 'Kurwa, nein! Chef kommt gleich.'), 'm5': ('m', 4, 'Kurwa, nein! Chef sagt: halten! Kann nicht loslassen!'), 'm6': ('m', 5, 'Kurwa, Chef! Hab ich Vogel!'), 'm7': ('m', 6, 'Kurwa! Wie lange?'), 'm8': ('m', 7, 'Kurwa! Ich bin keine Wand!'), 'm9': ('m', 8, 'Kurwa! Ich will Feierabend!'), 'm10': ('m', 9, 'Kurwa… Ich bin Marek.'), 'm11': ('m', 10, 'Kurwa… Das war Chef.'), 'm12': ('m', 11, 'Kurwa, guten Tag.'), 'm13': ('m', 12, 'Kurwa, bravo! Ich halte noch kurz!'), 'm14': ('m', 13, 'Kurwa, schön! Aber meine Stunden nie!'), 'm15': ('m', 14, 'Kurwa, Chef! Zwanzig Jahre!'), 'm16': ('m', 15, 'Kurwa, Chef! Ich bin hier!'), 'm17': ('m', 16, 'Kurwa… Was?!'), 'm18': ('m', 17, 'Kurwa… Andere Baustelle?!'), 'm19': ('m', 18, 'Kurwa, Chef… War doch tragend.'), 'm20': ('m', 19, 'Kurwa, Chef… Jetzt Feierabend?'), 'z0': ('za', 0, 'Äh… brauchst du Hilfe?'), 'z1': ('za', 1, 'Äh… Marek? Es ist Feierabend.'), 'z2': ('za', 2, 'Äh… das sagt meine Ex auch.'), 'z3': ('za', 3, 'Äh… das wussten wir schon.'), 'z4': ('za', 4, 'Äh… der Chef ist im Urlaub.'), 'z5': ('za', 5, 'Äh… kurz.'), 'z6': ('za', 6, 'Äh… stillhalten! Ich tapeziere.'), 'z7': ('za', 7, 'Äh… jetzt schon.'), 'z8': ('za', 8, 'Äh… Raufaser oder Blümchen?'), 'z9': ('za', 9, 'Äh… haben wir nicht auf Rolle.'), 'z10': ('za', 10, 'Äh… das ist Marek. Der ist tragend.'), 'z11': ('za', 11, 'Marek! Ich bin jetzt Meister!'), 'z12': ('za', 12, 'Äh… Chef? Ich würde das nicht…'), 'f0': ('fa', 0, 'Oh, wie schön! Der Baum steht ja noch!'), 'f1': ('fa', 1, 'Und er nadelt gar nicht!'), 'f2': ('fa', 2, 'Wer hat denn den Baum aufgestellt?'), 'f3': ('fa', 3, 'Und sprechen kann er auch!'), 'f4': ('fa', 4, 'Was steht denn da in meinem Wohnzimmer?!'), 'f5': ('fa', 5, 'Und das hier ist Marek.'), 'f6': ('fa', 6, 'Der war im Preis mit drin.'), 'f7': ('fa', 7, 'Marek! Das Haus ist abbezahlt!'), 'f8': ('fa', 8, 'MEIN HAUS!')}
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


N=int(V[:-1]); A=V[-1]=="A"
B0={1:{},2:dict(abend=1),3:dict(st=1),4:dict(o=20,st=2),5:dict(o=40,st=3),6:dict(o=40,st=4),7:dict(o=40,st=5,meister=1),8:dict(o=40,st=5,alt=1),9:dict(o=40,st=5,alt=1,meister=1),10:dict(o=60,st=5,alt=1)}[N]
def cu(s,d,**q): cut(s,d,**{**B0,**q})
def k(i,s="kg",**q): say("K",f"k{i}",s,**{**B0,**q})
def m(i,s="mg",**q): say("M",f"m{i}",s,**{**B0,**q})
def z(i,s="zg",**q): say("Z",f"z{i}",s,**{**B0,**q})
def f(i,s="fg",**q): say("F",f"f{i}",s,**{**B0,**q})
def fx(n,d=0): D["sfx"].append([n,t+d])
ZT={1:"pov: „Halt mal kurz!“",2:"3 Stunden später",3:"3 Tage später",4:"3 Wochen später",5:"Weihnachten",6:"1 Jahr später",7:"20 Jahre später"}
if N in ZT: D["pov"]=[0,99,ZT[N]]
OLD=dict(o=40,st=5,alt=1); H="pov: „Halt mal kurz!“"
if V=="1A":   # Blick voraus: Marek mit grauem Bart, dann zurueck
    m(15,zoom=1,**OLD); k(4,an=.8,post=.15,**OLD); T1=t; fx("pling",.02); k(0,yell=1); m(1); k(1,"weit",wer="KM",lauf="K",pre=.05,post=.2); fx("steps",-.9); fx("steps",-.5)
    D["povs"]=[[0,T1,"20 Jahre später"],[T1,99,"20 Jahre vorher"]]
if V=="1B":   # nur der Kern, so schnell wie moeglich
    k(0,yell=1); m(1,zoom=1); k(1,"weit",wer="KM",lauf="K",post=.15); fx("steps",-.9); fx("steps",-.5)
if V=="1C":   # es steht etwas auf dem Spiel
    k(20,yell=1); m(7,zoom=1); k(21,"weit",wer="KM",lauf="K",post=.2); fx("steps",-.9); fx("steps",-.5)
if N==2: fx("crick",.05); cu("mg",.25)
if N==2 and A: m(3,post=.2); z(0,"weit",wer="MZ",gz=1); m(4,post=.3)
if N==2 and not A: z(1,"weit",wer="MZ"); m(5); z(2,post=.4)
if N==3 and A: fx("pling",.1); cu("mg",.5); m(6,zoom=1); z(3,gz=2,post=.2); fx("crick",.05); cu("mg",.8,dreh=-.25)
if N==3 and not A: z(4); m(7); z(5,gz=2,pre=.35,post=.3); fx("pling",.1); cu("mg",.8,dreh=-.25)
if N==4 and A: fx("kritz",.05); z(6,"weit",wer="MZ",gz=1,pre=.2); m(8); z(7,gz=2,post=.35); cu("mg",.5)
if N==4 and not A: z(8,"weit",wer="MZ",gz=1,pre=.2); m(9); z(9,gz=2,post=.35); cu("mg",.5)
if N==5: fx("pling",.05); fx("pling",.3)
if N==5 and A: f(0,"weit",wer="MF",pre=.2); m(10,post=.2); f(1,post=.2); cu("mg",.6,dreh=.2)
if N==5 and not A: f(2,"weit",wer="MF",pre=.2); m(11,post=.2); f(3,post=.2); cu("mg",.6,dreh=.2)
if N==6 and A: f(4,"weit",wer="MF",gf=1,pre=.15); z(10,gz=2,post=.2); fx("crick",.05); cu("mg",.9,dreh=.1)
if N==6 and not A: f(5,"weit",wer="MF",gf=1,pre=.15); m(12,post=.15); f(6,post=.25); fx("cash",.05); cu("mg",.7,dreh=.2)
if N==7: cu("mg",.6)
if N==7 and A: z(11,"weit",wer="MZ",gz=1); m(13,post=.3); fx("crick",.05); cu("weit",.7,wer="MZ")
if N==7 and not A: f(7,"weit",wer="MF"); m(14,post=.3); fx("cash",.05); cu("weit",.7,wer="MF")
if N==8: fx("steps",.1); fx("steps",.6)
if N==8: k(3 if A else 5,"weit",wer="KM",pre=.4); m(15 if A else 16,zoom=1); k(4 if A else 6,an=.8,post=.25)
if N==9:
    k(7 if A else 8,an=.1); m(17 if A else 18,zoom=1,post=.2); z(12,gz=1); cu("mg",.45,los=.05)
    fx("crack",.05); fx("slam",.35); fx("slam",.8); cu("weit",2.3,krach=.12,los=0)
if N==10 and A: fx("crick",.05); cu("mt",.6); m(19,"mt",nein=1,post=.3); k(9,an=.1,gk=1,pre=.15); fx("bonk",.05); cu("weit",.9,wer="KM"); cu("mg",.9)
if N==10 and not A: f(8,gf=0,zoom=1); k(10,an=.1); m(20,"mt"); k(9,an=.1,pre=.1); fx("bonk",.05); cu("weit",.7,wer="KM"); cu("mg",.7)
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
