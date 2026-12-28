# texturen_f2.py ORDNER : Zusatztexturen fuer "Der Dom ist fertig" (nach texturen.py und texturen_f1.py), alles selbst gezeichnet, keine echte Kirche nachgebaut
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
for n,c in dict(robe=(132,20,28),steinH=(176,168,152),steinD=(104,98,92),rauch=(214,212,206),blond=(214,176,96),himmelB=(120,176,226),nass=(110,170,220)).items(): un(n,c)
def trobe(): im=noise(Image.new("RGB",(256,256),(132,20,28)),6,3); d=D(im); d.rectangle([114,0,142,256],fill=(204,162,60)); d.line([(128,0),(128,256)],fill=(120,84,24),width=3); [d.ellipse([122,y,134,y+12],fill=(244,214,120)) for y in range(20,256,40)]; d.rectangle([0,0,256,16],fill=(204,162,60)); return im
sv(trobe(),"t_domschweizer")
def tmess(): im=noise(Image.new("RGB",(256,256),(238,236,230)),5,2); d=D(im); d.rectangle([0,0,256,46],fill=(176,28,30)); [d.line([(x,215),(x+12,240)],fill=(200,196,186),width=3) for x in range(0,256,14)]; return im
sv(tmess(),"t_mess")
def quader(c,w=256,h=256,rh=32):
    im=Image.new("RGB",(w,h),tuple(int(v*.62) for v in c)); d=D(im)
    for j in range(h//rh):
        for i in range(-1,5): k=int(R.integers(-12,12)); x=i*64+(j%2)*32; d.rectangle([x+1,j*rh+1,x+62,j*rh+rh-2],fill=tuple(max(0,min(255,v+k)) for v in c))
    return noise(im,8,6)
sv(quader((150,142,130)),"dom_wand"); sv(quader((128,120,112)),"dom_aussen")
def platten(): im=Image.new("RGB",(128,128),(80,74,68)); d=D(im); [d.rectangle([i*32+1,j*32+1,i*32+30,j*32+30],fill=(176,166,148) if (i+j)%2 else (108,96,88)) for i in range(4) for j in range(4)]; return noise(im,6,3)
sv(platten(),"dom_boden")
def fen(P,bg):   # Spitzbogenfenster mit bunten Scherben, Mitte oben Rosette
    w,h=160,400; im=Image.new("RGB",(w,h),bg); g=Image.new("RGB",(w,h),bg); d=D(g)
    for y in range(0,h,16):
        for x in range(0,w,16): c=P[int(R.integers(0,len(P)))]; d.rectangle([x,y,x+15,y+15],fill=tuple(int(max(0,min(255,v+R.integers(-18,18)))) for v in c)); d.rectangle([x,y,x+15,y+15],outline=(24,22,24))
    m=Image.new("L",(w,h),0); e=D(m); e.rectangle([12,130,w-13,h-14],fill=255); r=w-26
    for x in range(12,w-12): 
        a=max(0,min(r**2-(x-12)**2,r**2-(w-13-x)**2))**.5; e.line([(x,130-a*.82),(x,131)],fill=255)
    im.paste(g,(0,0),m); d=D(im); [d.line([(x,120),(x,h-14)],fill=(30,28,30),width=5) for x in(58,102)]; d.ellipse([56,44,104,92],fill=P[0],outline=(30,28,30),width=5); return im
B=[(40,80,190),(60,130,220),(30,60,150),(200,50,50),(240,200,70),(50,150,110),(110,170,235)]; Z=[(230,50,20),(255,110,20),(180,20,16),(255,180,40),(120,10,10)]
sv(fen(B,(58,54,50)),"fen_b"); R=np.random.default_rng(3); sv(fen(Z,(26,10,8)),"fen_r")
def himmel(a,b,wolk):
    w,h=256,256; im=Image.new("RGB",(w,h)); d=D(im); [d.line([(0,y),(w,y)],fill=tuple(int(a[i]+(b[i]-a[i])*y/h) for i in range(3))) for y in range(h)]
    for _ in range(16):
        x,y=R.integers(-20,w),R.integers(0,int(h*.8)); [d.ellipse([x+q*13,y+int(R.integers(-6,6)),x+q*13+30,y+16+int(R.integers(-4,6))],fill=wolk) for q in range(int(R.integers(2,5)))]
    return noise(im,4,3)
sv(himmel((84,150,220),(190,220,240),(244,246,248)),"him_b"); sv(himmel((60,6,10),(240,90,20),(44,8,12)),"him_r")
def schreib(n,w,h,bg,zeil,rand=None):
    im=Image.new("RGB",(w,h),bg); d=D(im)
    if rand: d.rectangle([4,4,w-5,h-5],outline=rand,width=max(3,w//60))
    for t,y,z,c in zeil: d.text((w/2,y),t,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z),fill=c,anchor="mm")
    sv(noise(im,4,1),n)
schreib("s_bau",320,200,(244,196,40),[("BAUSTELLE",52,48,(30,26,20)),("seit 1248",112,46,(30,26,20)),("Eltern haften",164,28,(150,20,16))],(30,26,20))
schreib("s_rauch",180,180,(240,238,230),[("RAUCHEN",46,30,(190,24,20)),("VERBOTEN",82,28,(190,24,20)),("seit 1248",134,28,(40,36,34))],(190,24,20))
def rech(n,Z,sm):
    im=Image.new("RGB",(150,190),(246,244,236)); d=D(im); f=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); d.text((75,18),n,font=f(19),fill=(30,30,40),anchor="mm")
    [d.text((8,y),a,font=f(13),fill=(40,40,60),anchor="lm") or d.text((142,y),b,font=f(13),fill=(40,40,60),anchor="rm") for a,b,y in Z]; d.line([(8,128),(142,128)],fill=(40,40,40),width=2); d.text((142,156),sm,font=f(25),fill=(190,30,20),anchor="rm"); return im
sv(rech("RECHNUNG",(("Hahn","30",50),("Welt gerettet","50",76),("Anfahrt","400",102)),"480 €"),"rechnungD"); sv(rech("TERMINE",(("Dom","2003",50),("Dom","2004",76),("Dom","2005",102)),"usw."),"termineD")
J=json.load(open("domschweizer.json")); im=Image.open("domschweizer.png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h
a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); sv(Image.fromarray(np.clip(m*.9+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),"neck_domschweizer")
print("ok")
