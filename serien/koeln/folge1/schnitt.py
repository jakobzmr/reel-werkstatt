# schnitt.py VAR ORDNER : Schnittplan (timing.json) und Sprachspur (vo.wav) fuer eine Fassung, z. B. 3A. Umgebung: ROH = Ordner mit W/M/D/C/F.mp3
import sys,json,os,subprocess,numpy as np,librosa,soundfile as sf
V,O=sys.argv[1:3]; ROH=os.environ["ROH"]; SR=48000; os.makedirs(O,exist_ok=True)
Z={k:v for k,v in json.load(open(os.path.dirname(os.path.abspath(__file__))+"/saetze.json")).items()}
D=dict(lines=[],shots=[],sfx=[],mus=[],pov=[],txt=[]); vo=np.zeros(SR*60); t=0.; _c={}
def wav(i):
    w=i[0]; a,b,c=Z[i]; q=1/.95 if w=="W" else 1   # Willi ist nach raucher.py 5 % langsamer
    if w not in _c: _c[w]=librosa.load(f"{ROH}/{w}.mp3",sr=SR)[0]
    x=_c[w][int(max(0,a*q-.06)*SR):int((b*q+.12)*SR)].copy(); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,"same")); k=np.where(e>.04*e.max())[0]; x=x[max(0,k[0]-1400):k[-1]+3000]; x[:200]*=np.linspace(0,1,200); x[-1200:]*=np.linspace(1,0,1200)
    return c,x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
def cut(s,d,**k):
    global t; D["shots"].append([round(t,3),round(t+d,3),s,k]); t+=d
def say(i,s,pre=.06,post=.14,**k):
    c,x=wav(i); a=t+pre; n=int(a*SR); vo[n:n+len(x)]+=x; b=a+len(x)/SR; D["lines"].append([round(a,3),round(b,3),i[0],c]); cut(s,b+post-t,**k)
def fx(n,d=0): D["sfx"].append([n,round(t+d,3)])
def pov(s): D["pov"].append([0,99,s])
def txt(s,a,b): D["txt"].append([round(t+a,3),round(t+b,3),s])
N=int(V[:-1]); A=V[-1]=="A"
if N==1:
    pov("pov: Heizung kaputt, Köln 2002"); fx("tel"); cut("buero",.9,an=0)
    if A: say("M0","marlies"); say("F0","schmitz",tel=1); 
    else: say("M1","marlies"); say("F1","schmitz",tel=1)
    say("M2","marlies",yell=1,post=.25)
if N==2:
    fx("steps"); cut("keller",.8,wer="WDC")
    if A: say("W0","willi",g=2); say("D0","dragan",post=.3); cut("willi",.7,an=0,blick=1)
    else: say("W1","willi",g=1,yell=1); say("C0","can",g=1,post=.3); cut("willi",.7,an=0,blick=1)
if N==3:
    for j in range(3): fx("klopf",.12+j*.32); txt("KLOPF",.12+j*.32,.34+j*.32)
    cut("rohr",1.15,klopf=1); cut("rohr",1.0,ohr=1); say("W2","rohr",ohr=1,dreh=1)
    if A: say("C1","can"); say("W3","willi",g=1,post=.25)
    else: say("C2","can"); say("W4","willi",g=1,yell=1,post=.25)
if N==4:
    say("D1" if A else "D3","dragan"); say("W5" if A else "W6","willi",g=1,yell=1); say("D2","dragan",post=.2); fx("giess",.1); cut("kaffee",1.3)
if N==5:
    pov("3 Stunden später"); fx("schraub",.1); cut("chaos",1.5)
    if A: say("W7","willi",zu=1); say("D4","dragan",teil=1); say("W8","willi",an=0,post=.5,zu=1)
    else: say("W9","willi",zu=1); say("C3","can",post=.3); cut("willi",.8,an=0,blick=1,zu=1)
if N==6:
    if A: say("C4","can",snake=1,schalter=1)
    else: say("C5","can",snake=1,schalter=1)
    fx("klick",.35); txt("KLICK",.35,.95); cut("schalter",.95,hand=.35); fx("wumm",.05); txt("WUMMM",.1,1.0); cut("kesselan",1.2); fx("grille",.1); cut("alle",1.6)
if N==7:
    if A: say("W10","willi",g=1); say("D5","dragan",post=.5,tasse=1)
    else: say("W11","willi",g=1); fx("schluerf",.15); cut("kaffee",1.4,trink=1)
if N==8:
    if A: fx("tipp",.05); say("M3","marlies",rech=1); say("F2","kundin2"); say("C6","can2",g=2); say("M4","marlies",g=2,post=.3)
    else: say("M5","marlies",rech=1); say("W12","willi2",an=0,post=.3); cut("marlies",.9,g=0,an=1)
if N==9:
    fx("steps"); cut("treppe",.9); say("F3" if A else "F4","treppe",da=1); fx("klick",.3); txt("KLICK",.3,.9); cut("schalter",.8,hand=.3,oma=1); fx("aus",.0); cut("kesselaus",1.0)
    if A: fx("tel"); cut("buero",.9,an=0); say("M6","marlies",post=.5)
    else: say("W2","dunkel",post=.7)
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]]; vo=vo[:int(t*SR)+1]; sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=90,lowpass=f=11000,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.14|0.10|0.07|0.04","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) if len(vo)>int(i*SR/12) else 0 for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
