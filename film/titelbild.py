# titelbild.py OBEN.png UNTEN.png TEXT OUT FONT : geteiltes Titelbild 1080x1920, Wichtiges im mittleren 3:4-Feld
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
a,b,tx,o,f=sys.argv[1:6]; W,H=1080,1920
E=lambda p:ImageEnhance.Color(ImageEnhance.Contrast(Image.open(p).convert("RGB")).enhance(1.1)).enhance(1.15)
def fit(im,s,x,y):
    im=im.resize((int(W*s),int(H*s)),3); c=Image.new("RGB",(W,H)); c.paste(im,(x,y)); return c
A=fit(E(a),1.0,0,-190); B=fit(E(b),1.0,0,430)
m=Image.new("L",(W,H),0); ImageDraw.Draw(m).polygon([(0,1010),(W,850),(W,H),(0,H)],fill=255); A.paste(B,(0,0),m)
d=ImageDraw.Draw(A); d.line([(0,1010),(W,850)],fill=(255,214,40),width=16)
s=200
while True:
    F=ImageFont.truetype(f,s); bb=d.textbbox((0,0),tx,font=F,stroke_width=16)
    if bb[2]-bb[0]<960: break
    s-=4
L=Image.new("RGBA",(W,400),(0,0,0,0)); q=ImageDraw.Draw(L); q.text((W//2,200),tx,font=F,anchor="mm",fill=(255,222,50),stroke_width=16,stroke_fill=(20,16,12)); L=L.rotate(8.4,3); A.paste(L,(0,730),L)
z=ImageDraw.Draw(A)
for i,(x,y) in enumerate([] if len(sys.argv)>6 else [(255,1290),(170,1200),(65,1090)]): z.text((x,y),"Z",font=ImageFont.truetype(f,60+22*i),fill="white",stroke_width=8,stroke_fill=(20,16,12))
A.save(o,quality=93)
