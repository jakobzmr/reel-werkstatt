import sys,json,whisper,numpy as np,soundfile as sf
from scipy.signal import resample_poly
m=whisper.load_model("small",download_root=".",device="cpu")
for o in sys.argv[1:]:
    x,sr=sf.read(o+".wav"); a=resample_poly(x,2,3).astype(np.float32)
    r=m.transcribe(a,language="de",fp16=False,temperature=0,condition_on_previous_text=False,word_timestamps=True)
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same")); q=np.where(e>.025*e.max())[0]; br=np.where(np.diff(q)>.2*sr)[0]
    isl=[(round(float(p),2),round(float(z),2)) for p,z in zip(np.r_[q[0],q[br+1]]/sr,np.r_[q[br],q[-1]]/sr)]
    f=[]
    for i in range(0,len(x)-2048,1024):
        w=x[i:i+2048]
        if w.std()<.5*x.std(): continue
        c=np.correlate(w,w,"full")[2047:]; k=60+c[60:400].argmax()
        if c[k]>.45*c[0]: f.append(sr/k)
    W=[(w["word"].strip(),round(float(w["start"]),2),round(float(w["end"]),2)) for s in r["segments"] for w in s["words"]]
    json.dump(dict(isl=isl,words=W),open(o+".al.json","w"))
    print("##",o,"f0",np.percentile(f,[10,50,90]).round()); print(" ".join(f"{w}@{s}" for w,s,_ in W)); print(isl,flush=True)
