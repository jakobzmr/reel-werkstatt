# umschnitt.py 3|4 : schnellerer Anfang aus den fertigen Bildern von Folge 3/4 ($W1/fertig/ganz -> $W1/kurz). Danach musik_fN.py und comp_f1.py wie in fertig_fN.sh (siehe umschnitt.sh)
import json,os,sys,shutil,numpy as np,soundfile as sf
n=sys.argv[1]; W=os.environ["W1"]; A=W+"/fertig/ganz/"; B=W+"/kurz/"; T=json.load(open(A+"timing.json")); v,sr=sf.read(A+"vo.wav"); N=len(os.listdir(A+"f"))
if n=="3": TE=None; s0=47; pov=[[0,3.25,"2002|Rohrbruch im Ausland"]]            # direkt mit Willi und dem Zettel
else: TE=([479]*3+list(range(479,501)),452); s0=5; pov=[[25/12,25/12+4.2,"2002|Eine Stunde vorher"]]  # vorne: "Schef, der Praesident schwimmt vorbei!" zum Bild des Praesidenten
fr=[]; vo=[]; o=0; L=[]; SH=[]; SF=[]; MU=[]; TX=[]; EN=[]
def ton(a,b): x=v[int(a*sr):int(b*sr)].copy(); k=int(.008*sr); r=np.linspace(0,1,k); r=r if x.ndim==1 else r[:,None]; x[:k]*=r; x[-k:]*=r[::-1]; return x
if TE:
    f,a0=TE; a0/=12; d=len(f)/12; fr+=f; vo.append(ton(a0,a0+d)); L+=[[l[0]-a0,min(l[1]-a0,d-.02),*l[2:]] for l in T["lines"] if a0<=l[0]<a0+d-.1]; SH.append([0,d,"praes",dict(w=.55,leck=1)]); SF.append(["plaetscher",.05]); MU.append([0,.42]); EN+=[0]*len(f); o=d
a0=s0/12; D=T["dur"]; fr+=range(s0,N); vo.append(ton(a0,D)); q=o-a0
L+=[[l[0]+q,l[1]+q,*l[2:]] for l in T["lines"] if l[0]>=a0]; SH+=[[max(a,a0)+q,b+q,s,k] for a,b,s,k in T["shots"] if b>a0+.03]; SF+=[[m,max(x,a0)+q] for m,x in T["sfx"] if x>=a0 or (m=="tel" and n=="4")]
MU+=[[max(a,a0)+q,m] for i,(a,m) in enumerate(T["mus"]) if (T["mus"][i+1][0] if i+1<len(T["mus"]) else 1e9)>a0+.05]; TX=[[a+q,b+q,s] for a,b,s in T["txt"] if a>=a0]; EN+=T["env"][s0:]
U=json.load(open(os.path.dirname(os.path.abspath(__file__))+f"/folge{n}/untertitel_hd.json")); L=[[*l[:3],U.get(l[3],l[3])] for l in L]   # Ton Koelsch, Untertitel Hochdeutsch
T.update(lines=L,shots=SH,sfx=SF,mus=MU,pov=pov,txt=TX,env=EN,dur=D+q)
shutil.rmtree(B,ignore_errors=True); os.makedirs(B+"f"); [os.symlink(os.path.realpath(f"{A}f/f{f:04d}.png"),f"{B}f/f{i:04d}.png") for i,f in enumerate(fr)]
json.dump(T,open(B+"timing.json","w")); sf.write(B+"vo.wav",np.concatenate(vo),sr); print("dur",T["dur"],"Bilder",len(fr)/12,"Ton",sum(map(len,vo))/sr,L[:3],MU[:3],SF[:3])
