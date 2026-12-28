# titelbild.py BILD AUS.jpg ZEILE1 ZEILE2 UNTEN : Titelbild 1080x1920, Schrift liegt im Bereich, den die TikTok-Profilansicht zeigt
import sys
from PIL import Image,ImageDraw,ImageFont
b,o,z1,z2,u=sys.argv[1:6]; im=Image.open(b).convert("RGB").resize((1080,1920),1); d=ImageDraw.Draw(im)
def f(t,w,mx): 
    z=mx
    while d.textlength(t,font=ImageFont.truetype(F,z))>w: z-=2
    return ImageFont.truetype(F,z)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for t,y,c in((z1,345,(255,255,255)),(z2,525,(255,214,40))): d.text((540,y),t,font=f(t,900,230),fill=c,stroke_width=16,stroke_fill=(20,14,14),anchor="mm")
g=f(u,760,64); w=d.textlength(u,font=g); d.rounded_rectangle((540-w/2-40,1395,540+w/2+40,1505),20,fill=(28,84,54),outline=(244,212,60),width=7); d.text((540,1450),u,font=g,fill=(244,212,60),anchor="mm")
im.save(o,quality=92)
