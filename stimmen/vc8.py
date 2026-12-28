# vc6.py MODELL : r8/m_kris.wav satzgruppenweise auf Mareks Stimme D1 umwandeln -> r8/m_mix.wav (gleiche Zeiten)
import sys,json,os; a=sys.argv; exec(open("vc.py").read().split("for o,ref")[0].replace("sys.argv[1]",repr(a[1])))
import numpy as np
x,sr=sf.read("r8/m_kris.wav"); Z=json.load(open("r8/zeiten.json"))["m"]; o=None
for i in range(0,20,4):
    s=max(0,Z[i][0]-.2); e=Z[min(i+3,19)][1]+.25; sf.write("r8/_t.wav",x[int(s*sr):int(e*sr)],sr); w=v.generate("r8/_t.wav",target_voice_path="D1.wav").squeeze().numpy()
    if o is None: o=np.zeros(int(len(x)/sr*v.sr)+v.sr)
    k=int(s*v.sr); o[k:k+len(w)]=w[:len(o)-k]; print(i,round(e-s,1),round(len(w)/v.sr,1),flush=True)
sf.write("r8/_m.wav",o,v.sr); os.replace("r8/_m.wav","r8/m_mix.wav"); print("ok")
