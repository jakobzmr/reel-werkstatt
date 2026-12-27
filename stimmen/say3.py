import torch,soundfile as sf,warnings,difflib,whisper,numpy as np,json; warnings.filterwarnings("ignore")
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from scipy.signal import resample_poly
from lines3 import K,M
torch.set_num_threads(4); m=C.from_local("m","cpu"); W=whisper.load_model("small",download_root="../q",device="cpu")
n=lambda s:"".join(c for c in s.lower().replace("w","v").replace("ß","ss") if c.isalpha() or c==" "); R={}
for who,L,ref,lang,cf in(("K",K,"ref_wut","de",.4),("M",M,"ref_lach","pl",.3)):
    m.prepare_conditionals("../q/"+ref+".wav",exaggeration=.6)
    for i,(cap,T,x) in L.items():
        best=(-1,)
        for a in range(4):
            t=T[a%len(T)]; torch.manual_seed(3+5*a+(who=="K")*5); w=m.generate(t,language_id=lang,exaggeration=x,cfg_weight=cf,temperature=.8)[0].numpy()
            h=W.transcribe(resample_poly(w,2,3).astype(np.float32),language="de",fp16=False,temperature=0)["text"]; q=max(difflib.SequenceMatcher(None,n(z),n(h)).ratio() for z in((t,cap) if who=="K" else (cap,)))
            if q>best[0]: best=(q,w,h)
            if q>.93: break
        sf.write(f"L3/{who}{i}.wav",best[1],m.sr); print(who+i,round(best[0],2),a+1,best[2],round(len(best[1])/m.sr,1),flush=True)
print("ENDE",flush=True)
