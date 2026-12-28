# texturen_f1.py ORDNER : Zusatztexturen fuer "Notdienst an Weiberfastnacht" (nach texturen.py ausfuehren), alles selbst gezeichnet
import sys,re,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/texturen.py").read().split("sv(leo(),")[0]; exec(q)
for n,c in dict(koebesB=(34,44,84),weiss=(232,230,222),kuhrosa=(226,160,160),kuhbraun=(120,84,60),pistreif=(214,206,200),grau=(140,142,146),grauD=(96,98,102),orange=(236,120,30),tuerk=(40,150,150),pink=(224,90,150),schwarz=(30,28,30),hautK=(226,166,142),hautP=(220,164,140),gold=(226,182,60),altbraun=(92,40,18),flamme=(255,180,50),rotkiste=(180,36,28),holzD=(84,50,28),jeans=(52,72,116)).items(): un(n,c)
def kuh(w=128,k=12):
    im=noise(Image.new("RGB",(w,w),(236,234,226)),5,2); d=D(im)
    for _ in range(k):
        x,y=R.integers(0,w,2); [d.ellipse([x+a-r,y+b-r,x+a+r,y+b+r],fill=(34,30,30)) for a,b,r in zip(R.integers(-10,10,4),R.integers(-8,8,4),R.integers(6,13,4))]
    return im
sv(kuh(),"kuh")
def tk(): im=kuh(256,20); d=D(im); d.line([(128,0),(128,256)],fill=(120,120,120),width=3); d.ellipse([96,196,160,256],fill=(226,160,160)); return im
sv(tk(),"t_pascal")
def tkoebes():
    im=noise(Image.new("RGB",(256,256),(34,44,84)),7,3); d=D(im); d.polygon([(98,0),(158,0),(128,90)],fill=(236,234,228)); d.polygon([(112,14),(144,14),(128,26)],fill=(20,20,24)); [d.ellipse([x,y,x+7,y+7],fill=(200,190,150)) for x in(104,146) for y in(100,130,160)]; d.rectangle([0,176,256,256],fill=(40,70,150)); d.rectangle([92,186,164,240],fill=(110,66,40)); d.line([(92,204),(164,204)],fill=(70,40,24),width=3); return im
sv(tkoebes(),"t_koebes")
def tpirat():
    im=Image.new("RGB",(256,256),(236,232,224)); d=D(im); [d.rectangle([0,y,256,y+12],fill=(196,34,30)) for y in range(0,256,25)]; d.polygon([(0,0),(84,0),(100,256),(0,256)],fill=(48,30,24)); d.polygon([(256,0),(172,0),(156,256),(256,256)],fill=(48,30,24)); d.rectangle([90,190,166,214],fill=(30,24,20)); d.rectangle([116,186,140,218],outline=(226,182,60),width=5); return noise(im,6,3)
sv(tpirat(),"t_pirat")
def tclown(a,b):
    im=Image.new("RGB",(256,256),a); d=D(im)
    for y in range(20,256,48):
        for x in range(10,256,48): d.ellipse([x,y,x+26,y+26],fill=b)
    [d.ellipse([118,y,138,y+20],fill=(240,240,230)) for y in(60,120,180)]; return noise(im,6,3)
sv(tclown((240,190,40),(200,40,40)),"t_clown"); sv(tclown((40,150,150),(240,240,230)),"t_clown2")
def tbiene(): im=Image.new("RGB",(256,256),(240,196,30)); d=D(im); [d.rectangle([0,y,256,y+30],fill=(30,26,24)) for y in range(16,256,62)]; return noise(im,6,3)
sv(tbiene(),"t_biene")
def tfunke():   # Fantasie-Gardist, keine echte Uniform
    im=Image.new("RGB",(256,256),(196,34,34)); d=D(im); d.line([(0,0),(256,200)],fill=(240,238,230),width=16); d.line([(256,0),(0,200)],fill=(240,238,230),width=16); [d.ellipse([x,y,x+9,y+9],fill=(226,182,60)) for x in(108,140) for y in(40,80,120,160)]; d.rectangle([0,190,256,210],fill=(240,238,230)); return noise(im,6,3)
sv(tfunke(),"t_funke")
def ges(haut,mund,wang,schm=False):   # gemaltes Gesicht fuer Statisten, vorne = Bildmitte
    im=noise(Image.new("RGB",(128,128),haut),4,2); d=D(im)
    for x in(50,78): d.ellipse([x-7,56-6,x+7,56+6],fill=(245,245,240),outline=(60,40,30)); d.ellipse([x-3,53,x+3,59],fill=(40,60,90)); d.line([(x-8,45),(x+8,43 if x<64 else 47)],fill=(70,40,20),width=3)
    for x in(42,86): d.ellipse([x-7,68,x+7,82],fill=wang)
    if schm: d.ellipse([44,78,84,104],fill=(250,250,245))
    d.chord([52,80,76,100],0,180,fill=mund); return im
sv(ges((244,238,232),(200,30,30),(240,130,130),True),"g_clown"); sv(ges((230,178,150),(170,50,50),(226,130,120)),"g_biene"); sv(ges((214,156,130),(150,50,46),(216,110,100)),"g_funke"); sv(ges((236,214,200),(40,90,170),(240,150,60),True),"g_clown2")
def schreib(n,w,h,bg,zeil,rand=None):
    im=Image.new("RGB",(w,h),bg); d=D(im)
    if rand: d.rectangle([4,4,w-5,h-5],outline=rand,width=max(3,w//60))
    for t,y,z,c in zeil: d.text((w/2,y),t,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z),fill=c,anchor="mm")
    im=noise(im,4,1); sv(im,n)
schreib("s_klo",192,80,(60,34,20),[("KLO",42,52,(236,214,150))],(200,160,80)); schreib("s_defekt",160,110,(244,240,226),[("KAPOTT!",36,32,(196,30,20)),("Nemm dat",68,20,(40,40,40)),("andere",90,20,(40,40,40))]); schreib("s_brauhaus",300,90,(60,34,20),[("BRAUHAUS",32,40,(236,214,150)),("Zum lästigen Köbes",68,20,(236,214,150))],(200,160,80))
schreib("s_firma",512,256,(28,84,54),[("PÜTZ",74,100,(244,212,60)),("& SOHN",154,62,(244,212,60)),("Sanitär · Heizung · Köln",218,30,(240,236,222))],(244,212,60))
def alt(): im=Image.new("RGB",(256,128),(112,52,24)); d=D(im); d.rectangle([0,0,256,20],fill=(226,206,170)); d.text((128,74),"ALT",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",50),fill=(250,244,226),anchor="mm"); return noise(im,5,2)
sv(alt(),"altglas")
def kv(a,b): im=Image.new("RGB",(64,64),a); d=D(im); [d.line([(x,0),(x+64,64)],fill=b,width=7) for x in range(-64,64,20)]; return noise(im,5,2)
sv(kv((30,50,110),(220,200,90)),"kraw1"); sv(kv((150,24,34),(236,230,220)),"kraw2"); sv(kv((30,110,80),(240,180,60)),"kraw3")
def fl(a,f,n=4): im=Image.new("RGB",(128,128),f); d=D(im); s=128//n; [d.rectangle([i*s+1,j*s+1,i*s+s-2,j*s+s-2],fill=tuple(int(v+R.integers(-7,7)) for v in a(i,j))) for i in range(n) for j in range(n)]; return noise(im,4,2)
sv(fl(lambda i,j:(222,226,216),(170,170,160)),"fl_wand"); sv(fl(lambda i,j:(200,190,170) if (i+j)%2 else (110,56,44),(90,80,70)),"fl_boden")
def taef(): im=noise(Image.new("RGB",(128,128),(112,66,36)),7,6); d=D(im); [d.rectangle([x+5,8,x+58,118],outline=(70,40,22),width=3) or d.rectangle([x+10,13,x+53,113],outline=(146,92,54),width=1) for x in(0,64)]; d.rectangle([0,0,128,5],fill=(74,42,22)); return im
sv(taef(),"taefer"); un("putz",(224,200,150),9,12,128)
def diele(): im=noise(Image.new("RGB",(128,128),(134,88,52)),8,6); d=D(im); [d.line([(x,0),(x,128)],fill=(78,48,28),width=2) for x in range(0,128,21)]; return im
sv(diele(),"diele")
def ziegelrot():
    im=Image.new("RGB",(256,256),(178,160,140)); d=D(im)
    for j in range(16):
        for i in range(-1,9): c=int(R.integers(-16,16)); x=i*32+(j%2)*16; d.rectangle([x+1,j*16+1,x+30,j*16+14],fill=(158+c,78+c//2,56+c//2))
    return noise(im,8,5)
sv(ziegelrot(),"ziegelrot")
def re(): im=Image.new("RGB",(128,170),(246,244,236)); d=D(im); f=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); d.text((64,16),"RECHNUNG",font=f(17),fill=(30,30,40),anchor="mm"); [d.text((8,y),a,font=f(12),fill=(40,40,60),anchor="lm") or d.text((120,y),b,font=f(12),fill=(40,40,60),anchor="rm") for a,b,y in(("Rohr frei","180",48),("Altbier","500",72))]; d.line([(8,92),(120,92)],fill=(40,40,40),width=2); d.text((120,114),"680 €",font=f(24),fill=(190,30,20),anchor="rm"); return im
sv(re(),"rechnung2")
for k in("pascal","koebes","pirat"):
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h
    if k=="pirat": x,y=p[151][0]*w,p[10][1]*h+30
    a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); sv(Image.fromarray(np.clip(m*.9+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),"neck_"+k)
un("neck_x",(214,156,130))
