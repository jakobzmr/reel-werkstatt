# Detail-Texturen fuer die neue, dichtere Umgebung (Strasse, Transporter, Rohbau innen)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random
R=np.random.default_rng(14); r=random.Random(14)
F=lambda s:ImageFont.truetype("px8.ttf",s)
K=(30,24,20); Ro=(196,26,26); W_=(246,246,242); Bl=(24,60,150); Ge=(255,206,30)
def wolk(h,w,f,a):   # weiche Flecken
    q=R.normal(0,1,(max(2,h//f),max(2,w//f))); i=Image.fromarray(((q-q.min())/(q.max()-q.min())*255).astype("uint8")).resize((w,h),3); return (np.asarray(i).astype(float)/255-.5)[...,None]*a
def grund(c,h=256,w=256,g=8,fl=((40,40),(12,18))):
    x=np.zeros((h,w,3))+c+R.normal(0,g,(h,w,1))
    for f,a in fl: x+=wolk(h,w,f,a)
    return Image.fromarray(np.clip(x,0,255).astype("uint8"))
def sp(im,n): im.save("t/"+n+".png")
def riss(d,x,y,n,c,w=1):
    a=r.uniform(0,6.3)
    for _ in range(n): a+=r.uniform(-.8,.8); x2,y2=x+9*np.cos(a),y+9*np.sin(a); d.line((x,y,x2,y2),fill=c,width=w); x,y=x2,y2
# Asphalt mit Flicken, Rissen, Oelfleck
im=grund((92,94,100),g=11); d=ImageDraw.Draw(im); d.rectangle((150,30,226,96),fill=(70,71,76)); d.rectangle((150,30,226,96),outline=(54,55,60),width=3); d.ellipse((30,160,92,200),fill=(60,58,66)); d.ellipse((42,168,78,190),fill=(74,66,86))
for _ in range(7): riss(d,r.randint(0,255),r.randint(0,255),16,(50,51,56),2)
sp(im,"d_asphalt")
# Gehwegplatten
im=grund((158,154,146),g=9); d=ImageDraw.Draw(im)
for a in range(4):
    for b in range(4):
        x,y=a*64,b*64; c=r.randint(-14,14); d.rectangle((x+2,y+2,x+61,y+61),outline=(112,108,102),width=3)
        if r.random()<.4: d.ellipse((x+r.randint(5,40),y+r.randint(5,40),x+r.randint(42,58),y+r.randint(42,58)),fill=(140+c,136+c,128+c))
        if r.random()<.35: riss(d,x+10,y+10,7,(104,100,94))
        if r.random()<.5: d.line((x,y+r.randint(0,40),x,y+r.randint(42,62)),fill=(86,116,58),width=4)
sp(im,"d_gehweg")
# Matsch/Baugrund mit Reifenspuren
im=grund((132,104,74),g=12,fl=((50,52),(16,30))); d=ImageDraw.Draw(im)
for x0 in(50,160):
    for y in range(0,256,12): d.polygon([(x0,y),(x0+16,y+5),(x0+32,y),(x0+32,y+5),(x0+16,y+10),(x0,y+5)],fill=(92,70,48))
for _ in range(40): x,y=r.randint(0,250),r.randint(0,250); d.ellipse((x,y,x+r.randint(3,9),y+r.randint(3,7)),fill=r.choice([(160,150,136),(108,84,60),(176,166,150)]))
sp(im,"d_matsch")
# Ziegel, gemauert, mit Moertelbatzen und Ausbluehungen
im=grund((186,178,166),g=10); d=ImageDraw.Draw(im)
for j in range(12):
    for i in range(-1,6):
        x=i*48+(24 if j%2 else 0); y=j*21.34; b=r.randint(-22,22); d.rectangle((x+2,y+2,x+45,y+18),fill=(184+b,92+b//2,62+b//2)); d.line((x+2,y+3,x+45,y+3),fill=(212+b,122+b//2,88+b//2)); d.line((x+2,y+18,x+45,y+18),fill=(138+b,62+b//2,44))
        if r.random()<.05: d.ellipse((x+12,y+6,x+28,y+17),fill=(206,200,190))
        if r.random()<.10: d.rectangle((x+26,y+2,x+45,y+18),fill=(104,54,44))
im=Image.fromarray(np.clip(np.asarray(im)+R.normal(0,7,(256,256,1))+wolk(256,256,64,40),0,255).astype("uint8")); sp(im,"d_ziegel")
# Putz mit Laeufern, Flecken, Bleistiftstrichen
im=grund((198,192,180),g=6,fl=((70,40),(20,20))); d=ImageDraw.Draw(im)
for _ in range(12): x=r.randint(0,250); y=r.randint(0,120); d.line((x,y,x+r.randint(-2,2),y+r.randint(30,120)),fill=(172,164,150),width=r.randint(2,5))
for _ in range(4): riss(d,r.randint(0,255),r.randint(0,255),14,(140,132,120))
d.polygon([(150,160),(190,150),(214,178),(206,214),(160,220),(142,190)],fill=(184,96,66)); [d.line((144,y,212,y),fill=(206,200,190),width=2) for y in(172,188,204)]
sp(im,"d_putz")
# Beton mit Schalungsabdruck
im=grund((150,150,148),g=7,fl=((50,34),(14,16))); d=ImageDraw.Draw(im); [d.line((0,y,256,y),fill=(122,122,120),width=3) for y in(64,128,192)]; [d.ellipse((x-4,y-4,x+4,y+4),fill=(92,92,92)) for x in(40,128,216) for y in(32,96,160,224)]; [d.line((x,32,x+r.randint(-3,3),32+r.randint(40,120)),fill=(170,110,70),width=3) for x in(40,216)]; sp(im,"d_beton")
# Hausfassaden 256x256 (Erdgeschoss unten)
def haus(n,c,tuer,rah=(244,240,232),la=None):
    im=grund(c,g=5,fl=((60,22),)); d=ImageDraw.Draw(im); d.rectangle((0,232,256,256),fill=(112,106,100)); d.line((0,232,256,232),fill=(80,76,72),width=2)
    for y in(34,138):
        for x in(24,104,184):
            if y>100 and x==104: d.rectangle((x+2,y-2,x+50,232),fill=rah); d.rectangle((x+7,y+4,x+45,232),fill=tuer); d.rectangle((x+14,y+12,x+38,y+40),fill=(70,92,110)); d.ellipse((x+38,y+52,x+43,y+57),fill=Ge); d.rectangle((x+54,y+22,x+62,y+32),fill=(250,240,180)); d.rectangle((x-10,226,x+62,236),fill=(150,146,140)); continue
            if la: d.rectangle((x-12,y,x-2,y+60),fill=la); d.rectangle((x+50,y,x+60,y+60),fill=la); [d.line((x-11,q,x-3,q),fill=K) for q in range(y+5,y+58,6)]; [d.line((x+51,q,x+59,q),fill=K) for q in range(y+5,y+58,6)]
            an=r.random()<.35; d.rectangle((x-2,y-2,x+50,y+62),fill=rah); d.rectangle((x+3,y+3,x+45,y+57),fill=(255,214,130) if an else (66,84,104)); 
            if not an: d.polygon([(x+3,y+57),(x+3,y+30),(x+26,y+3),(x+40,y+3)],fill=(98,122,144))
            d.polygon([(x+3,y+3),(x+18,y+3),(x+5,y+44),(x+3,y+50)],fill=(236,232,226)); d.polygon([(x+45,y+3),(x+30,y+3),(x+43,y+44),(x+45,y+50)],fill=(236,232,226)); d.rectangle((x+22,y,x+26,y+60),fill=rah); d.rectangle((x-5,y+60,x+53,y+66),fill=(170,164,156))
            if r.random()<.5: [d.ellipse((x+2+8*k,y+50,x+12+8*k,y+61),fill=r.choice([(200,40,50),(230,120,160),(70,130,60)])) for k in range(5)]
            d.line((x+4,y+67,x+3,y+92),fill=tuple(int(q*.86) for q in c),width=3)
    d.rectangle((246,0,252,256),fill=(120,120,124)); sp(im,n)
haus("d_haus1",(226,190,140),(110,52,36),la=(70,104,80)); haus("d_haus2",(206,140,122),(60,80,60)); haus("d_haus3",(190,200,190),(90,40,40),la=(140,60,50)); haus("d_haus4",(232,222,190),(50,60,100))
# Dachziegel
im=Image.new("RGB",(256,256),(120,54,40)); d=ImageDraw.Draw(im)
for j in range(16):
    for i in range(-1,17): x=i*16+(8 if j%2 else 0); b=r.randint(-20,20); d.ellipse((x,j*16-10,x+16,j*16+16),fill=(164+b,76+b//2,54+b//2),outline=(98,42,32))
sp(im,"d_dach")
# Transporter: Seite, Heck
def dreck(im):
    x=np.asarray(im).astype(float); h,w=x.shape[:2]; g=np.clip((np.linspace(0,1,h)[:,None,None]-.62)*1.5+wolk(h,w,18,.5),0,.75); return Image.fromarray(np.clip(x*(1-g)+np.array((120,98,74))*g+R.normal(0,3,(h,w,1)),0,255).astype("uint8"))
im=Image.new("RGB",(512,256),(236,236,232)); d=ImageDraw.Draw(im); d.rectangle((0,168,512,186),fill=Bl); d.rectangle((0,190,512,196),fill=Ro); d.text((262,58),"KRAUSE",font=F(84),fill=Ro,anchor="mm"); d.text((262,112),"BAU & MURKS",font=F(36),fill=Bl,anchor="mm"); d.text((262,148),"Meisterbetrieb (fast)",font=F(18),fill=K,anchor="mm"); [d.line((x,6,x,250),fill=(168,168,166),width=2) for x in(6,504)]; d.line((6,214,504,214),fill=(168,168,166),width=2); d.ellipse((58,18,94,42),fill=(212,212,208)); riss(d,400,180,14,(150,90,50),2)
im=dreck(im); d=ImageDraw.Draw(im); d.text((430,232),"WASCH MICH",font=F(16),fill=(232,230,222),anchor="mm"); sp(im,"d_busseite")
im=Image.new("RGB",(256,256),(232,232,228)); d=ImageDraw.Draw(im); d.line((128,0,128,256),fill=(90,90,92),width=4)
for x in(14,138): d.rectangle((x,20,x+104,92),fill=(44,54,66)); d.polygon([(x+4,88),(x+40,24),(x+62,24),(x+26,88)],fill=(78,94,110))
d.text((128,122),"KRAUSE",font=F(46),fill=Ro,anchor="mm"); d.text((70,154),"Mir",font=F(20),fill=Bl,anchor="mm"); d.text((188,154),"schon!",font=F(20),fill=Bl,anchor="mm"); d.text((70,154),"",font=F(8)); d.rectangle((76,196,180,220),fill=W_,outline=K,width=2); d.text((128,208),"K:UR 404",font=F(18),fill=K,anchor="mm")
for x in(4,234): d.rectangle((x,150,x+18,206),fill=(170,24,24)); d.rectangle((x,150,x+18,166),fill=(240,140,30)); d.rectangle((x,190,x+18,206),fill=W_)
d.rectangle((134,126,142,140),fill=(60,60,62)); im=dreck(im); d=ImageDraw.Draw(im); d.text((66,238),"auch Dreck ist Lack",font=F(12),fill=(236,232,224),anchor="mm"); sp(im,"d_busheck")
# Schilder
def schild(n,wh,zl,bg,rand=K,b=6):
    im=Image.new("RGB",wh,bg); d=ImageDraw.Draw(im); d.rectangle((2,2,wh[0]-3,wh[1]-3),outline=rand,width=b); [d.text((x,y),t,font=F(s),fill=c,anchor="mm") for x,y,t,s,c in zl]; sp(im,n)
schild("d_bautafel",(256,320),[(128,36,"HIER BAUT",32,Bl),(128,80,"KRAUSE",52,Ro),(128,130,"Fertig:",24,K),(128,164,"2025",36,(150,150,146)),(128,202,"2026",36,(150,150,146)),(128,246,"BALD",46,Ro),(128,292,"Bauherr: weint",20,K)],W_,Bl,8)
im=Image.open("t/d_bautafel.png"); d=ImageDraw.Draw(im); [d.line((70,y,186,y+6),fill=Ro,width=7) for y in(162,200)]; sp(im,"d_bautafel")
schild("d_eltern",(256,160),[(128,48,"ZUTRITT",48,K),(128,110,"NEIN!",56,Ro)],Ge)
schild("d_plane",(512,160),[(256,52,"KRAUSE BAUT",66,W_),(256,114,"Das muss so!",52,Ge)],Bl,W_)
schild("d_halt",(128,128),[(64,66,"KURWA",32,W_)],Ro,W_,8)
schild("d_strasse",(256,64),[(128,33,"Pfuschgasse",32,W_)],Bl,W_,4)
schild("d_kalender",(128,160),[(64,24,"JANUAR",20,W_),(64,70,"FREI",32,Ro),(64,104,"TAG",32,Ro),(64,138,"ab 11 Uhr",18,K)],W_,K,3)
im=Image.open("t/d_kalender.png"); d=ImageDraw.Draw(im); d.rectangle((3,3,124,40),fill=Ro); d.text((64,22),"JANUAR",font=F(20),fill=W_,anchor="mm"); sp(im,"d_kalender")
# Bauplan mit Kaffeefleck
im=Image.new("RGB",(256,200),(226,234,240)); d=ImageDraw.Draw(im); d.rectangle((16,16,240,184),outline=Bl,width=3); [d.line(q,fill=Bl,width=3) for q in((16,90,120,90),(120,16,120,120),(160,120,240,120),(160,120,160,184),(60,90,60,184))]; d.arc((92,90,148,146),180,270,fill=Bl,width=2); [d.line((16+i*16,10,16+i*16,15),fill=K) for i in range(15)]; d.text((66,50),"Bad?",font=F(22),fill=Ro,anchor="mm"); d.text((200,70),"Klo",font=F(22),fill=Ro,anchor="mm"); d.text((200,150),"???",font=F(26),fill=Ro,anchor="mm"); d.ellipse((90,126,146,178),outline=(150,104,60),width=5); sp(im,"d_plan")
# Wand mit Bleistiftnotizen
im=Image.open("t/d_putz.png").resize((512,512),0); d=ImageDraw.Draw(im); d.text((120,120),"grade",font=F(40),fill=(90,84,90),anchor="mm"); d.line((30,160,230,172),fill=(90,84,90),width=4); d.text((360,70),"IIII IIII II",font=F(34),fill=(150,40,40),anchor="mm"); d.text((360,106),"Kaffee heute",font=F(22),fill=(90,84,90),anchor="mm"); d.line((70,300,70,420),fill=(150,40,40),width=5); d.polygon([(60,410),(80,410),(70,430)],fill=(150,40,40)); d.text((150,350),"Strom?",font=F(32),fill=(150,40,40),anchor="mm"); sp(im,"d_wand")
# Armaturenbrett, Himmel im Auto (Lochstoff), Sitz, Trennwand
im=grund((52,54,60),g=7); d=ImageDraw.Draw(im); [d.point((x,y),fill=(74,76,84)) for x in range(0,256,4) for y in range(0,256,4)]; sp(im,"d_dash")
im=grund((206,198,178),g=4); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+4,y+4),fill=(150,142,124)) for x in range(4,256,14) for y in range(4,256,14)]; sp(im,"d_autohimmel")
im=Image.new("RGB",(256,256),(46,52,70)); d=ImageDraw.Draw(im); [d.line((x,0,x-60,256),fill=c,width=w) for x in range(0,340,40) for c,w in(((84,96,130),7),((170,60,60),2))]; im=Image.fromarray(np.clip(np.asarray(im)+R.normal(0,9,(256,256,1)),0,255).astype("uint8")); sp(im,"d_sitz")
im=grund((126,130,134),g=6); d=ImageDraw.Draw(im); [(d.line((x,0,x,256),fill=(92,96,100),width=5),d.line((x+6,0,x+6,256),fill=(160,164,168),width=2)) for x in range(10,256,32)]; [d.ellipse((x,y,x+6,y+6),fill=(70,72,76)) for x in range(24,256,64) for y in(20,120,220)]; sp(im,"d_blech")
# Zementsack, Hecke, Bauzaun-Gitter (mit Alpha), Zweige
im=grund((206,190,156),128,160,5); d=ImageDraw.Draw(im); d.rectangle((0,40,160,92),fill=(40,110,70)); d.text((80,58),"ZEMENT",font=F(28),fill=W_,anchor="mm"); d.text((80,82),"schnell-ish",font=F(14),fill=Ge,anchor="mm"); sp(im,"d_sack")
im=Image.new("RGB",(128,128),(30,58,34)); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+9,y+6),fill=r.choice([(44,88,46),(66,116,56),(26,50,30),(92,136,66)])) for x,y in((r.randint(-4,126),r.randint(-4,126)) for _ in range(420))]; sp(im,"d_hecke")
im=Image.new("RGBA",(256,192),(0,0,0,0)); d=ImageDraw.Draw(im); [d.line((x,0,x,192),fill=(176,180,186,255),width=2) for x in range(0,256,12)]; [d.line((0,y,256,y),fill=(176,180,186,255),width=2) for y in range(0,192,24)]; sp(im,"d_gitter")
# Himmel: Wintermorgen mit Wolkenschichten, Dachlandschaft in der Ferne
N=512; y=np.linspace(0,1,N)[:,None,None]; im=Image.fromarray((np.array((132,156,190))*(1-y)+np.array((240,214,190))*y).repeat(N,1).astype("uint8")); x=np.asarray(im).astype(float)+np.clip(wolk(N,N,90,1.6)+wolk(N,N,34,.7),0,1)*70*(1-y*.4); im=Image.fromarray(np.clip(x,0,255).astype("uint8")); d=ImageDraw.Draw(im)
for i in range(22):
    w=r.randint(20,44); h=r.randint(16,52); a=i*24-10; c=r.randint(150,178); d.rectangle((a,300-h,a+w,N),fill=(c,c+2,c+14)); d.polygon([(a-3,300-h),(a+w/2,300-h-16),(a+w+3,300-h)],fill=(c-14,c-14,c)); [d.point((a+5+q*7,300-h+8),fill=(255,230,170)) for q in range(3)]
d.rectangle((380,206,392,300),fill=(160,162,176)); d.polygon([(380,206),(386,176),(392,206)],fill=(146,148,164)); sp(im,"d_himmel")

# Haube, Dachkante, Schilder fuer die Kabine von vorn
im=Image.new("RGB",(512,160),(176,178,180)); d=ImageDraw.Draw(im); d.line((60,160,110,0),fill=(150,150,150),width=4); d.line((452,160,402,0),fill=(150,150,150),width=4); d.text((256,70),"KRAUSE",font=F(46),fill=Ro,anchor="mm"); riss(d,80,120,10,(150,90,50),2); riss(d,420,40,8,(150,90,50),2); sp(dreck(im),"d_haube")
im=Image.new("RGB",(512,32),(222,222,218)); d=ImageDraw.Draw(im); d.rectangle((0,24,512,32),fill=(120,120,122)); d.text((256,12),"KOMMT GLEICH * KOMMT GLEICH",font=F(20),fill=Bl,anchor="mm"); sp(im,"d_dachkante")
schild("d_marke",(200,48),[(100,25,"MURKS",34,W_)],Bl,W_,3); schild("d_kenn",(208,48),[(104,25,"K:UR 404",32,K)],W_,K,3)

x=grund((96,112,136),64,64,3); d=ImageDraw.Draw(x); d.ellipse((14,20,40,30),fill=(150,168,190)); d.line((6,46,50,42),fill=(128,146,170),width=2); sp(x,"d_pfuetze")
# ---- Baumarkt ----
im=grund((206,204,198),g=4,fl=((60,20),)); d=ImageDraw.Draw(im); [d.line((x,0,x,256),fill=(170,168,162),width=2) for x in range(0,257,64)]; [d.line((0,y,256,y),fill=(170,168,162),width=2) for y in range(0,257,64)]; [d.line((r.randint(0,255),r.randint(0,255),r.randint(0,255),r.randint(0,255)),fill=(186,184,178),width=2) for _ in range(6)]; d.rectangle((0,120,256,128),fill=(250,210,40)); sp(im,"d_marktboden")
im=Image.new("RGB",(512,256),(70,74,82)); d=ImageDraw.Draw(im)
for e_ in range(4):
    y1=60+e_*64; x=4
    while x<500:
        w=r.choice([22,30,38,46]); h=r.randint(28,50); c=r.choice([(200,60,50),(40,110,180),(240,190,50),(70,140,80),(196,150,100),(230,230,226),(230,120,40),(120,80,150)]); t_=r.choice("kkdfr")
        if t_=="k": d.rectangle((x,y1-h,x+w,y1),fill=c,outline=(40,40,44)); d.rectangle((x+4,y1-h*.7,x+w-4,y1-h*.35),fill=(246,246,240)); d.line((x+6,y1-h*.52,x+w-8,y1-h*.52),fill=(90,90,96),width=2)
        elif t_=="d": [(d.rectangle((x+q,y1-h*.6,x+q+14,y1),fill=c,outline=(40,40,44)),d.rectangle((x+q+1,y1-h*.45,x+q+13,y1-h*.2),fill=(246,246,240))) for q in range(0,w-10,16)]
        elif t_=="f": [d.rectangle((x+q,y1-h-4,x+q+4,y1),fill=(200,180,140)) for q in range(0,w,7)]
        else: d.ellipse((x,y1-w,x+w,y1),fill=c,outline=(40,40,44)); d.ellipse((x+w*.3,y1-w*.7,x+w*.7,y1-w*.3),fill=(50,50,54))
        x+=w+r.randint(1,7)
    d.rectangle((0,y1,512,y1+5),fill=(240,120,30)); [(d.rectangle((q,y1-1,q+26,y1+7),fill=(252,240,90)),d.line((q+4,y1+3,q+20,y1+3),fill=(200,30,30),width=2)) for q in range(20,512,64)]
sp(im,"d_regal")
schild("d_gang",(256,160),[(128,46,"GANG",44,W_),(128,110,"17",70,Ge)],Ro,W_)
im=Image.new("RGB",(256,160),Ro); d=ImageDraw.Draw(im); d.rectangle((4,4,251,155),outline=W_,width=6); d.text((128,44),"GANG",font=F(44),fill=W_,anchor="mm"); [d.rectangle(q,fill=Ge) for q in((90,76,104,136),(78,84,92,96),(122,76,172,90),(158,76,172,100),(146,98,162,120),(138,118,152,136))]; sp(im,"d_gang")   # eigene 17, weil die 7 der Pixelschrift wie eine 1 aussieht
schild("d_angebot",(256,128),[(128,46,"ANGEBOT!",50,Ro),(128,98,"kauf es!",36,K)],Ge,Ro)
schild("d_murkshaus",(512,128),[(256,64,"MURKS-MARKT",76,W_)],(230,110,20),W_)
schild("d_hilfe",(256,128),[(128,42,"BERATUNG",42,W_),(128,92,"(Pause)",38,Ge)],Bl,W_)
