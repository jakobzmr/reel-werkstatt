# logo.py : Firmenlogo Puetz & Sohn. logo() = Wappen mit Rohr-P (RGBA, 1000x1160), schriftzug() = Wappen plus Schrift
import sys
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi
GR=(24,82,52); GO=(250,190,40); RO=(206,28,32); CR=(250,248,240); BL=(24,96,190); KU=(206,118,62); KUH=(240,170,112); KUD=(140,72,36)
F=lambda z,i=0:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
def schild(w,h,r,o=(0,0)):
    l,t,R_=r+o[0],r+o[1],w-r+o[0]; m=h*.52+o[1]; a_=(R_-l)/2; c=(l+R_)/2; B=h-r+o[1]-m
    return [(l,t),(R_,t),(R_,m)]+[(c+a_*cos(a/50*pi/2)**.8,m+B*sin(a/50*pi/2)) for a in range(51)]+[(c-a_*cos(a/50*pi/2)**.8,m+B*sin(a/50*pi/2)) for a in range(50,-1,-1)]
def krone(d,x,y,s):
    d.polygon([(x+a*s,y+b*s) for a,b in((-1,.55),(-1.15,-.35),(-.55,.1),(0,-.65),(.55,.1),(1.15,-.35),(1,.55))],fill=GO); d.rounded_rectangle((x-s,y+.42*s,x+s,y+.78*s),s*.1,fill=GO); [d.ellipse((x+a*s-.17*s,y+b*s-.17*s,x+a*s+.17*s,y+b*s+.17*s),fill=GO) for a,b in((-1.15,-.42),(0,-.74),(1.15,-.42))]
def logo():
    N=(2000,2320); im=Image.new("RGBA",N,(0,0,0,0)); d=ImageDraw.Draw(im); d.polygon(schild(*N,10),fill=GR); d.polygon(schild(*N,62),fill=GO); m=Image.new("L",N,0); ImageDraw.Draw(m).polygon(schild(*N,104),fill=255)
    f=Image.new("RGB",N,CR); e=ImageDraw.Draw(f); e.rectangle((0,0,2000,640),fill=RO); e.rectangle((0,640,2000,682),fill=GO); [krone(e,x,390,170) for x in(470,1000,1530)]
    def rohr(c,w,dx=0):   # P aus einem Stueck Kupferrohr
        x0,y0,x1=720+dx,860+dx,1380+dx; r=250; e.line([(x0,y0),(x0,1900+dx)],fill=c,width=w); e.line([(x0,y0),(x1-r,y0)],fill=c,width=w); e.line([(x0,y0+2*r),(x1-r,y0+2*r)],fill=c,width=w); h=w/2; e.arc((x1-2*r-h,y0-h,x1+h,y0+2*r+h),-90,90,fill=c,width=w); e.ellipse((x0-h,y0-h,x0+h,y0+h),fill=c)
    rohr(KUD,220); rohr(KU,176); rohr(KUH,40,-44)
    def muffe(x,y,w,h): e.rounded_rectangle((x-w/2-14,y-h/2-14,x+w/2+14,y+h/2+14),30,fill=KUD); e.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),22,fill=GO)
    muffe(720,1110,250,90); muffe(720,1620,250,90); muffe(980,860,90,250); muffe(980,1360,90,250); muffe(720,1880,290,80)
    def tr(x,y,s): e.polygon([(x,y-s*1.25),(x-s*.66,y+s*.05),(x+s*.66,y+s*.05)],fill=BL); e.ellipse((x-s*.72,y-s*.45,x+s*.72,y+s),fill=BL); e.ellipse((x-s*.42,y-.02*s,x-s*.10,y+s*.45),fill=(150,196,240))
    tr(1290,1660,140); tr(1050,1890,82); im.paste(f,(0,0),m); return im.resize((1000,1160),1)
def schriftzug(w=1600,h=560,unter="HEIZUNG · SANITÄR · KÖLN"):
    im=Image.new("RGBA",(w,h),(0,0,0,0)); l=logo(); q=h/l.height; l=l.resize((int(l.width*q),h),1); im.alpha_composite(l,(0,0)); d=ImageDraw.Draw(im); x=l.width+46; b=w-x-10
    z=300
    while d.textlength("PÜTZ",font=F(z))>b*.80: z-=4
    d.text((x-6,-6),"PÜTZ",font=F(z),fill=GR); y=z*1.07; d.text((x,y),"& SOHN",font=F(int(z*.40)),fill=RO); z2=int(z*.40); X2=x+d.textlength("& SOHN",font=F(z2))+26; d.rounded_rectangle((X2,y+z2*.55,w-10,y+z2*.68),6,fill=GO)
    u=90
    while d.textlength(unter,font=F(u))>b: u-=1
    d.text((x,h-u*1.35),unter,font=F(u),fill=(50,54,52)); return im
if __name__=="__main__":
    bg=Image.new("RGB",(1760,720),(255,255,255)); s=schriftzug(); bg.paste(s,(80,80),s); bg.save(sys.argv[1]+"/logo_schriftzug.png"); logo().save(sys.argv[1]+"/logo_wappen.png"); print("ok")
