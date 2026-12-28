# texturen.py ORDNER : Texturen fuer Puetz & Sohn malen (Ordner enthaelt px.ttf und die Gesichter .png/.json), alles selbst gezeichnet
import sys,os,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(sys.argv[1]); os.makedirs("t",exist_ok=True); R=np.random.default_rng(7)
def noise(im,a=10,b=3):
    b*=.35
    x=np.asarray(im.convert("RGB")).astype(float); h,w=x.shape[:2]; n=R.normal(0,a,(h,w,1)); l=np.asarray(Image.fromarray((R.random((max(2,h//16),max(2,w//16)))*255).astype("uint8")).resize((w,h),3)).astype(float)[...,None]-128
    return Image.fromarray(np.clip(x+n+l*b/14,0,255).astype("uint8"))
def sv(im,n): im.convert("RGB").save("t/"+n+".png")
def un(n,c,a=8,b=2,s=64): sv(noise(Image.new("RGB",(s,s),c),a,b),n)
F=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",max(8,int(z*.8)))   # die Pixelschrift ist auf kleinen Schildern unleserlich
D=ImageDraw.Draw
for n,c in dict(gruen=(34,84,58),gruenH=(44,62,54),handW=(214,150,126),handM=(222,176,152),handD=(196,142,112),handC=(206,158,128),handS=(224,180,160),boot=(74,48,32),dark=(26,24,22),steel=(150,154,160),white=(228,228,222),red=(196,34,24),yel=(236,184,34),kupfer=(196,110,62),messing=(206,168,74),kessel=(196,70,44),kesselG=(70,74,80),lila=(176,142,200),rock=(96,88,92),beige=(206,198,176),beigeD=(168,160,138),braun=(110,66,40),papier=(240,236,222),kaffee=(56,32,18),kuchen=(224,176,92),daemm=(208,206,196),blau=(42,74,150),haut=(214,160,132)).items(): un(n,c)
un("teeth",(196,186,160),3,0,8)
def leo(w=128,h=128,k=70):
    im=noise(Image.new("RGB",(w,h),(196,146,84)),8,3); d=D(im)
    for _ in range(k):
        x,y,r=R.integers(0,w),R.integers(0,h),R.integers(4,8); d.ellipse([x-r,y-r,x+r,y+r],fill=(38,24,16)); d.ellipse([x-r+2,y-r+2,x+r-2,y+r-1],fill=(150,96,48)); d.point([(x+r,y)],fill=(196,146,84))
    return im
sv(leo(),"leo")
def tleo():
    im=leo(256,256,260); d=D(im); d.polygon([(98,0),(158,0),(128,84)],fill=(30,26,30)); d.line([(98,0),(128,84),(128,256)],fill=(40,26,18),width=3); d.line([(158,0),(128,84)],fill=(40,26,18),width=3); [d.ellipse([124,y,133,y+9],fill=(212,174,84)) for y in(110,150,190)]
    for k in range(9): a=np.pi*k/8; x=128+24*np.cos(a); y=6+24*np.sin(a); d.ellipse([x-3,y-3,x+3,y+3],fill=(226,186,70))
    return im
sv(tleo(),"t_marlies")
def arbeit(latz):
    im=noise(Image.new("RGB",(256,256),(34,84,58) if not latz else (52,66,62)),9,4); d=D(im)
    if latz:   # T-Shirt gruen, Latzhose grau
        d.rectangle([0,0,256,60],fill=(34,84,58)); d.rectangle([0,60,86,150],fill=(34,84,58)); d.rectangle([170,60,256,150],fill=(34,84,58)); im=noise(im,7,2); d=D(im)
        for x in(92,152): d.rectangle([x,0,x+13,72],fill=(40,50,48)); d.rectangle([x,58,x+13,70],fill=(200,190,150))
        d.rectangle([108,92,148,128],outline=(150,150,130),width=2); d.text((128,80),"PÜTZ",font=F(13),fill=(244,212,60),anchor="mm"); d.rectangle([140,96,144,122],fill=(220,170,40))
    else:      # Arbeitshemd mit Kragen, Knopfleiste und Namensschild
        d.polygon([(100,0),(156,0),(128,40)],fill=(214,150,126)); d.polygon([(84,0),(104,0),(126,46),(100,40)],fill=(28,70,48)); d.polygon([(172,0),(152,0),(130,46),(156,40)],fill=(28,70,48)); d.line([(128,44),(128,256)],fill=(20,52,36),width=3); [d.ellipse([125,y,132,y+7],fill=(214,206,170)) for y in range(64,250,38)]
        d.rectangle([146,74,190,112],outline=(20,52,36),width=2); d.rectangle([146,60,190,72],fill=(240,236,222)); d.text((168,66),"PÜTZ",font=F(12),fill=(180,30,20),anchor="mm"); d.rectangle([66,74,110,112],outline=(20,52,36),width=2); d.rectangle([92,66,96,96],fill=(230,190,40)); [d.ellipse([x,y,x+20,y+12],fill=(28,62,46)) for x,y in((60,190),(170,214))]
    return im
sv(arbeit(0),"t_willi"); sv(arbeit(1),"t_dragan")
def tc():
    im=noise(Image.new("RGB",(256,256),(38,88,62)),9,4); d=D(im); d.arc([98,-30,158,30],0,180,fill=(24,60,42),width=5); d.text((128,86),"PÜTZ",font=F(34),fill=(244,212,60),anchor="mm"); d.text((128,112),"& SOHN",font=F(18),fill=(244,212,60),anchor="mm"); return im
sv(tc(),"t_can")
def ts():
    im=noise(Image.new("RGB",(256,256),(176,142,200)),8,3); d=D(im); [d.line([(x,0),(x,256)],fill=(160,126,186)) for x in range(0,256,6)]; d.line([(128,30),(128,256)],fill=(130,96,160),width=3); [d.ellipse([124,y,132,y+8],fill=(240,232,220)) for y in range(60,250,34)]
    for k in range(11): a=np.pi*k/10; x=128+26*np.cos(a); y=4+30*np.sin(a); d.ellipse([x-4,y-4,x+4,y+4],fill=(246,242,232),outline=(180,170,150))
    return im
sv(ts(),"t_frau_schmitz")
def boden():   # Kellerboden, Estrich mit Flecken
    im=noise(Image.new("RGB",(256,256),(132,126,116)),9,9); d=D(im); [d.line([(int(a),0),(int(a+R.integers(-30,30)),256)],fill=(104,98,90)) for a in(70,190)]; d.ellipse([140,150,190,176],fill=(100,92,80)); return noise(im,5,2)
sv(boden(),"estrich")
def ziegel():
    im=Image.new("RGB",(256,256),(188,176,156)); d=D(im)
    for j in range(16):
        for i in range(-1,9): c=int(R.integers(-14,14)); x=i*32+(j%2)*16; d.rectangle([x+1,j*16+1,x+30,j*16+14],fill=(212+c,200+c,176+c))
    d.rectangle([0,214,256,256],fill=(176,160,132)); return noise(im,8,6)
sv(ziegel(),"kellerwand")
def tapete():
    im=Image.new("RGB",(128,128),(226,206,160)); d=D(im); [d.rectangle([x,0,x+15,128],fill=(216,190,138)) for x in range(0,128,32)]
    for x in range(8,128,32):
        for y in range(8,128,32): d.ellipse([x-3,y-3,x+3,y+3],fill=(190,140,80))
    return noise(im,5,2)
sv(tapete(),"tapete")
def holz(c=(150,96,54)):
    im=Image.new("RGB",(128,128),c); d=D(im)
    for y in range(0,128,2): k=int(12*np.sin(y*.35)+R.integers(-8,8)); d.line([(0,y),(128,y)],fill=tuple(np.clip(np.array(c)+k,0,255).tolist()),width=2)
    return noise(im,5,2)
sv(holz(),"holz"); sv(holz((196,150,96)),"eiche"); un("teppich",(120,106,84),16,3,128); un("decke",(206,200,186),5,3); un("furnier",(222,210,186),4,1)
def bild(w,h,bg,f): im=Image.new("RGB",(w,h),bg); f(D(im),im); return im
def kal(d,im):
    d.rectangle([0,0,127,34],fill=(196,40,30)); d.text((64,12),"FEBRUAR",font=F(20),fill=(255,255,255),anchor="mm"); d.text((64,27),"2002",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",12),fill=(255,255,255),anchor="mm")
    for j in range(5):
        for i in range(7): x,y=4+i*17,40+j*17; d.rectangle([x,y,x+15,y+15],outline=(150,146,130)); (R.random()<.5) and d.rectangle([x+3,y+4,x+12,y+11],fill=[(210,50,40),(50,90,170),(60,130,70)][int(R.integers(3))])
    d.ellipse([70,72,92,94],outline=(220,20,20),width=3)
sv(bild(128,128,(244,240,226),kal),"kalender")
def firm(d,im):
    d.rectangle([2,2,253,93],outline=(244,212,60),width=4); d.text((84,34),"PÜTZ",font=F(46),fill=(244,212,60),anchor="mm"); d.text((198,34),"& SOHN",font=F(22),fill=(170,150,60),anchor="mm"); d.polygon([(150,22),(248,28),(247,48),(149,42)],fill=(196,184,140)); d.text((198,35),"& SOHN",font=F(20),fill=(150,140,104),anchor="mm"); d.text((128,74),"Sanitär · Heizung · Köln",font=F(18),fill=(240,236,222),anchor="mm")
sv(bild(256,96,(28,74,50),firm),"firma")
def crt(d,im):
    d.rectangle([0,0,127,12],fill=(0,0,130)); d.text((4,0),"AUFTRAG",font=F(11),fill=(255,255,255)); [d.rectangle([6,20+k*11,6+int(R.integers(40,110)),24+k*11],fill=(170,210,170)) for k in range(7)]
sv(bild(128,96,(10,40,30),crt),"monitor")
def dom(d,im):
    for y in range(128): d.line([(0,y),(128,y)],fill=(150-y//4,176-y//5,206-y//4))
    c=(70,68,76); d.rectangle([38,70,90,128],fill=c)
    for x in(44,70): d.rectangle([x-4,46,x+16,128],fill=c); d.polygon([(x-4,46),(x+16,46),(x+6,8)],fill=c); d.line([(x+6,2),(x+6,12)],fill=c)
    [d.rectangle([x,88,x+4,104],fill=(170,150,90)) for x in(46,56,72,82)]; d.rectangle([0,108,128,128],fill=(110,84,74)); d.rectangle([0,0,127,127],outline=(240,240,234),width=7); d.rectangle([61,0,66,127],fill=(240,240,234))
sv(bild(128,128,(150,180,200),dom),"fenster")
def kes(d,im):
    d.rectangle([2,2,125,189],outline=(130,46,30),width=2); d.rectangle([14,14,114,58],fill=(50,52,56)); d.ellipse([22,22,50,50],fill=(238,236,226),outline=(20,20,20)); d.line([(36,36),(28,28)],fill=(200,30,20),width=2); d.ellipse([58,22,86,50],fill=(238,236,226),outline=(20,20,20)); d.line([(72,36),(64,42)],fill=(200,30,20),width=2); d.rectangle([94,22,106,34],fill=(30,30,30)); d.ellipse([95,40,105,50],fill=(70,24,20))
    d.text((64,72),"KÖBES 80",font=F(16),fill=(244,226,190),anchor="mm"); d.rectangle([24,86,104,176],outline=(130,46,30),width=3); [d.line([(34,y),(94,y)],fill=(130,46,30),width=2) for y in range(98,170,10)]
sv(noise(bild(128,192,(196,70,44),kes),6,3),"kesselfront")
def kes2(d,im):   # Verkleidung ab
    d.rectangle([2,2,125,189],outline=(40,40,42),width=3); d.rectangle([16,16,112,80],fill=(196,184,140)); [d.line([(20+k*9,20),(28+k*7,78)],fill=c,width=2) for k,c in enumerate([(200,40,30),(40,80,170),(60,130,60),(230,190,40),(30,30,30),(200,40,30),(120,70,40),(40,80,170)])]; d.rectangle([24,94,104,176],fill=(28,26,26)); d.ellipse([40,108,88,156],fill=(56,56,60),outline=(110,110,116),width=3)
sv(noise(bild(128,192,(84,86,90),kes2),6,3),"kesseloffen")
def notaus(d,im): d.rectangle([1,1,126,62],outline=(196,30,20),width=3); d.text((64,20),"HEIZUNG",font=F(25),fill=(196,30,20),anchor="mm"); d.text((64,45),"NOTSCHALTER",font=F(17),fill=(30,26,20),anchor="mm")
sv(bild(128,64,(246,242,226),notaus),"notschild")
def snake(d,im): d.line([(10,40),(30,40),(30,20),(52,20),(52,34)],fill=(30,50,20),width=4); d.rectangle([40,42,44,46],fill=(30,50,20))
sv(bild(64,56,(150,176,90),snake),"snake")
def tueren(d,im): d.rectangle([4,4,59,123],outline=(120,120,112),width=2); d.rectangle([50,60,56,68],fill=(40,40,40))
sv(noise(bild(64,128,(150,154,148),tueren),5,2),"kellertuer")
def brief(d,im): d.text((32,12),"RECHNUNG",font=F(11),fill=(30,30,40),anchor="mm"); [d.line([(8,24+k*8),(56,24+k*8)],fill=(120,120,130)) for k in range(6)]; d.text((44,78),"280 €",font=F(12),fill=(190,30,20),anchor="mm")
sv(bild(64,90,(246,244,236),brief),"rechnung")
def zettel(d,im):
    for k in range(9): x,y=int(R.integers(0,90)),int(R.integers(0,90)); d.rectangle([x,y,x+30,y+30],fill=[(246,230,110),(240,170,190),(170,220,170),(244,240,226)][k%4],outline=(140,130,100)); [d.line([(x+4,y+8+q*6),(x+24,y+8+q*6)],fill=(90,90,110)) for q in range(3)]
sv(bild(128,128,(176,130,80),zettel),"pinnwand")
for k in("willi","marlies","dragan","can","frau_schmitz"):   # Halsfarbe aus dem Gesicht, Gesicht grob wie im Spiel
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h; a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); sv(Image.fromarray(np.clip(m*.9+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),"neck_"+k)
    im.resize((200,200),1).quantize(72,dither=0).convert("RGB").save(k+"_lo.png")
print(len(os.listdir("t")),"Texturen")
