# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r5/"; Z=json.load(open(R4+"zeiten.json"))
X={'q1': ('ka', 0, 'So. Können Sie mauern?'), 'q2': ('ka', 1, 'So. Können Sie verputzen?'), 'q3': ('ka', 2, 'Sind Sie schwindelfrei?'), 'q4': ('ka', 3, 'Haben Sie einen Kranschein?'), 'q5': ('ka', 4, 'Schon mal schwarz gearbeitet?'), 'q6': ('ka', 5, 'Kennen Sie sich mit Strom aus?'), 'q7': ('ka', 6, 'Wo sehen Sie sich in fünf Jahren?'), 'q8': ('ka', 7, 'Was ist Ihre größte Stärke?'), 'q9': ('kb', 0, 'Und was haben Sie zuletzt gemacht?'), 'q10': ('kb', 1, 'Warum sind Sie beim letzten Chef geflogen?'), 'q11': ('kb', 2, 'Wollen Sie mich auf den ARM nehmen?!'), 'q12': ('kb', 3, 'Sie haben doch einen an der WAFFEL!'), 'q13': ('kb', 4, 'Was wollen Sie verdienen?'), 'q14': ('kb', 5, 'Zweitausend. Brutto!'), 'q15': ('kb', 6, 'Na gut. Sie sind eingestellt!'), 'q16': ('kb', 7, 'Na gut. Sie haben die Stelle!'), 'q17': ('kb', 8, 'Und wann können Sie anfangen?'), 'q18': ('kb', 9, 'Dann unterschreiben Sie. Hier unten!'), 'm1': ('m', 0, 'Ja, Chef. Ich sage nichts.'), 'm2': ('m', 1, 'Ja, Chef! Ganze Schnitzel!'), 'm3': ('m', 2, 'Ja, Chef. Ich lüge nie.'), 'm4': ('m', 3, 'Krankenschein? Kurwa, drei Stück!'), 'm5': ('m', 4, 'Kurwa, nein, Chef! Ich mache immer Licht an.'), 'm6': ('m', 5, 'Kurwa, Chef! Strom aus kenne ich. Jeden Winter!'), 'm7': ('m', 6, 'Kurwa, Chef! Hier. Baustelle wird nie fertig.'), 'm8': ('m', 7, 'Kurwa, Chef! Kartoffelstärke! Macht Soße dick.'), 'm9': ('m', 8, 'Kurwa, Chef… Feierabend.'), 'm10': ('m', 9, 'Kurwa, Chef! Nicht geflogen. Bin mit Bus gefahren.'), 'm11': ('m', 10, 'Kurwa, Chef… Sie sind zu schwer.'), 'm12': ('m', 11, 'Waffel? Kurwa, gerne! Mit Puderzucker.'), 'm13': ('m', 12, 'Kurwa, sehr gut! Nachts ist immer so kalt.'), 'm14': ('m', 13, 'Kurwa, Chef… Sieht man gar nicht.'), 'm15': ('m', 14, 'Kurwa, Chef! Verdient hab ich viel. Aber was zahlen Sie?'), 'm16': ('m', 15, 'Nein, Chef. Ich heiße Marek.'), 'm17': ('m', 16, 'Gut, Chef. Auf welche Stufe?'), 'm18': ('m', 17, 'Welche Stelle? Kurwa, ich stehe schon hier.'), 'm19': ('m', 18, 'Kurwa, Chef… Womit?'), 'm20': ('m', 19, 'Kurwa, Chef! Hier unten ist dunkel!'), 'f1': ('f', 0, 'Herr Krause! Meine Decke kommt runter!'), 'f2': ('f', 1, 'Herr Krause! Bei mir ist eine Schraube locker!')}
def wav(w,i):
    if i in X:
        f,n,c=X[i]; x,sr=sf.read(R4+f+("_mix" if w=="M" else "")+".wav"); q=Z[f]; a_=max(0,q[n][0]-.06); b_=q[n][1]+.14; x=x[int(a_*sr):int(b_*sr)].copy(); g=int(.03*sr); x[-g:]*=np.linspace(1,0,g)
    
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

N=int(V[:-1]); A=V[-1]=="A"
def q(i,**k): say("K",f"q{i}","bk",**k)
def m(i,**k): say("M",f"m{i}","bm",**k)
def stumm(d=1.0): D["sfx"].append(["crick",t+.15]); cut("bk",d,stumm=1)
def bogen(l,tx,d=1.75):
    for j in range(4): D["sfx"].append(["kritz",t+.05+j*.2])
    cut("bogen",d,l=l,tx=tx)
if N==1:
    D["pov"]=[0,4.2,"pov: Bewerbung auf der Baustelle"]; say("K","q1" if A else "q2","bw",gm=0); m(1 if A else 2,g=0 if A else 1,post=.3); bogen("Mauern:" if A else "Verputzen:","schweigt" if A else "2 Portionen")
if N==2: q(3 if A else 4,an=.4); m(3 if A else 4,g=0 if A else 2,post=.3); stumm(.9)
if N==3: q(5 if A else 6,an=.5); m(5 if A else 6,g=1,post=.3); cut("bw",.9,an=.6)
if N==4: q(7 if A else 8,an=.4); m(7 if A else 8,g=2 if A else 1,post=.25); bogen("In 5 Jahren:" if A else "Stärke:","immer noch|hier" if A else "Kartoffel",2.0 if A else 1.75)
if N==5: q(9 if A else 10,an=.7,nein=1); m(9 if A else 10,g=0 if A else 2,post=.3); stumm(1.1)
if N==6: q(11 if A else 12,yell=1); m(11 if A else 12,nein=A,g=0 if A else 1,post=.3); bogen("Chef:" if A else "Waffel:","zu schwer" if A else "mit Zucker")
if N==7: D["sfx"].append(["slam",.0]); cut("bf",.3,g=0); say("F","f1" if A else "f2","bf",pre=.0,g=0); m(13 if A else 14,g=1 if A else 0,post=.3); D["sfx"].append(["crick",t+.1]); cut("bf",.9,g=0)
if N==8: q(13 if A else 14,an=.3); m(15 if A else 16,g=2 if A else 0,post=.3); cut("bw",.9,g=5,an=.8)
if N==9: q(15 if A else 16,an=0); m(17 if A else 18,g=1 if A else 2,post=.3); stumm(1.0)
if N==10 and A: q(17,an=0); m(19,zoom=1,pre=.5,post=.7); D["sfx"].append(["slam",t+1.0]); stumm(1.5)
if N==10 and not A:
    q(18,an=0); D["sfx"]+=[["steps",t+.05],["slam",t+.55]]; cut("unter",.8,rums=.55); say("M","m20","unter",pre=.1,post=.1); cut("unter",1.0,arm=.15); cut("bk",1.5,stumm=1)
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
