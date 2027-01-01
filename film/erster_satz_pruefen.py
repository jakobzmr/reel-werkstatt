import whisper,torch,numpy as np;torch.set_num_threads(4)
m=whisper.load_model("small",download_root="../q",device="cpu")
for n,p in(("fertig","/home/user/polnische-baustelle/Reel10_Die-Kurwa-Kasse.mp4"),("trocken","w13/1B/vo_dry.wav"),("roh","../el/r15/ka.wav")):
    x=whisper.load_audio(p)[:int(2.25*16000)]; e=[round(float(np.sqrt((x[i*800:(i+1)*800]**2).mean())),3) for i in range(12)]
    r=m.transcribe(np.concatenate([np.zeros(16000,dtype="float32"),x]),language="de",fp16=False,word_timestamps=True); print(n,e,[(w["word"],round(w["start"]-1,2)) for s in r["segments"] for w in s["words"]])
