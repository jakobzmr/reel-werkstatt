# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r8/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Marek! Wie lange dauert das Geschäft noch?!'), 'k1': ('ka', 1, 'Marek! Was machst du da drin so lange?!'), 'k2': ('ka', 2, 'Wir haben hier Druck auf der Baustelle!'), 'k3': ('ka', 3, 'Du sitzt da seit einer Stunde!'), 'k4': ('ka', 4, 'Dann stell dich hinten an!'), 'k5': ('ka', 5, 'Auf dem Bau muss man dicht halten!'), 'k6': ('ka', 6, 'Auf dem Bau brauchst du für alles Papiere!'), 'k7': ('ka', 7, 'Was hast du ihm da gegeben?'), 'k8': ('kb', 0, 'Hast du ihm Papier gegeben?'), 'k9': ('kb', 1, "Jetzt reicht's! Ich hole den Kran!"), 'k10': ('kb', 2, 'Komm raus, oder ich kippe das Ding um!'), 'k11': ('kb', 3, 'Puh! Das stinkt ja zum Himmel!'), 'k12': ('kb', 4, 'So! An die Arbeit! Wo ist mein Bauplan?!'), 'k13': ('kb', 5, 'Der Architekt kommt gleich! Wo ist mein Bauplan?!'), 'k14': ('kb', 6, 'Das ist doch…'), 'k15': ('kb', 7, 'WAS?!'), 'm1': ('m', 0, 'Kurwa, Chef! Geschäft läuft.'), 'm2': ('m', 1, 'Kurwa, Chef! Ich habe Sitzung.'), 'm3': ('m', 2, 'Kurwa! Ich auch, Chef!'), 'm4': ('m', 3, 'Kurwa, Chef! Ist großes Projekt.'), 'm5': ('m', 4, 'Kurwa, nein! Ist Stau.'), 'm6': ('m', 5, 'Kurwa… Nur stückweise.'), 'm7': ('m', 6, 'Kurwa, Chef! Papier ist alle!'), 'm8': ('m', 7, 'Kurwa! Was ist weicher?'), 'm9': ('m', 8, 'Kurwa, Chef! Hier ist kein Papier!'), 'm10': ('m', 9, 'Kurwa… Jetzt verstehe ich.'), 'm11': ('m', 10, 'Aua! KURWA! KURWA!'), 'm12': ('m', 11, 'Kurwa, Chef! Mach keinen Scheiß!'), 'm13': ('m', 12, 'Kurwa, Chef! Dann ist Kacke am Dampfen!'), 'm14': ('m', 13, 'Kurwa, Chef! Projekt ist fertig.'), 'm15': ('m', 14, 'Kurwa, Chef! War Eigenleistung.'), 'm16': ('m', 15, 'Kurwa! Ist frei! Ist noch warm.'), 'm17': ('m', 16, 'Kurwa, Chef… Plan ist im Eimer.'), 'm18': ('m', 17, 'Kurwa, ja, Chef. Genau das.'), 'm19': ('m', 18, 'Kurwa, Chef… Plan war immer scheiße.'), 'm20': ('m', 19, 'Kurwa… Jetzt sieht man es.'), 'z0': ('za', 0, 'Chef, ich muss auch mal! Äh… dringend!'), 'z1': ('za', 1, 'Äh… hinten ist ja das Problem.'), 'z2': ('za', 2, "Chef, ich halt's nicht mehr aus!"), 'z3': ('za', 3, 'Äh… ich bin nicht ganz dicht.'), 'z4': ('za', 4, 'Marek? Äh… ist besetzt?'), 'z5': ('za', 5, 'Marek? Äh… kommst du voran?'), 'z6': ('za', 6, 'Äh… Bauplan oder Lieferschein?'), 'z7': ('za', 7, 'Äh… das lag auf Ihrem Tisch.'), 'z8': ('za', 8, 'Ja! Äh… Schleifpapier!'), 'z9': ('za', 9, 'Äh… den macht er doch gerade.'), 'z10': ('za', 10, 'Äh… ich muss nicht mehr.'), 'z11': ('za', 11, 'Äh… der ist… in Bearbeitung.'), 'z12': ('za', 12, 'Äh… den hat Marek… durchgearbeitet.')}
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
def k(i,s="kh",**q): say("K",f"k{i}",s,**q)
def m(i,s="innen",**q): say("M",f"m{i}",s,**q)
def z(i,s="zh",**q): say("Z",f"z{i}",s,**q)
def fx(n,d=0): D["sfx"].append([n,t+d])
if N==1: D["pov"]=[0,99,"pov: Ein Klo für die ganze Baustelle"]; fx("knock",.05); cut("tuer",.9); k(0 if A else 1,"hof",gk=1,an=1); m(1 if A else 2,g=0 if A else 1,post=.2)
if N==2: k(2 if A else 3,yell=1); m(3 if A else 4,druck=1 if A else 0,g=0 if A else 2,post=.25); fx("crick",.05); cut("zh",.7)
if N==3: z(0 if A else 2); k(4 if A else 5,an=.6); z(1 if A else 3,zoom=1,post=.3)
if N==4: fx("knock",.05); z(4 if A else 5,"hof",wer="Z",gz=1,pre=.35); m(5 if A else 6,nein=1 if A else 0,druck=0 if A else 1,post=.2); fx("crick",.05); cut("hof",.8,an=.8)
if N==5 and A: m(7,g=2); z(6,g=1); m(8,g=0,post=.2)
if N==5 and not A: m(9,g=2); k(6,yell=1); m(10,g=0,post=.3)
if N==6 and A: fx("kritz",.2); cut("spalt",.95,blatt="p"); k(7,an=.5); z(7,g=2,post=.35); fx("crick",.05); cut("kh",.8,an=.9)
if N==6 and not A: fx("kritz",.2); cut("spalt",.95,blatt="s"); k(8,an=.3); z(8,g=1); fx("crack",.05); m(11,"hof",wackel=1,post=.2)
if N==7 and A: k(9,yell=1); m(12,g=2); z(9,g=2,post=.2); fx("slam",.1); cut("hof",1.3,kran=1,an=1)
if N==7 and not A: k(10,yell=1); fx("slam",.05); cut("hof",1.3,kipp=1,an=1); m(13,g=2,wackel=1,post=.35); cut("zh",.5)
if N==8 and A: fx("open",.05); m(14,"hof",wer="KMZ",offen=1,gm=2,pre=.5); k(11,an=.9,nein=1); m(15,"mh",offen=1,g=1,post=.25)
if N==8 and not A: fx("open",.05); m(16,"hof",wer="KMZ",offen=1,gm=2,pre=.5); z(10,g=2,ruhig=1,post=.3); k(11,an=.9,nein=1)
if N==9: k(12 if A else 13,yell=1); z(11 if A else 12,ruhig=1,post=.3); fx("crick",.05); cut("kh",.9,an=.9)
if N==10 and A: m(17,"mh",offen=1); fx("bonk",.1); cut("eimer",1.0); k(14,an=.5,look=1); m(18,"mh",offen=1,g=1,zoom=1,post=.6)
if N==10 and not A: m(19,"mh",offen=1,nein=1); k(15,yell=1); cut("eimer",.9); m(20,"mh",offen=1,g=1,zoom=1,post=.6)
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
