# einzelne Marek-Saetze neu umwandeln, in m_mix einsetzen wenn besser
import sys,json,os; a=["",sys.argv[1]]; exec(open("vc.py").read().split("for o,ref")[0].replace("sys.argv[1]",repr(a[1])))
import numpy as np
Z=json.load(open("r17/zeiten.json"))
for n,f,i in((2,"a1",3),(2,"a2",3),(6,"b1",2),(6,"b2",2),(8,"b1",4),(8,"b2",4)):
    x,sr=sf.read(f"r17/{f}.wav"); s,e,_=Z[f][i]; y=x[int((s-.15)*sr):int((e+.25)*sr)]; y=np.concatenate([np.zeros(int(.2*sr)),y,np.zeros(int(.2*sr))]); sf.write("r17/_u.wav",y,sr); w=v.generate("r17/_u.wav",target_voice_path="D1.wav").squeeze().numpy(); sf.write(f"r17/n{n}_{f}.wav",w,v.sr); print(n,f,round(len(w)/v.sr,2),flush=True)
print("fertig")
