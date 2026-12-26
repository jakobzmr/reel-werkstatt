import torch,soundfile as sf,warnings,difflib,whisper,numpy as np,time; warnings.filterwarnings("ignore")
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from scipy.signal import resample_poly
torch.set_num_threads(4); m=C.from_local("m","cpu"); W=whisper.load_model("small",download_root="../q",device="cpu")
n=lambda s:"".join(c for c in s.lower().replace("w","v").replace("sz","sch") if c.isalpha() or c==" ")
K=[("Marek! Um drei Uhr kommt die Kundin! Dann steht die Küche!",.7),("Moment mal. Das ist doch kein Bohrer.",.55),("Kurwa. Rutsch mal, Marek.",.45)]
M=[("Spokojnie, szefie! Mus ich nur noch, kurwa, sznel machen syfon.",.65,"Spokojnie, Szefie! Muss ich nur noch, kurwa, schnell machen Siphon."),("Kurwa! Szefie! Nie, nie! Ich teste nur szrank!",.8,"Kurwa! Szefie! Nie, nie! Ich teste nur Schrank!"),("Mamo... jeszcze pięć minut...",.35,"Mamo, jeszcze pięć minut")]
J=[("K1","ref_hess",K,"de",.35),("M1","ref_lall",M,"pl",.35),("K2","ref_wut",K,"de",.35),("M2","ref_lach",M,"pl",.35),("K3","ref_ekel",K,"de",.35)]
for tag,ref,L,lang,cf in J:
    m.prepare_conditionals("../q/"+ref+".wav",exaggeration=.6)
    for i,l in enumerate(L):
        t,x=l[:2]; want=l[2] if len(l)>2 else t; best=(-1,)
        for s in (3,8):
            a=time.time(); torch.manual_seed(s); w=m.generate(t,language_id=lang,exaggeration=x,cfg_weight=cf,temperature=.8)[0].numpy()
            h=W.transcribe(resample_poly(w,2,3).astype(np.float32),language="pl" if "Mamo" in t else "de",fp16=False,temperature=0)["text"]; q=difflib.SequenceMatcher(None,n(want),n(h)).ratio()
            if q>best[0]: best=(q,w,h,s)
            if q>.9: break
        sf.write(f"pr/{tag}_{i}.wav",best[1],m.sr); print(tag,i,round(best[0],2),best[3],best[2],round(len(best[1])/m.sr,1),"s |",round(time.time()-a),flush=True)
print("ENDE",flush=True)
