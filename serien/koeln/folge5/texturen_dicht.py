# texturen_dicht.py : Schilder, Fenster und Kleinkram fuer die dichten Kulissen von "Die Badewanne" (nach umwelt/texturen_umwelt.py im Spielordner ausfuehren)
from PIL import Image,ImageDraw,ImageFont
import numpy as np,random
R=np.random.default_rng(5); F=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
def sv(im,n): x=np.asarray(im.convert("RGB")).astype(float); Image.fromarray(np.clip(x+R.normal(0,4,x.shape[:2]+(1,)),0,255).astype("uint8")).save("t/"+n+".png")
def schild(n,wh,zl,bg,rand=(30,26,22),b=5):
    im=Image.new("RGB",wh,bg); d=ImageDraw.Draw(im); d.rectangle((2,2,wh[0]-3,wh[1]-3),outline=rand,width=b); [d.text((x,y),t,font=F(s),fill=c,anchor="mm") for x,y,t,s,c in zl]; sv(im,n)
K=(28,24,22); Ro=(190,26,26); We=(250,248,240); Ge=(250,208,50); Bl=(28,70,150)
schild("x_saeule",(200,150),[(100,34,"SÄULE",38,Ro),(100,78,"NICHT",34,K),(100,118,"ANFASSEN!",28,K)],Ge)
schild("x_bad",(200,160),[(100,30,"SAMSTAG",28,Ro),(100,72,"Manfred",30,K),(100,106,"badet",30,K),(100,138,"20-21 Uhr",24,Bl)],We)
schild("x_warte",(300,120),[(150,38,"WARTEZEIT",40,We),(150,84,"4 Stunden",40,Ge)],(30,90,130),We)
schild("x_sitz",(300,90),[(150,45,"Bitte nicht stürzen",26,Ro)],We,Ro)
schild("x_hunger",(300,100),[(150,32,"KEHRWOCHE",34,K),(150,72,"immer die anderen",25,Ro)],We)
schild("x_chef",(240,160),[(120,34,"HEUTE",32,K),(120,78,"KEINE",40,Ro),(120,124,"TERMINE",38,Ro)],Ge)
schild("x_heimat",(260,120),[(130,38,"DAHEIM",36,Ro),(130,82,"ist's trocken",28,(60,100,60))],(244,236,214),(120,76,40),9)
schild("x_umzug",(200,120),[(100,40,"ALTE",32,K),(100,82,"DICHTUNGEN",25,K)],(190,150,100),(150,110,70),3)
schild("x_umzug2",(200,120),[(100,40,"KARNEVAL",30,Ro),(100,82,"1987",32,K)],(196,156,106),(150,110,70),3)
schild("x_knoch",(200,260),[(100,30,"DAS SIND",24,K),(100,60,"SIE",30,K),(100,232,"von innen",24,Ro)],We)
im=Image.open("t/x_knoch.png"); d=ImageDraw.Draw(im); d.ellipse((78,84,122,128),outline=K,width=4); [d.arc((62,130+i*14,138,150+i*14),180,360,fill=K,width=4) for i in range(4)]; d.line((100,128,100,206),fill=K,width=4); im.save("t/x_knoch.png")
def regal(n,rows,bg=(112,74,44)):   # volle Regalbretter
    r=random.Random(len(n)); im=Image.new("RGB",(256,256),(52,36,26)); d=ImageDraw.Draw(im); h=256//len(rows)
    for j,w in enumerate(rows):
        x=5; y=(j+1)*h-8
        while x<244:
            if w=="ordner": b=r.randint(18,26); c=r.choice([(40,90,60),(170,40,36),(50,70,120),(60,58,56),(214,180,60)]); d.rectangle((x,y-h+22,x+b-2,y),fill=c); d.rectangle((x+4,y-h+32,x+b-7,y-h+52),fill=We); d.ellipse((x+b//2-4,y-16,x+b//2+4,y-8),fill=(20,20,20))
            elif w=="glas": b=r.randint(22,28); c=r.choice([(190,60,40),(214,150,50),(90,130,60),(120,40,70)]); d.rectangle((x,y-h*.55,x+b-4,y),fill=c); d.rectangle((x+3,y-h*.36,x+b-7,y-h*.16),fill=We); d.rectangle((x-1,y-h*.55-6,x+b-3,y-h*.55),fill=(200,200,196))
            elif w=="buch": b=r.randint(8,18); q=r.randint(0,18); c=r.choice([(140,50,40),(60,80,110),(80,110,70),(190,160,110),(90,60,90)]); d.rectangle((x,y-h+18+q,x+b-1,y),fill=c); d.line((x+2,y-h+30+q,x+b-4,y-h+30+q),fill=Ge)
            else: b=r.randint(14,24); c=r.choice([(240,240,236),(90,160,190),(200,90,70),(150,100,50)]); d.rectangle((x+2,y-h*.5,x+b-4,y),fill=c); d.rectangle((x+b//2-4,y-h*.62,x+b//2+3,y-h*.5),fill=We); d.rectangle((x+4,y-h*.32,x+b-6,y-h*.16),fill=We)
            x+=b
        d.rectangle((0,y,256,y+8),fill=bg)
    d.rectangle((0,0,255,255),outline=bg,width=6); sv(im,n)
regal("x_ordner",["ordner"]*3); regal("x_glaeser",["glas"]*4,(140,110,80)); regal("x_buecher",["buch"]*3); regal("x_medi",["medi"]*4,(214,218,220))
# Fenster mit Strasse dahinter
q=Image.open("t/d_haus1.png").crop((0,0,256,232)).resize((128,116)); q2=Image.open("t/d_haus3.png").crop((0,0,256,232)).resize((128,116)); im=Image.new("RGB",(256,256),(150,172,200)); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+70,y+18),fill=(214,220,230)) for x,y in((20,24),(130,46),(190,16))]
for x,h in((0,40),(128,60)): d.polygon([(x,150-h//4),(x+64,90-h//4),(x+128,150-h//4)],fill=(140,66,48)); im.paste(q if x else q2,(x,150-h//4))
d.rectangle((0,0,255,255),outline=(244,240,232),width=14); d.rectangle((122,0,134,256),fill=(244,240,232)); d.rectangle((0,92,256,102),fill=(244,240,232)); sv(im,"x_fenster")
for n in(1,2,3,4): Image.open(f"t/d_haus{n}.png").crop((0,10,256,104)).resize((256,128),0).save(f"t/x_hausO{n}.png")
# Hochzeitsbild, Ahnenbild
im=Image.new("RGB",(128,128),(190,206,196)); d=ImageDraw.Draw(im); d.rectangle((22,58,60,128),fill=(30,30,36)); d.ellipse((28,26,54,58),fill=(230,184,156)); d.rectangle((28,24,54,34),fill=(236,120,160)); d.rectangle((30,46,52,50),fill=(110,70,44)); d.polygon([(64,128),(74,58),(98,58),(112,128)],fill=We); d.ellipse((72,28,98,60),fill=(236,194,170)); d.ellipse((68,20,102,42),fill=(226,200,130)); d.rectangle((0,0,127,127),outline=(176,130,50),width=9); sv(im,"x_hochzeit")
im=Image.new("RGB",(128,160),(84,66,48)); d=ImageDraw.Draw(im); d.rectangle((26,92,102,160),fill=(40,38,40)); d.ellipse((40,34,88,98),fill=(214,170,140)); d.rectangle((34,70,94,80),fill=(210,206,200)); [d.ellipse((x,54,x+7,62),fill=K) for x in(50,71)]; d.rectangle((36,28,92,42),fill=(60,46,34)); d.rectangle((0,0,127,159),outline=(190,146,60),width=10); sv(im,"x_opa")
# Teppich, Fernseherbild, Erde mit Fundstuecken
im=Image.new("RGB",(128,96),(130,34,34)); d=ImageDraw.Draw(im); [d.rectangle((i*6,i*6,127-i*6,95-i*6),outline=c,width=3) for i,c in enumerate([(214,176,90),(40,50,90),(214,176,90),(160,60,40)])]; d.ellipse((46,32,82,64),fill=(214,176,90)); sv(im,"x_teppich")
for k in(0,1): im=Image.new("RGB",(64,48),[(70,120,190),(90,150,110)][k]); d=ImageDraw.Draw(im); d.ellipse((20+6*k,12,38+6*k,32),fill=(232,186,156)); d.rectangle((14+6*k,32,44+6*k,48),fill=(160,40,50)); d.rectangle((4,38,26,44),fill=We); sv(im,f"x_tv{k}")
x=np.zeros((256,256,3))+np.array((112,82,58))+R.normal(0,12,(256,256,1)); im=Image.fromarray(np.clip(x,0,255).astype("uint8")); d=ImageDraw.Draw(im); r=random.Random(3)
for _ in range(60): a,b=r.randint(0,250),r.randint(0,250); c=r.choice([(150,138,120),(86,62,44),(132,100,70),(172,160,140)]); d.ellipse((a,b,a+r.randint(5,18),b+r.randint(4,12)),fill=c)
im.save("t/x_erde.png"); print("ok")
