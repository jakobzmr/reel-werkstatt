# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r16/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'EIN Dübel! Wegen EINEM Dübel steht hier ALLES!'), 'k1': ('ka', 1, 'EIN Dübel?!'), 'k2': ('ka', 2, 'Da fehlt nur EIN Dübel!'), 'k3': ('ka', 3, 'Zehn Minuten, Marek! ZEHN!'), 'k4': ('ka', 4, 'Das haben schon viele gesagt.'), 'k5': ('ka', 5, 'Und?'), 'q0': ('kb', 0, 'Marek! Wo BLEIBST du?!'), 'q1': ('kb', 1, 'Nicht erschrecken!'), 'q2': ('kb', 2, 'Der dübelt sich schon durch.'), 'q3': ('kb', 3, 'Fast! Fehlt nur EIN Dübel.'), 'q4': ('kb', 4, 'Und der DÜBEL?!'), 'q5': ('kb', 5, 'Das ist ein ACHTER! Ich brauch einen SECHSER!'), 'q6': ('kb', 6, 'Zehn Minuten, hat er gesagt.'), 'm0': ('m', 0, 'Kurwa, Chef! Ich hole! Zehn Minuten!'), 'm1': ('m', 1, 'Kurwa! Fehlt Dübel!'), 'm2': ('m', 2, 'Kurwa, ist nur Baumarkt!'), 'm3': ('m', 3, 'Kurwa! Grill ist Angebot!'), 'm4': ('m', 4, 'Hier in Gang siebzehn wohnen Leute!'), 'm5': ('m', 5, 'Da! Da! Ein Verkäufer!'), 'm6': ('m', 6, 'Kurwa! Weg ist er!'), 'm7': ('m', 7, 'Kurwa, Chef! War alles Angebot!'), 'm8': ('m', 8, 'Kurwa, Chef! Hab ich Dübel!'), 'm9': ('m', 9, 'Ooh… Kurwa!'), 'z0': ('za', 0, 'Komm gesund wieder, Marek!'), 'z1': ('za', 1, 'Mein Opa ist auch nur kurz zum Baumarkt.'), 'z2': ('za', 2, 'Oma hat wieder geheiratet.'), 'z3': ('za', 3, 'Chef… kommt er noch?'), 'z4': ('za', 4, 'Chef? Ich geh jetzt in Rente.'), 'f0': ('fa', 0, 'Herr Krause! Meine Dusche liegt im KELLER!'), 'f1': ('fa', 1, 'Herr Krause! Mein Enkel zieht schon AUS!'), 'f2': ('fa', 2, 'Ist mein Bad jetzt fertig?')}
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


N=int(V[:-1]); A=V[-1]=="A"; I=dict(ep="innen"); S_=dict(ep="strasse"); C_=dict(ep="kabine"); BM=dict(ep="baumarkt"); AL=dict(alt=1)
def cu(s,d,o,**q): cut(s,d,**{**o,**q})
def k(i,s,o,**q): say("K",i,s,**{**o,**q})
def m(i,s,o,**q): say("M",f"m{i}",s,**{**o,**q})
def z(i,s,o,**q): say("Z",f"z{i}",s,**{**o,**q})
def f(i,o,**q): say("F",f"f{i}","if",**{**o,**q})
def fx(n,d=0): D["sfx"].append([n,t+d])
PV=[]
def topf(s,d=0): PV.append([t+d,s])
if N==1: topf("Es fehlt nur EIN Dübel!")
if V=="1A": fx("slam",.0); k("k0","ik",I,yell=1,pre=.14,sturz=-.42); mid(.40,"ik",**I,yell=1,nah=1); m(0,"im",I,post=.15)
if V=="1B": fx("slam",.52); m(1,"im",I,boom2=1,zoom=1,pre=.10,post=.25); k("k1","ik",I,yell=1); m(0,"im",I,post=.15)
if V=="1C": f(0,I,gf=1,zoom=1,pre=.0); fx("slam",.2); cu("loch",1.0,I); k("k2","ik",I,yell=1); m(0,"im",I,post=.15)
if V=="1D": fx("slam",.02); fx("slam",.17); fx("crack",.2); cu("krach",11/12,I); f(0,I,gf=1,zoom=1,pre=.0); fx("bonk",.45); cu("loch",1.0,I,ruhe=1); k("k2","ik",I,yell=1); m(0,"im",I,post=.15)
def weg(): topf("Marek weg seit: 1 Minute",.5); fx("motor",.0); cu("sv",1.5,S_)
if N==2: topf("Nur kurz zum Baumarkt")
if V=="2A": k("k3","sk",S_,yell=1); z(0,"sz",S_); m(2,"mk",C_); k("k4","sk",S_,an=.2,gk=4,post=.15); weg()
if V=="2B": z(1,"sz",S_); k("k5","sk",S_,an=.2,gk=4,post=.2); z(2,"sz",S_,post=.2); m(2,"mk",C_,zoom=1); weg()
if N==3: topf("Marek weg seit: 3 Stunden"); fx("gong"); cu("bt",1.1,BM); k("q0","ik",I,gk=3,an=.9); topf("Marek weg seit: 3 Tagen")
if V=="3A": m(3,"bm",BM,bart=.07); m(4,"bm",BM,bart=.07,zelt=1,g=1,post=.35)
if V=="3B": m(5,"bp",BM,g=1); k("q1","ik",I,gk=3,an=.3); fx("steps",.05); fx("steps",.5); cu("bf",1.1,BM); m(6,"bm",BM,zoom=1,bart=.07,post=.2)
if N==4: topf("Marek weg seit: 20 Jahren"); fx("crick",.0); cu("alt",1.2,I)
if V=="4A": z(3,"iz",I); k("q2","ik",I,alt=1,an=0); f(1,{**I,**AL},gf=1,zoom=1,post=.2)
if V=="4B": f(2,{**I,**AL}); k("q3","ik",I,alt=1,an=0); z(4,"iz",I,post=.25)
if N==5:
    LA=dict(voll=1,bart=.34,bartm="bartg"); topf("MAREK IST ZURÜCK!"); fx("motor",-.1); fx("hupe",.55); cu("sr",1.5,{**S_,**AL})
    if A: m(7,"mk",{**C_,**LA}); k("q4","sk",{**S_,**AL},an=.7,bus=0,post=.15); cu("mk",.7,{**C_,**LA},starr=1,motor=0)
    else: m(8,"mk",{**C_,**LA},duebel=1); k("q5","sk",{**S_,**AL},yell=1,bus=0); 
    m(9,"mk",{**C_,**LA},zoom=1,motor=0,post=.2); fx("reifen",.05); fx("motor",.1); topf("Marek weg seit: schon wieder",.4); cu("sv",1.6,{**S_,**AL},voll=1,rast=1)
    k("q6","ende",S_,post=.2); topf("Folgen! Vielleicht kommt er."); fx("crick",.1); cu("ende",1.5,S_)
D["povs"]=[[a,(PV[n+1][0] if n+1<len(PV) else 99),s] for n,(a,s) in enumerate(PV)]
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
