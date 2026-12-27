# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r4/"; Z=json.load(open(R4+"zeiten.json"))
X=dict(k1=("kc",0,"Das muss in die ZEITUNG! Schreiben Sie mit!"),k2=("kc",1,"Haben Sie Stift und Papier? Den machen wir jetzt fertig!"),k3=("kc",2,"Schulnote: SECHS! Weil sieben nicht geht!"),k4=("kc",3,"Note SECHS! Und die ist noch geschenkt!"),k5=("ka",4,"Finger weg! Der kann nicht mal eine Schraube halten!"),k6=("ka",5,"Der Mann ist eine GEFAHR für jede Küche!"),
k7=("kb",0,"Mein Hund baut besser! Und ich habe gar keinen Hund!"),k8=("kb",1,"Dem würde ich nicht mal ein Vogelhaus anvertrauen!"),k9=("kb",2,"Na, das steht doch bestimmt irgendwo!"),k10=("kc",4,"Streichen Sie das! SOFORT!"),k11=("kc",5,"Was wollen Sie, damit das aufhört?"),k12=("kb",5,"Marek. Wir gehen."),k13=("kalt",0,"Jetzt nicht, Marek!"),k14=("kalt",5,"Ohohoh. Wer hat Ihnen DAS denn gemacht?!"),
f1=("f",0,"Oh ja, ich schreibe!"),f2=("fc",0,"Note… sechs."),f3=("f",2,"Und wie heißt die Firma?"),f4=("f",3,"Firma Krause. Mit K, oder?"),f5=("fc",1,"Seite eins, Herr Krause!"),f6=("fc",2,"Einen richtigen Handwerker."),f7=("fc",3,"Eine neue Küche."),f8=("falt",5,"SIE!"),
m1=("m",1,"Kurwa, Chef… hör auf…"),m2=("malt",4,"Kurwa, Chef… Ich glaube, ich kenne diese Küche…"),m3=("md",4,"Kurwa… Vogelhaus war auch Katastrophe."),m4=("mc",1,"Kurwa, Chef! Zwölf Leute haben schon angerufen!"),m5=("md",2,"Kurwa, Chef! Mama von dir hat gekauft zehn Stück!"),m6=("mc",3,"Kurwa… Note sechs für Chef."))
def wav(w,i):
    if i in X:
        f,n,c=X[i]; x,sr=sf.read(R4+f+("_mix" if w=="M" else "")+".wav"); q=Z[f]; a_=max(0,q[n][0]-.06); b_=q[n][1]+.14; x=x[int(a_*sr):int(b_*sr)].copy(); g=int(.03*sr); x[-g:]*=np.linspace(1,0,g)
    elif i=="5C": c=K[i][0]; x,sr=sf.read(f"{LD}K5C.wav")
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
TX={"A":"Finger weg! Der kann nicht mal eine Schraube halten!","B":"Der Mann ist eine GEFAHR für jede Küche!"}
def blatt(d,**k):
    for j in range(int(k.get("tipp",0)*4)): D["sfx"].append(["kritz",t+.05+j/4.])
    cut("blatt",d,**k)
def fsay(i,**k): say("F",i,"lady",h=1,**k)
if V=="4A": say("K","k1","kr",yell=1); fsay("f1")
if V=="4B": say("K","k2","kr",nick=1,an=.7); fsay("f1")
if V=="5A": say("K","k3","werk",zeig=1); mid(.45,"kr",yell=1); say("F","f2","blatt",pre=.2,post=.35,no=1,tipp=1.4); D["sfx"]+=[["kritz",t-1.5],["kritz",t-1.1]]
if V=="5B": say("K","k4","kr",yell=1); say("F","f2","blatt",pre=.2,post=.35,no=1,tipp=1.4); D["sfx"]+=[["kritz",t-1.5],["kritz",t-1.1]]
if V[0]=="6" and V!="6X": say("K","k5" if V=="6A" else "k6","kr",yell=1); blatt(2.1,note=1,tx=TX[V[1]],tipp=1.7)
if V=="7A": say("K","k7","kr",yell=1); cut("mk",.9,g=0,nein=1)
if V=="7B": say("K","k8","kr",yell=1); say("M","m3","mk",g=1)
if V=="8A": say("M","m1","mk",g=2,nein=1); say("K","k13","kr",pre=.03,nein=1,an=1)
if V=="8B": say("M","m2","mk",g=1); say("K","k13","kr",pre=.03,nein=1,an=1)
if V=="9A": fsay("f3"); say("K","k9","kr",an=.4); D["sfx"].append(["klick",t+.42]); cut("schild",1.3); D["sfx"].append(["crick",t+.25]); cut("trio",2.0,h=1)
if V=="9B": fsay("f3",post=.3); D["sfx"].append(["klick",t+.42]); cut("schild",1.2); fsay("f4",post=.2); D["sfx"].append(["crick",t+.25]); cut("trio",2.0,h=1)
if V[:2]=="10": say("K","5C" if V=="10A" else "k10","kr",**(dict(an=0,look=1,nick=1) if V=="10A" else dict(yell=1))); D["sfx"]+=[["crack",t+.05],["slam",t+.45+.37]]; cut("werk",1.5,fall=.45)
if V[:2]=="11": D["pov"]=[0,9,"Am nächsten Tag"]; D["sfx"].append(["slam",.0]); cut("zeitung",1.7,dreh=1); say("F","f5","lady",h=2); say("M","m4" if V=="11A" else "m5","mk",g=1); cut("trio",1.2,h=2)
if V[:2]=="12": say("K","k11","kr",an=0,look=1); say("F","f6" if V=="12A" else "f7","lady",h=2,pre=.3,post=.2); D["sfx"].append(["cash",t-.2]); cut("lady",.9,h=2,zoom=1)
if V=="13A": say("K","k12","kr",an=0,nein=1); say("M","m6","mk",g=1,post=.7)
if V=="13B": D["pov"]=[0,9,"Zwei Wochen später"]; cut("pfusch",.6,ab=1); say("K","k14","kr",pre=.05,auf=1,an=.5); say("F","f8","lady",pre=.0,post=.25,zeig=1,zoom=1)
if V[:2] in("11","12") or V=="13A":   # ab=1 ab hier: Tuer bleibt unten
    for q in D["shots"]: q[3]["ab"]=1
MU=V[:-1] in("4","5","6","7","8","11","12","13")
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
