# malt Silvesternacht, Estrich und Schilder fuer "Dieses Jahr noch fertig"
from PIL import Image,ImageDraw,ImageFont
import numpy as np,random
R=np.random.default_rng(12); r=random.Random(12); N=640; H0=501
def rau(im,a): x=np.asarray(im.convert("RGB")).astype(float); return Image.fromarray(np.clip(x+R.normal(0,a,x.shape[:2]+(1,)),0,255).astype("uint8"))
F=lambda s:ImageFont.truetype("px8.ttf",s)
y=np.clip(np.linspace(0,1,N)[:,None,None]*1.2,0,1); im=Image.fromarray((np.array((14,16,50))*(1-y)+np.array((74,52,112))*y).repeat(N,1).astype("uint8")); d=ImageDraw.Draw(im)
for i in range(170): x,yy=r.randint(0,N),r.randint(0,380); c=r.randint(120,250); d.rectangle((x,yy,x+1,yy+1),fill=(c,c,min(255,c+20)))
d.ellipse((196,130,246,180),fill=(250,246,214)); d.ellipse((184,122,230,168),fill=(20,20,56))
for x,w,h,c in((120,74,92,(52,44,74)),(196,60,120,(64,50,80)),(258,84,84,(48,42,72)),(410,70,108,(58,48,78)),(482,80,88,(50,42,70))):
    d.rectangle((x,H0-h,x+w,N),fill=c); d.polygon([(x-7,H0-h),(x+w/2,H0-h-36),(x+w+7,H0-h)],fill=(226,234,250)); d.polygon([(x-2,H0-h),(x+w/2,H0-h-27),(x+w+2,H0-h)],fill=(110,60,62))
    for a in range(int(w//24)):
        for b in range(int(h//30)): d.rectangle((x+8+a*24,H0-h+10+b*30,x+20+a*24,H0-h+26+b*30),fill=r.choice([(255,214,110),(255,190,80),(40,36,60)]))
d.rectangle((352,H0-190,392,N),fill=(70,60,88)); d.polygon([(346,H0-190),(372,H0-262),(398,H0-190)],fill=(226,234,250)); d.ellipse((356,H0-180,388,H0-148),fill=(255,246,210)); d.line((372,H0-164,372,H0-176),fill=(20,16,20),width=3); d.line((372,H0-164,369,H0-174),fill=(20,16,20),width=3)
d.rectangle((0,H0-6,N,N),fill=(206,218,240)); rau(im,3).save("t/b_silvester.png")
x=np.full((256,256,3),(134,132,130),float); yy,xx=np.mgrid[0:256,0:256]; x+=(8*np.sin(xx/19+2*np.sin(yy/23))+6*np.sin(yy/11+np.sin(xx/31)))[...,None]; Image.fromarray(np.clip(x+R.normal(0,5,(256,256,1)),0,255).astype("uint8")).save("t/g_estrich.png")
def schild(name,wh,zl,bg=(255,214,40)):
    im=Image.new("RGB",wh,bg); d=ImageDraw.Draw(im); d.rectangle((3,3,wh[0]-4,wh[1]-4),outline=(30,24,20),width=5)
    for x,yy,t,s,c,st in zl:
        d.text((x,yy),t,font=F(s),fill=c,anchor="mm")
        if st: w=d.textlength(t,font=F(s))/2+6; d.line((x-w,yy+7,x+w,yy-7),fill=(214,30,30),width=8)
    im.save("t/"+name+".png")
K=(30,24,20); schild("s_termin",(300,300),[(150,48,"FERTIG",56,K,0),(150,112,"2024",60,K,1),(150,176,"2025",60,K,1),(150,244,"2026!",66,(200,30,30),0)]); schild("s_bad",(200,100),[(100,50,"BAD",62,K,0)],(250,250,250))
for n,c in(("orange",(255,150,40)),("rosa",(255,90,170)),("tuerkis",(70,230,230))): Image.new("RGB",(16,16),c).save(f"t/{n}.png")
