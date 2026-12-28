# malt Hintergruende und Stoffe fuer "Haben wir immer so gemacht!"
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random
R=np.random.default_rng(8); r=random.Random(8); N=640; H0=501   # H0 = Bodenlinie
def rau(im,a): x=np.asarray(im.convert("RGB")).astype(float); return Image.fromarray(np.clip(x+R.normal(0,a,x.shape[:2]+(1,)),0,255).astype("uint8"))
def himmel(a,b):
    y=np.linspace(0,1,N)[:,None,None]*1.15; y=np.clip(y,0,1); return Image.fromarray((np.array(a)*(1-y)+np.array(b)*y).repeat(N,1).astype("uint8"))
def wolke(d,x,y,s,c=(255,255,255)):
    for dx,dy,q in((0,0,1),(-.9,.25,.7),(.9,.2,.75),(.35,-.3,.8),(1.6,.35,.45)): d.ellipse((x+dx*s-q*s,y+dy*s-q*s*.55,x+dx*s+q*s,y+dy*s+q*s*.55),fill=c)
def huegel(d,y,amp,c,f=2,ph=0):
    p=[(x,y+amp*np.sin(x/N*6.28*f+ph)+amp*.4*np.sin(x/N*6.28*f*2.7+ph*2)) for x in range(0,N+8,8)]; d.polygon([(0,N)]+p+[(N,N)],fill=c); return p
F=lambda s:ImageFont.truetype("px8.ttf",s)
def baum(d,x,y,s,c=(60,120,60)): d.rectangle((x-s*.1,y-s*.5,x+s*.1,y),fill=(100,70,44)); [d.ellipse((x+a*s-s*.45,y-s*(.9+b)-s*.4,x+a*s+s*.45,y-s*(.9+b)+s*.4),fill=tuple(int(v*q) for v in c)) for a,b,q in((-.3,0,.9),(.3,0,.95),(0,.4,1.1))]
# heute
im=himmel((84,160,232),(196,226,244)); d=ImageDraw.Draw(im); [wolke(d,x,y,s) for x,y,s in((190,150,30),(420,120,36),(330,210,20))]
huegel(d,440,8,(120,170,96)); [baum(d,x,470+r.randint(-6,8),r.randint(26,40)) for x in range(20,640,46)]
for x,w,h,c,rc in((170,96,86,(236,220,190),(178,70,56)),(290,84,70,(214,196,170),(120,70,60)),(392,100,96,(240,232,214),(160,62,50))):
    d.rectangle((x,H0-h,x+w,N),fill=c); d.polygon([(x-8,H0-h),(x+w/2,H0-h-42),(x+w+8,H0-h)],fill=rc); [d.line((x-8+i*8,H0-h-1,x+w/2,H0-h-42),fill=tuple(int(v*.85) for v in rc)) for i in range(0,int(w/8)+2,2)]
    for i in(0,1): d.rectangle((x+14+i*(w-46),H0-h+18,x+34+i*(w-46),H0-h+44),fill=(110,160,200),outline=(255,255,255),width=3); d.line((x+24+i*(w-46),H0-h+18,x+24+i*(w-46),H0-h+44),fill=(255,255,255),width=2)
    d.rectangle((x+w/2-9,H0-40,x+w/2+9,N),fill=(110,66,40))
