# schnitt.py VAR ORDNER : Schnittplan (timing.json) und Sprachspur (vo.wav) fuer eine Fassung, z. B. 3A oder 1A,2B,3A. Umgebung: ROH = Ordner mit W/M/K/R/S/D/C.mp3 (stimmen)
import sys,json,os,subprocess,numpy as np,librosa,soundfile as sf
V,O=sys.argv[1:3]; ROH=os.environ["ROH"]; SR=48000; os.makedirs(O,exist_ok=True)
Z={k:v for k,v in json.load(open(os.path.dirname(os.path.abspath(__file__))+"/saetze_f1.json")).items()}
D=dict(lines=[],shots=[],sfx=[],mus=[],pov=[],txt=[]); vo=np.zeros(SR*90); t=0.; _c={}
def wav(i):
    a,b,c,w=(Z[i]+[i[0]])[:4]; q=1/.95 if w=="W" else 1   # Willi ist nach raucher.py 5 % langsamer
    if w not in _c: _c[w]=librosa.load(f"{ROH}/{w}.mp3",sr=SR)[0]
    i0=int(max(0,a*q-.06)*SR); x=_c[w][i0:int((b*q+.12)*SR)].copy(); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,"same")); k=np.where(e>.04*e.max())[0]; i0+=max(0,k[0]-1400); x=x[max(0,k[0]-1400):k[-1]+3000]; 
    if os.path.exists(f"{ROH}/{w}_neu.mp3"):   # nachgearbeitete Stimme, Schnitt bleibt exakt wie bei der alten Aufnahme
        if w+"n" not in _c: _c[w+"n"]=np.concatenate([np.zeros(int(.028*SR)),librosa.load(f"{ROH}/{w}_neu.mp3",sr=SR)[0],np.zeros(SR)])
        x=_c[w+"n"][i0:i0+len(x)].copy()
    x[:200]*=np.linspace(0,1,200); x[-1200:]*=np.linspace(1,0,1200)
    return c,x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
def cut(s,d,**k):
    global t; D["shots"].append([round(t,3),round(t+d,3),s,k]); t+=d
def zeile(a,b,w,c):   # lange Saetze am Satzende in zwei Untertitel teilen
    import re
    m=[x.end() for x in re.finditer(r"[.?!…] ",c)]; k=min(m,key=lambda n:abs(n-len(c)/2)) if m and len(c)>34 else 0
    if k: h=a+(b-a)*k/len(c); D["lines"]+=[[round(a,3),round(h-.16,3),w,c[:k].strip()],[round(h,3),round(b,3),w,c[k:]]]
    else: D["lines"].append([round(a,3),round(b,3),w,c])
def say(i,s,pre=.06,post=.14,**k):
    c,x=wav(i); a=t+pre; n=int(a*SR); vo[n:n+len(x)]+=x; b=a+len(x)/SR; zeile(a,b,i[0],c); cut(s,b+post-t,**k)
def fx(n,d=0): D["sfx"].append([n,round(t+d,3)])
def pov(s): D["pov"].append([0,99,s])
def txt(s,a,b): D["txt"].append([round(t+a,3),round(t+b,3),s])
def chor(s,post=.2,**k):   # die ganze Schlange schreit durcheinander
    global t
    y=np.zeros(int(1.5*SR))
    for i,(w,p,d) in enumerate((("K6",0,.0),("R6",0,.05),("C4",0,.03),("K6",4,.10),("R6",-3,.0),("R6",5,.12),("C4",-4,.08))):
        x=wav(w)[1]; x=librosa.effects.pitch_shift(x,sr=SR,n_steps=p) if p else x; x=x[:len(y)-int(d*SR)]; y[int(d*SR):int(d*SR)+len(x)]+=x*.5
    n=int((t+.03)*SR); vo[n:n+len(y)]+=np.tanh(y*2.2)*.42; D["lines"].append([round(t+.03,3),round(t+1.25,3),"X","NÄÄÄÄ!"]); cut(s,1.3+post,ruf=1,**k)
