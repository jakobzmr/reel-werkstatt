import sys,json,numpy as np
from PIL import Image
for k in sys.argv[1:]:
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h; c=im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1); a=np.asarray(c).astype(float); a=a.mean((0,1))*.86+(a-a.mean((0,1)))*1.2+np.random.default_rng(1).normal(0,5,(32,32,1)); Image.fromarray(np.clip(a,0,255).astype("uint8")).save("t/neck_"+k+".png")
Image.fromarray(np.full((8,8,3),(196,186,160),"uint8")).save("t/teeth.png")
