# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r7/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Azubi! Hol mal den Siemens-Lufthaken!'), 'k1': ('ka', 1, 'Azubi! Hol mal die Gewichte für die Wasserwaage!'), 'k2': ('ka', 2, 'Und bring Getriebesand mit!'), 'k3': ('ka', 3, 'Und einen Eimer Strom!'), 'k4': ('ka', 4, 'Und das Augenmaß nicht vergessen!'), 'k5': ('ka', 5, 'Und eine Tüte Dehnungsfugen!'), 'k6': ('ka', 6, "Hahaha! Das Zeug gibt's doch gar nicht!"), 'k7': ('ka', 7, 'Hahaha! Der ist bis Feierabend weg!'), 'k8': ('kb', 0, 'Wo bleibt der denn?!'), 'k9': ('kb', 1, 'Ohne den steht hier alles still!'), 'k10': ('kb', 2, "Das gibt's doch gar nicht!"), 'k11': ('kb', 3, 'Was ist da drin?'), 'k12': ('kb', 4, 'Achthundert Euro?! Für LUFT?!'), 'k13': ('kb', 5, 'Achthundert Euro?! Für NICHTS?!'), 'k14': ('kb', 6, 'Und wo warst du wirklich?!'), 'k15': ('kb', 7, 'Wechselgeld?! Marek! SUCHEN!'), 'm1': ('m', 0, 'Kurwa… L. Wie Luft.'), 'm2': ('m', 1, 'Kurwa… Halbe Blase.'), 'm3': ('m', 2, 'Kurwa! Für Automatik!'), 'm4': ('m', 3, 'Kurwa! Gleich! Nicht später!'), 'm5': ('m', 4, 'Kurwa, beide! Chef schielt.'), 'm6': ('m', 5, 'Kurwa! Mit Unfug!'), 'm7': ('m', 6, 'Kurwa, Chef! Ich suche seit vier Jahren!'), 'm8': ('m', 7, 'Kurwa, Chef… Ich war damals drei Tage weg.'), 'm9': ('m', 8, 'Kurwa, Chef… Sache hat einen Haken.'), 'm10': ('m', 9, 'Kurwa, Chef… Wir stehen immer still.'), 'm11': ('m', 10, 'Kurwa, Chef! Kiste ist leer!'), 'm12': ('m', 11, 'Kurwa, Chef! Ich sehe nichts!'), 'm13': ('m', 12, 'Kurwa, Chef… Der wird mal Meister.'), 'z0': ('z?', 0, 'Äh… welche Größe?'), 'z1': ('z?', 1, 'Äh… wie schwer denn?'), 'z2': ('z?', 2, 'Okay! Äh… fein oder grob?'), 'z3': ('z?', 3, 'Okay! Äh… Gleichstrom oder Wechselstrom?'), 'z4': ('z?', 4, 'Äh… für links oder rechts?'), 'z5': ('z?', 5, 'Äh… mit oder ohne Fug?'), 'z6': ('z?', 6, 'So, Chef! Alles da!'), 'z7': ('z?', 7, 'Doch! War im Angebot!'), 'z8': ('z?', 8, 'Vorsicht, Chef! Ist zerbrechlich!'), 'z9': ('z?', 9, 'Äh… Luft nach oben.'), 'z10': ('z?', 10, 'Ja klar. Ist ja auch Luft.'), 'z11': ('z?', 11, 'Äh… dann fehlt dir das Augenmaß.'), 'z12': ('z?', 12, 'Tja. Das war der Haken.'), 'z13': ('z?', 13, 'Von nichts kommt nichts, Chef.'), 'z14': ('z?', 14, 'Äh… beim Döner. Sechs Stunden lang.'), 'z15': ('z?', 15, 'Äh, das Wechselgeld liegt im Lager, Chef.'), 'z16': ('z?', 16, 'Und das war mein erster Tag.')}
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
def k(i,s="kr",**q): say("K",f"k{i}",s,**q)
def m(i,**q): say("M",f"m{i}","mk",**q)
def z(i,s="az",**q): say("Z",f"z{i}",s,**q)
def fx(n,d=0): D["sfx"].append([n,t+d])
if N==0: z(3,g=1); z(6,g=3); z(15,nick=1); z(16,zoom=1)
if N==1: D["pov"]=[0,99,"pov: Dein erster Tag als Azubi"]; k(0 if A else 1,"drei",gk=1); z(0 if A else 1,g=0); m(1 if A else 2,g=1)
if N==2: k(2 if A else 3,yell=1); z(2 if A else 3,g=1); m(3 if A else 4,g=1)
if N==3: k(4 if A else 5,an=0); z(4 if A else 5,g=0,nick=1); m(5 if A else 6,g=0); fx("steps",.1); fx("steps",.5); cut("drei",.8,lauf="Z")
if N==4: k(6 if A else 7,an=0,auf=1); m(7 if A else 8,g=2 if A else 0,post=.25); fx("crick",.05); cut("drei",.6,wer="KM",an=.7)
if N==5: D["pov"]=[0,99,"6 Stunden später"]; cut("drei",.45,wer="KM"); k(8 if A else 9,yell=1); m(9 if A else 10,g=0,nein=1,post=.2)
if N==6:
    fx("steps"); z(6 if A else 8,g=3,pre=.35); k(10 if A else 11,an=.2,look=1); z(7 if A else 9,g=3,post=.22)
if N==7: fx("klick",.15); cut("karton",.95); m(11 if A else 12,nein=1); z(10 if A else 11,g=2,post=.2); fx("crick",.05); cut("kr",.65,an=.8)
if N==8:
    for j in range(3): fx("kritz",.1+j*.3)
    cut("rechnung",1.65,wer="KMZ"); k(12 if A else 13,yell=1); fx("cash",.15); z(12 if A else 13,g=2,post=.22)
if N==9 and A: k(14,yell=1); z(14,g=0,nick=1); m(13,g=1,post=.2); fx("crick",.05); cut("kr",.9,an=0,look=1)
if N==9 and not A: z(15,nick=1); k(15,yell=1); fx("steps",.1); fx("steps",.5); cut("drei",.9,lauf="KM"); z(16,zoom=1,pre=.2,post=.55)
if N>=6:   # Kiste ist schon da, Tuer haengt weiter
    pass
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
