import sys,json,os; a=sys.argv; exec(open("vc.py").read().split("for o,ref")[0].replace("sys.argv[1]",repr(a[1])))
import numpy as np
import torch; torch.set_num_threads(2)
x,sr=sf.read("r12/a2.wav"); p=json.load(open("r12/zeiten.json"))["a2"][4]; s=max(0,p[0]-.2); sf.write("r12/_t.wav",x[int(s*sr):int((p[1]+.2)*sr)],sr)
w=v.generate("r12/_t.wav",target_voice_path="D1.wav").squeeze().numpy(); sf.write("r12/mond.wav",w,v.sr)
m,q=sf.read("r11/m_mix.wav"); assert q==v.sr; Z=json.load(open("r11/zeiten.json")); assert len(Z["m"])==17
t=len(m)/q+.3; o=np.concatenate([m,np.zeros(int(.3*q)),w,np.zeros(int(.5*q))]); d=p[0]-s
Z["m"].append([round(t+d,3),round(t+d+p[1]-p[0],3),p[2]])
sf.write("r11/_m.wav",o,q); json.dump(Z,open("r11/_z.json","w")); os.replace("r11/_m.wav","r11/m_mix.wav"); os.replace("r11/_z.json","r11/zeiten.json"); print("ok",len(w)/q)
