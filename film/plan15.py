# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r17/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Gestern war die noch FEST!'), 'k1': ('ka', 1, 'Der läuft wie eine EINS!'), 'k2': ('ka', 2, 'Das ist PATINA!'), 'k3': ('ka', 3, 'Der hilft immer ZUERST!'), 'k4': ('ka', 4, 'Teile ÜBERWIEGEND vorhanden!'), 'k5': ('ka', 5, 'Das ist die Ladungssicherung.'), 'k6': ('ka', 6, 'Plakette DRAUF!'), 'k7': ('ka', 7, 'Wieso? Der STEHT doch noch!'), 'k8': ('ka', 8, 'Nächstes Jahr klappt’s.'), 'p0': ('pa', 0, 'Mangel Nummer EINS!'), 'p1': ('pa', 1, 'Richtig. Mangel Nummer EINS.'), 'p2': ('pa', 2, 'VIERUNDACHTZIG Mängel!'), 'p3': ('pa', 3, 'Da ist ein LOCH im Boden!'), 'p4': ('pa', 4, 'Und die BREMSE?!'), 'p5': ('pa', 5, 'Das ist doch alles ROST!'), 'p6': ('pa', 6, 'Da wächst MOOS drauf!'), 'q0': ('pb', 0, 'Hupe!'), 'q1': ('pb', 1, 'Licht!'), 'q2': ('pb', 2, 'Wo ist der ERSTE-HILFE-Kasten?!'), 'q3': ('pb', 3, 'Wissen Sie, was TÜV heißt?!'), 'q4': ('pb', 4, 'Da sitzt eine FRAU drin!'), 'q5': ('pb', 5, 'DURCHGEFALLEN!'), 'z0': ('za', 0, 'Chef? Meine Batterie ist leer.'), 'z1': ('za', 1, 'Chef? Der PRÜFER ist durchgefallen!'), 'f0': ('fa', 0, 'Tür ZU! Es ZIEHT!'), 'f1': ('fa', 1, 'Herr Krause! Ich warte seit MONTAG!'), 'm0': ('m', 0, 'Kurwa, war nur Deko!'), 'm1': ('m', 1, 'Kurwa, ist Klimaanlage!'), 'm2': ('m', 2, 'Kurwa! Bremse bin ICH!'), 'm3': ('m', 3, 'Kurwa, ist Bio-Auto!'), 'm4': ('m', 4, 'KURWAAAAA!'), 'm5': ('m', 5, 'Kurwa, Chef! Hab ich hier!'), 'm6': ('m', 6, 'Kurwa! Tür übrigens verloren!'), 'm7': ('m', 7, 'Kurwa! Zwei Jahre gültig!'), 'm8': ('m', 8, 'Kurwa! JETZT durchgefallen!')}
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


N=int(V[:-1]); H=dict(ep="halle"); S_=dict(ep="strasse"); C_=dict(ep="kabine")
def cu(s,d,o,**q): cut(s,d,**{**o,**q})
def sg(w,i,s="hn",o=H,**q): q={**o,**q}; (q.setdefault("wer",w) if s=="hn" else 0); say(w,i,s,**q)
def fx(n,d=0): D["sfx"].append([n,t+d])
PV=[]
def topf(s,d=0): PV.append([t+d,s])
def mg(n,d=0): topf(f"Mängel: {n}",d)
def krach(**q): fx("slam",.0); fx("bonk",.16); fx("crack",.05); cu("hk",.75,H,t0=-.07,**q)
if V=="1A": topf("Krause muss zum TÜV"); krach(); mg(1); sg("P","p0",yell=1,gp=1); sg("K","k0",yell=1); sg("M","m0",g=2,post=.15)
if V=="1B": topf("Krause muss zum TÜV"); krach(); sg("K","k1",an=.1,gk=4); mg(1); sg("P","p1",gp=1,post=.15); sg("M","m0",g=2,post=.15)
if V=="1C": mg(84); fx("slam",.0); fx("bonk",.2); fx("slam",.3); fx("crack",.1); cu("ko",.8,H); sg("P","p2",yell=1,gp=3,tu=0,pre=.0); topf("5 Minuten vorher"); fx("gong"); sg("K","k1",st=1,an=.1,gk=4,post=.0); krach(); mg(1); sg("P","p1",gp=1,post=.15)
if V=="2A": mg(14); sg("P","p3",yell=1,gp=1); mid(.38,"lo",**S_); sg("M","m1","mk",C_); mg(15); sg("P","p4",yell=1,gp=3); sg("M","m2","mk",C_,zoom=1,post=.05); fx("reifen",.0); cu("fe",1.5,S_)
if V=="2B": mg(14); sg("P","p5",gp=1,yell=1); mid(.40,"ro",**H); sg("K","k2",yell=1); mg(15); sg("P","p6",yell=1,gp=3); mid(.45,"ro",**H,finger=0); sg("M","m3",g=2,post=.2)
if V=="3A": mg(32); sg("P","q0",gp=1,yell=1,post=.1); fx("hupe",.0) if 0 else None; sg("M","m4","mk",C_,zoom=1); mg(33); sg("P","q1",gp=1,yell=1,post=.1); fx("klick",.25); cu("la",.9,H); sg("Z","z0",lampe=1,post=.2)
if V=="3B": mg(32); sg("P","q2",yell=1,gp=1); sg("M","m5",bier=1,post=.1); fx("cash",-.2); mg(33); sg("K","k3",an=.1,gk=4,bg="M",post=.2)
if V=="4A": mg(58); sg("P","q3",yell=1,gp=1); sg("K","k4",yell=1); fx("slam",.72); fx("bonk",.75); cu("tu",1.35,H); mg(59); sg("M","m6",g=2,tu=0,post=.2)
if V=="4B": mg(58); fx("open",.0); cu("he",.55,H); mg(59); sg("P","q4",yell=1,gp=3); sg("F","f0","he",zoom=1,pr=0); sg("K","k5",an=.1,gk=4); sg("F","f1","he",zoom=1,pr=0,post=.15)
if V=="5A":
    mg(84); sg("P","p2",yell=1,gp=3,tu=0); fx("slam",.62); cu("pf",1.15,H); sg("Z","z1","pl",plak=0,wer="Z"); sg("K","k6","pl",plak=0,wer="K",gk=1); fx("pling",.12); cu("ps",.8,H); sg("M","m7",tu=0,g=1,post=.15); topf("Folgen, sonst kommt der Prüfer!"); fx("crick",.2); cu("ps",1.6,H,neu=0)
if V=="5B":
    mg(84); sg("P","q5",yell=1,gp=1,tu=0); sg("K","k7",yell=1,tu=0); fx("crack",.0); fx("slam",.66); fx("bonk",.70); cu("gr",1.6,H); sg("M","m8",ohneauto=1,g=2,post=.1); sg("K","k8","gr",t0=-2,post=.2); topf("Folgen, sonst kommt der Prüfer!"); fx("crick",.1); cu("gr",1.5,H,t0=-3)
D["povs"]=[[a,(PV[n+1][0] if n+1<len(PV) else 99),s] for n,(a,s) in enumerate(PV)]
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
