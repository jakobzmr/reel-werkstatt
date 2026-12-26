# Marek: deutscher Text in polnischer Lautschrift, gelesen vom polnischen Sprachmodell
import sys,time,torch,json,soundfile as sf,warnings; warnings.filterwarnings("ignore")
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
torch.set_num_threads(4)
m=C.from_local("m","cpu")
ref,seeds,tag=sys.argv[1],[int(x) for x in sys.argv[2].split(",")],sys.argv[3]
only=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
T=[("Spokojnie, szefie! Kiche ist fast fertyk. Mus ich nur noch, kurwa, sznel machen syfon.",.65),
("Mamo... jeszcze pięć minut...",.35),
("Kurwa! Szefie! Nie, nie! Ich teste nur szrank!",.85),
("No kurwa, heren zi mal, wi lajze ist szrank.",.55),
("Soft klołs. Prima kwalitet.",.45),
("Proszę, szefie. Ist noch plac.",.5),
("Kurwa mać, ist eng hir.",.6),
("Szefie, bez stresu! Erst kafe, dan kiche.",.6),
("Kurwa, wo ist licht?",.6),
("Um draj? Kurwa, um draj ich bin szon cu hauze!",.75),
("Kurwa... nie teraz...",.35),
("Kurwa! Szon? Dan bis morgen, szefie!",.8),
("Kurwa! Eee... amen.",.7),
("Najn, szefie! Ich hab nur augen kontroliert. Fon innen.",.5),
("Ales dicht, kurwa.",.45)]
for i,(t,x) in enumerate(T):
    if only and i not in only: continue
    for s in seeds:
        a=time.time(); torch.manual_seed(s)
        w=m.generate(t,language_id="pl",audio_prompt_path=ref,exaggeration=x,cfg_weight=.4,temperature=.75)
        sf.write(f"{tag}{i}_{s}.wav",w[0].numpy(),m.sr); print(tag,i,s,round(w.shape[1]/m.sr,1),"s in",round(time.time()-a),flush=True)
