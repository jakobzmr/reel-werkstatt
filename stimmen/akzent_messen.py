# Akzent je Datei: polnisch/(polnisch+deutsch) ueber 3s-Fenster, nur Encoder+1 Schritt (schnell)
import whisper,sys,numpy as np
m=whisper.load_model("small",download_root="../q",device="cpu")
for f in sys.argv[1:]:
    x=whisper.load_audio(f); r=[]
    for a in range(0,max(1,len(x)-32000),40000):
        y=x[a:a+64000]
        if np.sqrt((y**2).mean())<.01: continue
        _,p=m.detect_language(whisper.log_mel_spectrogram(whisper.pad_or_trim(y))); r.append(p["pl"]/(p["pl"]+p["de"]))
    print(f,"Akzent",round(float(np.mean(r)),2),[round(q,2) for q in r],flush=True)
