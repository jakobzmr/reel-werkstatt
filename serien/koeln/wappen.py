# wappen.py BILD.png : legt ein eigenes Klempner-Wappen (3 Kronen, 11 Wassertropfen) hinter das freigestellte Bild
import sys; from PIL import Image,ImageDraw
from math import sin,cos,pi
N=2000; G=(250,190,40); im=Image.new("RGB",(N,N),(28,84,54)); d=ImageDraw.Draw(im)
def schild(r):   # oben gerade, unten rund zulaufend
    l,t=130+r,60+r; p=[(l,t),(N-l,t),(N-l,1050)]; p+=[(N/2+(N/2-l)*cos(a/40*pi/2)**.8,1050+(880-r)*sin(a/40*pi/2)) for a in range(41)]
    return p+[(N-x,y) for x,y in p[::-1][:-2]]+[(l,t)]
d.polygon(schild(0),fill=G); m=Image.new("L",(N,N),0); ImageDraw.Draw(m).polygon(schild(34),fill=255)
f=Image.new("RGB",(N,N),(250,248,240)); e=ImageDraw.Draw(f); e.rectangle((0,0,N,790),fill=(206,28,32)); e.rectangle((0,790,N,815),fill=G)
def krone(x,y,s):
    P=[(-1,.55),(-1.15,-.35),(-.55,.1),(0,-.65),(.55,.1),(1.15,-.35),(1,.55)]; e.polygon([(x+a*s,y+b*s) for a,b in P],fill=G); e.rounded_rectangle((x-s,y+.42*s,x+s,y+.78*s),s*.1,fill=G)
    for a,b in((-1.15,-.42),(0,-.74),(1.15,-.42)): e.ellipse((x+a*s-.16*s,y+b*s-.16*s,x+a*s+.16*s,y+b*s+.16*s),fill=G)
    for a in(-.6,0,.6): e.ellipse((x+a*s-.09*s,y+.51*s,x+a*s+.09*s,y+.69*s),fill=(206,28,32))
def tropfen(x,y,s):
    e.ellipse((x-s*.62,y-s*.1,x+s*.62,y+s*1.14),fill=(24,96,190)); e.polygon([(x,y-s*1.05),(x-s*.56,y+s*.27),(x+s*.56,y+s*.27)],fill=(24,96,190))
krone(480,500,150); krone(1000,250,150); krone(1520,500,150)
for y,xs in((960,(290,645,1355,1710)),(1230,(290,645,1355,1710)),(1500,(450,1000,1550))):
    for x in xs: tropfen(x,y,82)
im.paste(f,(0,0),m); v=Image.open(sys.argv[1]).convert("RGBA"); h=im.resize(v.size,1).convert("RGBA"); h.alpha_composite(v); h.convert("RGB").save(sys.argv[1])
