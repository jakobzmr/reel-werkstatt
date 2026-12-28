# vc6.py MODELL : r7/m_kris.wav satzgruppenweise auf Mareks Stimme D1 umwandeln -> r7/m_mix.wav (gleiche Zeiten)
import sys,json,os; a=sys.argv; exec(open("vc.py").read().split("for o,ref")[0].replace("sys.argv[1]",repr(a[1])))
import numpy as np
x,sr=sf.read("r7/m_kris.wav"); Z=json.load(open("r7/zeiten.json"))["m"]; o=None
for i in range(0,13,3):
    s=max(0,Z[i][0]-.2); e=Z[min(i+2,12)][1]+.25; sf.write("r7/_t.wav",x[int(s*sr):int(e*sr)],sr); w=v.generate("r7/_t.wav",target_voice_path="D1.wav").squeeze().numpy()
    if o is None: o=np.zeros(int(len(x)/sr*v.sr)+v.sr)
    k=int(s*v.sr); o[k:k+len(w)]=w[:len(o)-k]; print(i,round(e-s,1),round(len(w)/v.sr,1),flush=True)
sf.write("r7/_m.wav",o,v.sr); os.replace("r7/_m.wav","r7/m_mix.wav"); print("ok")
