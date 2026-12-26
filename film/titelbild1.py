# titelbild1.py BILD.png TEXT OUT FONT [Y] : Titelbild 1080x1920 aus einer Szene, Text schraeg darueber
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
a,tx,o,f=sys.argv[1:5]; Y=int(sys.argv[5]) if len(sys.argv)>5 else 1400
A=ImageEnhance.Color(ImageEnhance.Contrast(Image.open(a).convert("RGB")).enhance(1.1)).enhance(1.15)
L=Image.new("RGBA",(1080,600),(0,0,0,0)); q=ImageDraw.Draw(L); s=220
while q.multiline_textbbox((0,0),tx,font=ImageFont.truetype(f,s),stroke_width=16)[2]>940: s-=4
q.multiline_text((540,300),tx,font=ImageFont.truetype(f,s),anchor="mm",align="center",spacing=10,fill=(255,222,50),stroke_width=16,stroke_fill=(20,16,12)); L=L.rotate(6,3); A.paste(L,(0,Y-300),L); A.save(o,quality=93)
