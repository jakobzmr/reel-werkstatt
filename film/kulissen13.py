# malt Neujahrsmorgen und Kassenschilder fuer "Die Kurwa-Kasse"
from PIL import Image,ImageDraw,ImageFont
import numpy as np,random
R=np.random.default_rng(13); r=random.Random(13); N=640; H0=501
def rau(im,a): x=np.asarray(im.convert("RGB")).astype(float); return Image.fromarray(np.clip(x+R.normal(0,a,x.shape[:2]+(1,)),0,255).astype("uint8"))
F=lambda s:ImageFont.truetype("px8.ttf",s)
y=np.clip(np.linspace(0,1,N)[:,None,None]*1.25,0,1); im=Image.fromarray((np.array((86,150,222))*(1-y)+np.array((255,206,170))*y).repeat(N,1).astype("uint8")); d=ImageDraw.Draw(im)
for cx,cy,s in((120,120,1.1),(330,70,.9),(510,170,1.2),(250,230,.7)):
    for dx,dy,q in((-34,6,22),(-10,-8,30),(22,-2,26),(44,8,18)): d.ellipse((cx+(dx-q)*s,cy+(dy-q*.6)*s,cx+(dx+q)*s,cy+(dy+q*.6)*s),fill=(255,246,240))
d.ellipse((300,300,372,372),fill=(255,240,180))
for x,w,h,c in((0,70,46,(190,206,232)),(110,150,70,(176,196,226)),(380,170,62,(184,202,230)),(540,110,84,(172,192,224))): d.polygon([(x-30,H0),(x+w/2,H0-h*1.9),(x+w+30,H0)],fill=c); d.polygon([(x+w/2-20,H0-h*1.55),(x+w/2,H0-h*1.9),(x+w/2+20,H0-h*1.55)],fill=(250,252,255))
for x,w,h,c in((120,74,92,(226,196,150)),(196,60,120,(214,150,130)),(258,84,84,(236,214,170)),(410,70,108,(200,176,160)),(482,80,88,(230,190,140))):
    d.rectangle((x,H0-h,x+w,N),fill=c); d.polygon([(x-7,H0-h),(x+w/2,H0-h-36),(x+w+7,H0-h)],fill=(250,252,255)); d.polygon([(x-2,H0-h),(x+w/2,H0-h-25),(x+w+2,H0-h)],fill=(176,74,60)); d.rectangle((x+w-22,H0-h-44,x+w-12,H0-h-14),fill=(150,80,70)); [d.ellipse((x+w-22+j*5,H0-h-62-j*14,x+w-8+j*9,H0-h-48-j*12),fill=(236,236,240)) for j in range(3)]
    for a in range(int(w//24)):
        for b in range(int(h//30)): d.rectangle((x+8+a*24,H0-h+10+b*30,x+20+a*24,H0-h+26+b*30),fill=(90,120,160),outline=(250,250,250))
d.rectangle((352,H0-190,392,N),fill=(206,186,160)); d.polygon([(346,H0-190),(372,H0-262),(398,H0-190)],fill=(250,252,255)); d.ellipse((356,H0-180,388,H0-148),fill=(255,250,230),outline=(90,70,60),width=2); d.line((372,H0-164,362,H0-158),fill=(20,16,20),width=3); d.line((372,H0-164,384,H0-171),fill=(20,16,20),width=3)
d.rectangle((0,H0-6,N,N),fill=(240,246,255)); rau(im,3).save("t/b_neujahr.png")
K=(30,24,20); Ro=(206,24,24)
def schild(name,wh,zl,bg=(255,214,40)):
    im=Image.new("RGB",wh,bg); d=ImageDraw.Draw(im); d.rectangle((3,3,wh[0]-4,wh[1]-4),outline=K,width=6); [d.text((x,yy),t,font=F(s),fill=c,anchor="mm") for x,yy,t,s,c in zl]; im.save("t/"+name+".png")
schild("s_kurwa",(300,300),[(150,62,"KURWA",64,Ro),(150,142,"=",60,K),(150,222,"1 EURO",70,K)]); schild("s_kasse",(300,170),[(150,54,"KURWA-",58,Ro),(150,116,"KASSE",62,K)],(250,250,246))
x=np.zeros((128,128,3))+(196,140,20)
im=Image.fromarray(x.astype("uint8")); d=ImageDraw.Draw(im)
for i in range(150): a,b=r.randint(-8,124),r.randint(-8,124); c=r.choice([(255,214,60),(240,186,40),(255,232,120),(206,206,214)]); d.ellipse((a,b,a+20,b+13),fill=c,outline=(120,80,10))
im.save("t/muenzen.png"); Image.new("RGB",(16,16),(196,226,236)).save("t/glasb.png")
