# cap.py in.png out.png "pov" "untertitel"
import sys
from PIL import Image,ImageDraw,ImageFont
i,o,p,c=sys.argv[1:]; im=Image.open(i).convert("RGB"); d=ImageDraw.Draw(im); W,H=im.size
def t(s,y,z):
    f=ImageFont.truetype("px.ttf",z); f.set_variation_by_axes([700]); d.multiline_text((W/2,y),s.replace("|","\n"),font=f,fill=(255,255,255),stroke_width=max(3,z//9),stroke_fill=(0,0,0),anchor="mm",align="center",spacing=6)
if p: t(p,H*.115,int(W*.062))
if c: t(c,H*.69,int(W*.072))
im.save(o)
