# stimmen_mischen.py MODELL REF1 REF2 ANTEIL1 EIN=AUS.. : Aufnahmen auf eine Mischung zweier Klangfarben umwandeln (Aussprache und Melodie bleiben)
import sys,time,torch,librosa,numpy as np,soundfile as sf
from chatterbox.vc import ChatterboxVC
from chatterbox.models.s3gen import S3Gen
from safetensors.torch import load_file
torch.set_num_threads(4); d,r1,r2,p=sys.argv[1:5]; p=float(p)
g=S3Gen(); g.load_state_dict(load_file(d+"/s3gen.safetensors"),strict=False); g.eval(); v=ChatterboxVC(g,"cpu")
def ref(f): x,_=librosa.load(f,sr=24000); return librosa.effects.trim(x/np.abs(x).max()*.9,top_db=35)[0]
a,b=ref(r1),ref(r2); n=int(10*24000); k=int(n*p)
E=[g.embed_ref(torch.from_numpy(x[:n]).float(),24000,device="cpu")["embedding"] for x in(a,b)]
v.ref_dict=g.embed_ref(torch.from_numpy(np.concatenate([a[:k],b[:n-k]])).float(),24000,device="cpu"); v.ref_dict["embedding"]=p*E[0]+(1-p)*E[1]
for q in sys.argv[5:]:
    i,o=q.split("="); t=time.time(); w=v.generate(i).squeeze().numpy(); sf.write(o,w,v.sr); print(o,round(len(w)/v.sr,1),"s Ton,",round(time.time()-t),"s Rechenzeit",flush=True)