d.line((455,520,455,190),fill=(240,180,40),width=6); d.line((370,196,560,196),fill=(240,180,40),width=5); [d.line((370+i*12,196,376+i*12,186),fill=(240,180,40),width=2) for i in range(16)]; d.line((385,196,385,260),fill=(50,50,50),width=2); d.rectangle((376,260,394,272),fill=(180,90,60))
rau(im,3).save("t/b_heute.png")
# steinzeit
im=himmel((240,150,84),(252,220,150)); d=ImageDraw.Draw(im); d.ellipse((410,150,470,210),fill=(255,240,180)); [wolke(d,x,y,s,(250,200,150)) for x,y,s in((200,140,26),(350,120,22))]
d.polygon([(190,H0),(290,250),(330,250),(430,H0)],fill=(120,80,76)); d.polygon([(284,262),(290,250),(330,250),(340,268),(326,300),(314,272),(302,310),(296,274)],fill=(240,90,40)); [wolke(d,310+i*7,232-i*26,14+i*6,(150,130,130)) for i in range(5)]
huegel(d,440,14,(150,120,80),1.5); huegel(d,470,10,(118,130,70),2,1)
def mammut(x,y,s,c=(110,70,46)):
    d.ellipse((x-s,y-s*.75,x+s,y+s*.35),fill=c); d.ellipse((x-s*1.45,y-s*.95,x-s*.55,y-.05*s),fill=c); [d.rectangle((x+k*s-s*.14,y,x+k*s+s*.14,y+s*.85),fill=tuple(int(v*.85) for v in c)) for k in(-.7,-.3,.35,.75)]
    d.line([(x-s*1.3,y-s*.4),(x-s*1.5,y+s*.1),(x-s*1.4,y+s*.6)],fill=c,width=int(s*.24)); d.arc((x-s*1.95,y-s*.5,x-s*1.0,y+s*.4),20,150,fill=(250,240,214),width=max(3,int(s*.12))); d.ellipse((x-s*1.2,y-s*.62,x-s*1.1,y-s*.5),fill=(20,16,14))