def mus(v): D["mus"].append([round(t,3),v])   # ab hier Karnevalsmusik mit Lautstaerke v, 0 = aus
def szene(V):
    N=int(V[:-1]); A=V[-1]=="A"
    if N==1:
        mus(.30); D["pov"].append([round(t,3),round(t+4.2,3),"2002|Notdienst an Weiberfastnacht"]); fx("tel",.05); cut("marlies",.75)
        say("M0" if A else "M3","marlies"); 
        if A: say("K0","koebes_tel",post=.2); say("M1","marlies")
        else: say("M4","marlies",yell=1)
        say("M2","marlies",yell=1,post=.2)
    if N==2:
        mus(1); fx("steps",.05); cut("schlange",.7) if not A else None
        if A: say("K1","schlange"); say("R0","zwei"); say("W0","willi"); say("R1","pirat",g=1,post=.25)
        else: say("K2","schlange"); say("R2","pirat"); say("W1","willi",g=1); say("R3","pirat",zeig=0,post=.25)
    if N==3:
        mus(.42)
        for j in range(3): fx("klopf",.12+j*.32); txt("KLOPF",.12+j*.32,.34+j*.32)
        cut("rohr",1.15,klopf=1); say("W2" if A else "W4","rohr"); say("D0" if A else "D1","dragan",g=2 if A else 0,post=.35); say("W3" if A else "W5","willi_k",g=1 if A else 0,an=.9,post=.25)
    if N==4:
        mus(.42); say("W6","rauche",post=.35)
        if A: chor("menge"); fx("zipp",.1); cut("rauche",.65,feuer=1,nah=1); fx("pust",.42); say("R4","rauche",feuer=1,nah=1,pust=1,aus=.22,post=.3)
        else: say("K3","koebes_k"); say("W7","rauche",nah=1,post=.2); fx("wisch",.2); cut("klau",1.1)
    if N==5:
        mus(.42); fx("spirale",.0); cut("spirale",1.3,dreh=1)
        if A:
            a0=t; c,x=wav("C0"); n=int((a0+.06)*SR); vo[n:n+len(x)]+=x; e0=a0+.06+len(x)/SR; D["lines"].append([round(a0+.06,3),round(e0,3),"C",c]); L=e0-a0
            for w,d in(("nase",.36*L),("kraw1",.29*L),("kraw2",.35*L+.12)): fx("plopp",.02); cut("fund",d,was=w)
            say("C1","can",g=1,post=.2); say("W8","willi_k",g=0,an=.2,post=.3)
        else:
            fx("plopp",.02); cut("fund",.65,was="nase"); fx("plopp",.02); cut("fund",.55,was="kraw3"); fx("plopp",.02); say("C2","fund",was="kraw2"); say("D2","dragan",g=2); say("C3","can",g=1); say("D3","dragan",post=.35)
    if N==6:
        mus(.42); fx("spirale",0); cut("spirale",.55,dreh=1); fx("klonk",.0); txt("KLONK",.0,.6); cut("spirale",.75)
        if A: say("D4","dragan",g=3,post=.15); 
        else: cut("glas",.35); say("W9","glas",post=.15)
        mus(0); fx("kratz",0); cut("glas",1.0); say("K4" if A else "K5","koebes_k",post=.15); fx("schnapp",.05); cut("menge",1.0,ruf=1,still=1)
    if N==7:
        mus(0)
        if A: say("W10","willi_k",g=1,an=1,post=.3); fx("grille",.1); cut("still",1.5,still=1); say("S5","kuh",hust=1,still=1,post=.3); say("W12","willi_k",an=.6,post=.15)
        else: say("W11","willi_k",g=1,an=1,post=.2); say("R5","pirat",zeig=1); say("S1","kuh",still=1,post=.45); say("W12","willi_k",an=.6,post=.15)
        fx("plopp",.0); cut("kuh",.55,ab=1,still=1); say("S0" if A else "S2","kuh",ab=1,still=1,post=.35)
    if N==8:
        mus(0)
        if A: fx("streich",.12); cut("schildnah",1.5); say("S3","schild",fertig=1,post=.2); fx("tusch",0); cut("schildnah",1.9,fertig=1)
        else: say("M5","marlies",g=2,post=.15); say("S4","kuh",ab=1,still=1); say("M6","marlies",g=2,post=.25); fx("streich",.12); cut("schildnah",1.3); fx("tusch",0); cut("schild",1.8,fertig=1)
for v in V.split(","): szene(v)
D["dur"]=round(t,3); vo=vo[:int(t*SR)+1]; sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=90,lowpass=f=11000,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.14|0.10|0.07|0.04","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) if len(vo)>int(i*SR/12) else 0 for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
