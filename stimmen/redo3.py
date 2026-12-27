import torch,soundfile as sf,warnings,difflib,whisper,numpy as np; warnings.filterwarnings("ignore")
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from scipy.signal import resample_poly
torch.set_num_threads(4); m=C.from_local("m","cpu"); W=whisper.load_model("small",download_root="../q",device="cpu")
n=lambda s:"".join(c for c in s.lower().replace("w","v").replace("ß","ss") if c.isalpha() or c==" ")
hear=lambda w:W.transcribe(resample_poly(w,2,3).astype(np.float32),language="de",fp16=False,temperature=0)["text"]
for who,i,cap,T,x,ref,lang,cf in(("K","6A","Das Doppelte. Der Pfuscher war teuer.",["Das Doppelte! Der Pfuscher war nämlich teuer.","Das Doppelte. Denn der Pfuscher war teuer."],.55,"ref_wut","de",.45),
 ("M","3A","Kurwa! Hat gemacht mit Augen zu!",["Kurwa, szef! Hat gemacht mit augen cu!"],.7,"ref_lach","pl",.3),("M","5B","Kurwa, ich war nie hier.",["Kurwa. Ich war ni, ni hier.","Kurwa. Ich war niemals hier."],.5,"ref_lach","pl",.35)):
    m.prepare_conditionals("../q/"+ref+".wav",exaggeration=.6); best=(-1,)
    for a in range(5):
        t=T[a%len(T)]; torch.manual_seed(40+7*a); w=m.generate(t,language_id=lang,exaggeration=x,cfg_weight=cf,temperature=.75)[0].numpy(); h=hear(w); q=max(difflib.SequenceMatcher(None,n(z),n(h)).ratio() for z in(t,cap)); print("NEU",who+i,round(q,2),a,h,flush=True)
        if q>best[0]: best=(q,w,h,a)
        if q>.95: break
    sf.write(f"L3/{who}{i}_neu.wav",best[1],m.sr); print("BEST",who+i,best[0],best[3],best[2],flush=True)