mammut(420,452,38); mammut(205,464,24)
for x in(165,465,490): d.line((x,H0,x+4,410),fill=(110,76,44),width=6); [d.line((x+4,410,x+4+a,410+b),fill=(80,130,60),width=6) for a,b in((-34,4),(34,6),(-24,-18),(26,-16),(0,-30))]
rau(im,4).save("t/b_stein.png")
# stonehenge
im=himmel((140,166,190),(222,226,214)); d=ImageDraw.Draw(im); [wolke(d,x,y,s,(236,238,236)) for x,y,s in((180,130,40),(330,170,34),(460,120,44),(250,220,22))]
huegel(d,420,12,(134,164,110),1.3); huegel(d,455,9,(110,150,84),2,2); huegel(d,480,5,(94,140,70),3,1)
for x,y in((170,462),(200,474),(440,466),(470,480),(415,482)): d.ellipse((x-11,y-8,x+11,y+7),fill=(246,244,236)); d.ellipse((x-16,y-7,x-8,y+1),fill=(50,46,44)); [d.line((x+k,y+5,x+k,y+13),fill=(50,46,44),width=2) for k in(-5,5)]
rau(im,3).save("t/b_henge.png")
# aegypten
im=himmel((86,170,226),(250,226,170)); d=ImageDraw.Draw(im); d.ellipse((190,120,250,180),fill=(255,246,190))
for x,h in((200,150),(450,120)): d.polygon([(x-h,H0),(x,H0-h),(x+h,H0)],fill=(222,180,104)); d.polygon([(x,H0-h),(x+h,H0),(x+h*.2,H0)],fill=(184,140,76)); [d.line((x-h*i/9,H0-h+h*i/9,x+h*i/9,H0-h+h*i/9),fill=(170,128,70)) for i in range(1,9)]
huegel(d,484,8,(236,200,126),2)
for i in range(4): x=392+i*30; d.ellipse((x-9,468,x+9,482),fill=(160,110,64)); d.ellipse((x-3,462,x+5,472),fill=(160,110,64)); d.line((x-9,474,x-14,460),fill=(160,110,64),width=4); [d.line((x+k,480,x+k,494),fill=(140,94,54),width=2) for k in(-6,5)]
for x in(168,480): d.line((x,H0,x+6,400),fill=(130,90,50),width=7); [d.line((x+6,400,x+6+a,400+b),fill=(50,130,60),width=7) for a,b in((-38,8),(38,10),(-26,-20),(28,-18),(0,-32))]
rau(im,4).save("t/b_aegypt.png")
# pisa
im=himmel((92,164,226),(250,232,196)); d=ImageDraw.Draw(im); [wolke(d,x,y,s) for x,y,s in((210,150,28),(450,130,30))]
huegel(d,430,14,(150,176,110),1.6); huegel(d,462,8,(120,156,84),2.4,1); [d.ellipse((x-7,H0-r.randint(70,110),x+7,H0),fill=(40,92,54)) for x in range(150,500,34) if not 270<x<380]
for x,w,h in((158,70,64),(420,86,74)): d.rectangle((x,H0-h,x+w,N),fill=(232,190,140)); d.polygon([(x-6,H0-h),(x+w/2,H0-h-22),(x+w+6,H0-h)],fill=(196,96,60)); [d.rectangle((x+10+i*24,H0-h+16,x+22+i*24,H0-h+38),fill=(90,110,80)) for i in range(int(w//24))]
rau(im,3).save("t/b_pisa.png")
# mauer
im=himmel((150,190,220),(250,220,200)); d=ImageDraw.Draw(im); d.ellipse((400,140,450,190),fill=(250,120,90)); [wolke(d,x,y,s,(255,244,236)) for x,y,s in((200,170,26),(320,130,30))]
def mauer(p,s):
    for i in range(0,len(p)-1):
        (x,y),(x2,y2)=p[i],p[i+1]; d.polygon([(x,y-s),(x2,y2-s),(x2,y2+s*.3),(x,y+s*.3)],fill=(176,164,144)); 
        if i%2==0: d.rectangle((x,y-s*1.35,x+5,y-s),fill=(150,138,120))
    for i in range(6,len(p),18): x,y=p[i]; d.rectangle((x-s*.7,y-s*2.2,x+s*.7,y+s*.3),fill=(190,178,156)); d.rectangle((x-s*.95,y-s*2.5,x+s*.95,y-s*2.1),fill=(150,138,120)); d.rectangle((x-3,y-s*1.6,x+3,y-s*1.0),fill=(60,54,48))
mauer(huegel(d,350,26,(156,176,170),1.2),8); mauer(huegel(d,410,24,(128,160,120),1.6,1.6),13); mauer(huegel(d,466,16,(104,146,88),1.1,3),20)
rau(im,3).save("t/b_mauer.png")
# mond
im=Image.new("RGB",(N,N),(10,10,24)); d=ImageDraw.Draw(im)
for i in range(420): x,y=r.randint(0,N),r.randint(0,N); c=r.randint(130,255); q=r.choice((0,0,1)); d.rectangle((x,y,x+q,y+q),fill=(c,c,min(255,c+10)))
d.ellipse((370,130,480,240),fill=(50,110,210)); [d.ellipse(b,fill=(80,170,90)) for b in((384,150,424,190),(420,190,462,226),(440,146,470,170))]; [d.ellipse(b,fill=(240,246,255)) for b in((380,184,430,196),(430,160,474,170),(400,132,450,144))]
huegel(d,470,14,(120,120,128),1.5); huegel(d,488,7,(150,150,156),3,1); [d.ellipse((x,y,x+w,y+w*.3),fill=(104,104,112)) for x,y,w in((180,484,50),(300,478,34),(420,486,60))]
rau(im,3).save("t/b_mond.png")
# zukunft
im=himmel((60,40,120),(250,150,170)); d=ImageDraw.Draw(im)
for i in range(16): x=100+i*29; h=r.randint(90,290); w=r.randint(18,28); c=r.choice([(70,80,150),(90,70,150),(60,110,160)]); d.rectangle((x,H0-h,x+w,N),fill=c); d.ellipse((x,H0-h-w/2,x+w,H0-h+w/2),fill=c); [d.rectangle((x+4+a*8,y,x+7+a*8,y+3),fill=r.choice([(255,230,120),(120,240,250),c])) for y in range(int(H0-h+8),H0,9) for a in range(2)]
for x,y in((190,170),(320,130),(440,190),(270,220)): d.ellipse((x-16,y-4,x+16,y+5),fill=(220,226,240)); d.ellipse((x-7,y-10,x+7,y+1),fill=(120,230,250)); d.line((x+17,y,x+44,y),fill=(255,200,120),width=2)
d.line((120,300,520,250),fill=(130,240,250),width=4); d.line((120,306,520,256),fill=(90,120,200),width=3)
rau(im,3).save("t/b_zukunft.png")
# Boeden und Stoffe
def boden(n,c,f=260,s=128,a=8):
    q=Image.new("RGB",(s,s),c); d=ImageDraw.Draw(q)
    for i in range(f): x,y=r.randint(0,s),r.randint(0,s); k=r.randint(-24,24); w=r.randint(1,4); d.ellipse((x,y,x+w,y+w*.7),fill=tuple(max(0,min(255,v+k)) for v in c))
    rau(q,a).save(f"t/{n}.png")
boden("g_erde",(150,110,70)); boden("g_wueste",(232,196,122),160); boden("g_mond",(158,158,164),320); boden("stein",(150,146,138),200,64); boden("steind",(112,106,98),200,64); boden("marmor",(236,230,216),60,64,4); boden("quader",(214,172,100),120,64)
q=Image.new("RGB",(128,128),(96,146,70)); d=ImageDraw.Draw(q)
for i in range(900): x,y=r.randint(0,128),r.randint(0,128); k=r.randint(-26,30); d.line((x,y,x+r.randint(-2,2),y-5),fill=(96+k,146+k,70+k//2)); 
for i in range(9): x,y=r.randint(4,124),r.randint(4,124); d.ellipse((x-2,y-2,x+2,y+2),fill=(250,240,200))
rau(q,4).save("t/g_gras.png")
q=Image.new("RGB",(128,128),(150,140,128)); d=ImageDraw.Draw(q)
for y in range(0,128,16):
    for x in range(-8,128,16): k=r.randint(-18,18); X=x+(8 if y//16%2 else 0); d.rounded_rectangle((X+1,y+1,X+14,y+14),4,fill=(176+k,166+k,152+k))
rau(q,5).save("t/g_pflaster.png")
q=Image.new("RGB",(128,128),(60,66,96)); d=ImageDraw.Draw(q); [d.line((i,0,i,128),fill=(120,230,250)) or d.line((0,i,128,i),fill=(120,230,250)) for i in range(0,128,32)]; rau(q,3).save("t/g_neon.png")
q=Image.new("RGB",(96,96),(214,160,84)); d=ImageDraw.Draw(q)
for i in range(34): x,y=r.randint(0,96),r.randint(0,96); w=r.randint(6,12); d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=(84,50,28)); d.ellipse((x-w/5,y-w/5,x+w/5,y+w/5),fill=(190,130,64))
rau(q,9).save("t/fell.png")
q=Image.new("RGB",(64,64),(250,200,60)); d=ImageDraw.Draw(q); [d.rectangle((0,y,64,y+7),fill=(36,70,160)) for y in range(0,64,16)]; rau(q,4).save("t/nemes.png")
def schild(n,t,w,h,bg,fg,s):
    q=Image.new("RGB",(w,h),bg); d=ImageDraw.Draw(q); d.rectangle((2,2,w-3,h-3),outline=fg,width=3); d.multiline_text((w/2,h/2),t,font=F(s),fill=fg,anchor="mm",align="center"); q.save(f"t/{n}.png")
schild("s_krause","KRAUSE\nBAU",200,130,(255,214,40),(30,26,22),44); schild("s_tempel","TEMPEL\nUM 2026",200,120,(40,50,90),(150,240,250),40); schild("s_seit","SEIT\nIMMER",150,110,(236,222,190),(90,56,30),40); schild("s_kfunk","K",40,40,(255,255,255),(200,40,40),34)
for n,c in(("leder",(120,74,40)),("chrom",(206,214,226)),("samt",(150,30,50)),("lila",(130,70,170)),("haut",(224,170,140))): boden(n,c,20,32,5)
q=Image.new("RGB",(24,96),(246,206,50)); d=ImageDraw.Draw(q); [d.line((0,y,10 if y%16 else 18,y),fill=(30,26,20),width=1) for y in range(0,96,4)]; q.save("t/zoll.png")
ns=["b_heute","b_stein","b_henge","b_aegypt","b_pisa","b_mauer","b_mond","b_zukunft"]; o=Image.new("RGB",(1600,800)); [o.paste(Image.open(f"t/{n}.png").resize((400,400)),(i%4*400,i//4*400)) for i,n in enumerate(ns)]; o.save("../m/w9/kul.png")
