# plan.py VAR OUTDIR -> timing.json + vo.wav (Schnittplan aus den Sprachdateien)
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.environ["LINES"]); from lines3 import K,M
from scipy.signal import resample_poly
V,O=sys.argv[1:3]; LD=os.environ["LINES"]+"/L3/"; Q=os.environ["LINES"]+"/../q/"; SR=48000; os.makedirs(O,exist_ok=True)
F=json.load(open(os.environ["LINES"]+"/f3.json"))
ST=os.environ.get("ST","V1"); F={k:(a,Q+f"{ST}_{b}.wav",0,None) for k,(a,b) in F.items()}
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); vo=np.zeros(SR*120); t=0.
R4=os.environ["LINES"]+"/../el/r11/"; Z=json.load(open(R4+"zeiten.json"))
X={'k0': ('ka', 0, 'Das haben wir IMMER so gemacht!'), 'k1': ('ka', 1, 'Schule?! Das haben wir IMMER so gemacht!'), 'k2': ('ka', 2, 'Rad?! Haben wir noch nie gebraucht! Trag!'), 'k3': ('ka', 3, 'Feuer aus! Auf der Baustelle ist Rauchverbot!'), 'k4': ('ka', 4, 'Das Dach kommt nächste Woche!'), 'k5': ('ka', 5, 'Das ist offene Bauweise!'), 'k6': ('ka', 6, 'Die Steine waren alle!'), 'k7': ('ka', 7, 'Das IST ein Würfel! Mit Gefälle!'), 'k8': ('kb', 0, 'Der Turm ist gerade! Der BODEN ist schief!'), 'k9': ('kb', 1, 'Marek! Hast du die Wasserwaage benutzt?!'), 'k10': ('kb', 2, 'Bis Feierabend!'), 'k11': ('kb', 3, 'Sicher ist sicher!'), 'k12': ('kb', 4, 'Marek! Wo ist der Hammer?!'), 'k13': ('kb', 5, 'Ein kleiner Schritt für mich… WO ist der Hammer?!'), 'k14': ('kb', 6, 'Das ist kein Pfusch! Das ist TRADITION!'), 'k15': ('kb', 7, 'Das ist nicht schief! Das ist STIL!'), 'k16': ('kc', 0, 'Natürlich! An die Arbeit!'), 'k17': ('kc', 1, 'Das haben wir IMMER so gemacht!'), 'k18': ('kc', 2, 'Und noch NIE Beschwerden!'), 'm1': ('m', 0, 'Kurwa, ja! Schon immer.'), 'm2': ('m', 1, 'Kurwa, Chef! Immer schon.'), 'm3': ('m', 2, 'Kurwa, Chef! Hab ich Rad gebaut!'), 'm4': ('m', 3, 'Kurwa… Essen wieder kalt.'), 'm5': ('m', 4, 'Kurwa, Chef! Welche Woche?'), 'm6': ('m', 5, 'Kurwa, ja! Geld auch.'), 'm7': ('m', 6, 'Kurwa, Chef! Passt schon.'), 'm8': ('m', 7, 'Kurwa, ja, Chef! Als Hammer.'), 'm9': ('m', 8, 'Kurwa, Chef! Wann ist Feierabend?'), 'm10': ('m', 17, 'Kurwa, Chef! Sogar vom Mond kann man sehen!'), 'm11': ('m', 10, 'Kurwa, Chef… Ist im Bus.'), 'm12': ('m', 11, 'Kurwa, Chef… Ist weiter Weg.'), 'm13': ('m', 12, 'Kurwa, ja! Lange Tradition.'), 'm14': ('m', 13, 'Kurwa, nein! Das ist Pfusch.'), 'm15': ('m', 14, 'Kurwa, nein! Das war Chef.'), 'm16': ('m', 15, 'Kurwa, Chef! Du lebst noch?!'), 'm17': ('m', 16, 'Kurwa, Chef! Zweitausend Jahre?!'), 'z0': ('za', 0, 'Äh… Chef? Warum machen wir das so?'), 'z1': ('za', 1, 'Äh… Chef? In der Schule machen wir das anders.'), 'z2': ('za', 2, 'Äh… mein Rücken!'), 'z3': ('za', 3, 'Äh… Chef? Ich hab Feuer gemacht!'), 'z4': ('za', 4, 'Äh… sehr offen.'), 'z5': ('za', 5, 'Äh… damit das Wasser abläuft.'), 'z6': ('za', 6, 'Äh… Chef? Der Turm ist schief.'), 'z7': ('za', 7, 'Äh… das sieht man.'), 'z8': ('za', 8, 'Äh… Chef? Wie lang wird die Mauer?'), 'z9': ('za', 9, 'Äh… ich lauf schnell!'), 'z10': ('za', 10, 'Äh… im Bus.'), 'z11': ('za', 11, 'Äh… war das schon immer Pfusch?'), 'z12': ('za', 12, 'Äh… seit fünftausend Jahren.'), 'z13': ('za', 13, 'Äh… warum ist er schief?'), 'z14': ('za', 14, 'Äh… bestimmt Außerirdische!'), 'f0': ('fa', 0, 'Und wo ist das DACH?!'), 'f1': ('fa', 1, 'Ich hatte ein HAUS bestellt!'), 'f2': ('fa', 2, 'Warum ist das Haus oben spitz?!'), 'f3': ('fa', 3, 'Ich wollte einen WÜRFEL!'), 'f4': ('fa', 4, 'Wir sind in der WÜSTE!'), 'f5': ('fa', 5, 'Ich wollte nur einen Gartenzaun!'), 'f6': ('fa', 6, 'Der Carport ist ja schief!'), 'f7': ('fa', 7, 'Ein Tempel! Perfekt erhalten!'), 'f8': ('fa', 8, 'Unglaublich! Wie haben die das nur gebaut?'), 'f9': ('fa', 9, 'DOCH!')}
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
EPO=[None,"heute","stein","henge","aegypt","pisa","mauer","mond","zukunft","zukunft"][N]; B0=dict(ep=EPO)
def cu(s,d,**q): cut(s,d,**{**B0,**q})
def k(i,s="kg",**q): say("K",f"k{i}",s,**{**B0,**q})
def m(i,s="mg",**q): say("M",f"m{i}",s,**{**B0,**q})
def z(i,s="zg",**q): say("Z",f"z{i}",s,**{**B0,**q})
def f(i,s="fg",**q): say("F",f"f{i}",s,**{**B0,**q})
def fx(n,d=0): D["sfx"].append([n,t+d])
ZT={2:"Steinzeit",3:"Stonehenge",4:"Ägypten",5:"Pisa",6:"Chinesische Mauer",7:"Mond, 1969",8:"In 2000 Jahren",9:"In 2000 Jahren"}
D["pov"]=[0,99,ZT.get(N,"„Haben wir immer so gemacht!“")]
if 1<N<9: fx("pling",.02); cu("tot",.95)
if N==1 and A: z(0,"weit",wer="KZM",gz=1); k(0,yell=1); m(1,post=.35)
if N==1 and not A: z(1,"weit",wer="KZM",gz=1); k(1,yell=1); m(2,post=.35)
if N==2 and A: m(3,"weit",wer="KM",g=1); k(2,yell=1); fx("sigh",.1); z(2,post=.3)
if N==2 and not A: z(3,"weit",wer="KZM",gz=2); k(3,yell=1); m(4,post=.3)
if N==3 and A: f(0,"weit",wer="KFM",gf=1); k(4,an=.1); m(5,post=.3)
if N==3 and not A: f(1,"weit",wer="KFZ",gf=1); k(5,an=.1); z(4,gz=2,post=.3)
if N==4 and A: f(2,"weit",wer="KFM",gf=1); k(6,an=.2); m(6,post=.3)
if N==4 and not A: f(3,gf=1); k(7); z(5,gz=1); f(4,"weit",wer="KFZ",gf=1,post=.25)
if N==5 and A: z(6,"weit",wer="KZM",gz=1); k(8); fx("crick",.05); m(7,g=1,post=.3)
if N==5 and not A: k(9,"weit",wer="KZM",yell=1); m(8); z(7,post=.2); fx("crick",.05); cu("tot",.6)
if N==6 and A: z(8,"weit",wer="KZM",gz=2); k(10,yell=1); m(9,post=.3)
if N==6 and not A: f(5,"weit",wer="KFM"); k(11,an=.1); m(10,g=1,post=.3)
if N==7 and A: k(12,"weit",wer="KZM",yell=1); m(11); z(9,gz=1,post=.2); cu("tot",.5)
if N==7 and not A: k(13,an=.1); z(10,gz=2); m(12,"weit",wer="KZM",post=.35)
if N==8 and A: f(7,"weit",wer="ZFM"); z(13,gz=1); m(14,nein=1,post=.35)
if N==8 and not A: f(8,"weit",wer="ZFM"); z(14,gz=1); m(15,nein=1,post=.35)
if N==9 and A: fx("open",.02); cu("kg",.35); k(17,yell=1); m(16,zoom=1); k(16); z(0,"weit",wer="KZM",gz=1,pre=.15,post=.12)
if N==9 and not A: fx("open",.02); cu("kg",.35); k(17,yell=1); m(17,zoom=1); k(18,an=.1); f(9,zoom=1,post=.5)
MU=1
D["dur"]=round(t,3); D["mus"]=[["g",0,t,1,.5]] if MU else []; vo=vo[:int(t*SR)+1]
sf.write(O+"/vo_dry.wav",vo,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/vo_dry.wav","-af","highpass=f=100,equalizer=f=280:t=q:w=1:g=2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=6:release=120,aecho=0.95:0.8:11|19|31|47:0.16|0.12|0.08|0.05","-ar","48000",O+"/vo.wav"],check=True)
e=[float(np.sqrt((vo[int(i*SR/12):int((i+1)*SR/12)]**2).mean()+1e-12)) for i in range(int(t*12)+1)]; D["env"]=[round(min(1,x/.16),3) for x in e]
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); print(V,D["dur"],len(D["shots"]))
