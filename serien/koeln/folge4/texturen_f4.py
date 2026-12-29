# texturen_f4.py ORDNER : Zusatztexturen fuer "Loss et laufe!" (nach texturen.py, _f1, _f2 und _f3), alles selbst gezeichnet, kein echtes Vereinszeichen
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(platz=(126,28,34),platzH=(70,72,78),anzug=(36,38,48),fell=(232,224,204),fellD=(150,132,106),horn=(112,96,76),nase=(196,140,130),auge=(222,170,50),nacht=(22,28,58),flut=(255,250,226),sitz=(190,34,30),flutw=(96,150,178),rohrG=(92,112,104),handrad=(200,36,26),beton=(134,136,132)).items(): un(n,c)
def bet():   # Kellerwand: Beton mit rot-weissem Streifen
    im=noise(Image.new("RGB",(256,256),(142,144,140)),9,8); d=D(im); [d.line([(0,y),(256,y)],fill=(112,114,112),width=2) for y in(42,)]; d.rectangle([0,120,256,146],fill=(188,34,30)); d.rectangle([0,146,256,156],fill=(232,230,222)); [d.ellipse([x,y,x+5,y+5],fill=(104,106,104)) for x in(30,94,158,222) for y in(20,70,200)]; return noise(im,4,2)
sv(bet(),"kellerwand"); sv(noise(Image.new("RGB",(128,128),(98,100,102)),12,10),"kellerboden")
def tj():   # Arbeitsjacke dunkelrot, rot-weisser Schal, Schluesselbund
    im=noise(Image.new("RGB",(256,256),(126,28,34)),8,4); d=D(im); d.line([(128,40),(128,256)],fill=(84,16,22),width=4); [d.ellipse([124,y,133,y+9],fill=(214,206,180)) for y in range(76,250,40)]; d.rectangle([60,96,108,140],outline=(84,16,22),width=3)
    for i in range(9): c=(236,232,224) if i%2 else (204,30,28); d.polygon([(70+i*13,0),(83+i*13,0),(83+i*13,34),(70+i*13,34)],fill=c); d.rectangle([146,34+i*13,176,47+i*13],fill=c)
    d.rectangle([62,100,106,114],fill=(240,236,222)); d.text((84,107),"JUPP",font=FT(12),fill=(150,20,20),anchor="mm")
    d.ellipse([60,196,100,236],outline=(210,206,190),width=5); [d.rectangle([62+i*9,226,67+i*9,252],fill=((214,176,70),(170,174,180))[i%2]) for i in range(5)]; return im
sv(tj(),"t_jupp")
def tp():   # Anzug, Orden
    im=noise(Image.new("RGB",(256,256),(36,38,48)),5,2); d=D(im); d.polygon([(94,0),(162,0),(128,136)],fill=(238,236,230)); d.polygon([(118,0),(138,0),(142,96),(128,118),(114,96)],fill=(150,24,34)); d.line([(94,0),(128,136)],fill=(16,18,24),width=5); d.line([(162,0),(128,136)],fill=(16,18,24),width=5); [d.ellipse([124,y,133,y+9],fill=(20,20,26)) for y in(156,196)]; d.polygon([(160,70),(182,70),(178,92),(164,92)],fill=(240,240,236)); d.ellipse([78,66,98,86],fill=(230,190,70)); return im
sv(tp(),"t_praes")
def tafel(a,b,m,n):
    im=Image.new("RGB",(420,220),(18,20,24)); d=D(im); d.rectangle([4,4,415,215],outline=(120,124,130),width=5); g=(255,190,40); d.text((112,44),"KÖLN",font=FT(40),fill=(255,90,70),anchor="mm"); d.text((308,44),"GÄSTE",font=FT(40),fill=(230,232,236),anchor="mm")
    d.text((112,122),str(a),font=FT(96),fill=g,anchor="mm"); d.text((210,116),":",font=FT(72),fill=g,anchor="mm"); d.text((308,122),str(b),font=FT(96),fill=g,anchor="mm"); d.text((210,194),m,font=FT(26),fill=(120,230,130),anchor="mm"); sv(im,n)
tafel(0,0,"12. MINUTE","s_00"); tafel(1,0,"31. MINUTE","s_10"); tafel(1,1,"58. MINUTE","s_11"); tafel(2,1,"90. MINUTE","s_21")
def fans(n,sd):   # eine Zuschauerreihe
    r=np.random.default_rng(sd); im=Image.new("RGB",(512,64),(40,36,44)); d=D(im)
    for i in range(26):
        x=i*20+int(r.integers(-3,4)); c=[(200,30,28),(232,230,224),(150,24,28),(70,76,96),(200,30,28)][r.integers(0,5)]; h=[(224,176,148),(206,154,124),(236,190,164)][r.integers(0,3)]; d.ellipse([x-1,30,x+19,80],fill=c); d.ellipse([x+3,12,x+15,28],fill=h); d.rectangle([x+3,9,x+15,16],fill=[(70,48,32),(30,26,24),(170,130,80),(204,30,28)][r.integers(0,4)])
        if r.random()<.45: d.rectangle([x+1,28,x+17,33],fill=(236,232,224)); [d.rectangle([x+1+k*6,28,x+3+k*6,33],fill=(204,30,28)) for k in range(3)]
    sv(im,n)
for i in range(4): fans(f"fans{i}",i)
def rasen(): im=Image.new("RGB",(128,128)); d=D(im); [d.rectangle([0,y,128,y+32],fill=(62,128,54) if y%64 else (76,146,62)) for y in range(0,128,32)]; return noise(im,8,4)
sv(rasen(),"rasen")
def tuer(t,n,bg,fg):
    im=Image.new("RGB",(260,80),bg); d=D(im); d.rectangle([3,3,256,76],outline=fg,width=4); d.text((130,40),t,font=FT(34),fill=fg,anchor="mm"); sv(noise(im,3,1),n)
tuer("KABINEN →","s_kab",(236,232,222),(180,28,26)); tuer("HAUPTHAHN","s_haupt",(244,204,40),(20,18,16)); tuer("EHRENGÄSTE","s_ehren",(30,34,60),(226,186,80))
def netz(): im=Image.new("RGB",(64,64),(50,52,56)); d=D(im); [d.line([(x,0),(x,64)],fill=(130,132,136)) for x in range(0,64,5)]; [d.line([(0,x),(64,x)],fill=(130,132,136)) for x in range(0,64,5)]; return im
sv(netz(),"gitter")
def rech():
    im=Image.new("RGB",(180,200),(246,244,236)); d=D(im); d.text((90,18),"RECHNUNG",font=FT(20),fill=(30,30,40),anchor="mm")
    [d.text((8,y),a,font=FT(13),fill=(40,40,60),anchor="lm") or d.text((172,y),b,font=FT(13),fill=(40,40,60),anchor="rm") for a,b,y in(("Rohr","50",52),("Wasser","5950",80),("Zwei Tore","2000",108))]; d.line([(8,130),(172,130)],fill=(40,40,40),width=2); d.text((172,162),"8000 €",font=FT(28),fill=(190,30,20),anchor="rm"); return im
sv(rech(),"rechnungS")
def zed(): im=Image.new("RGB",(120,90),(250,240,170)); d=D(im); d.text((60,30),"Rohrbruch",font=FT(15),fill=(40,40,90),anchor="mm"); d.text((60,60),"STADION",font=FT(18),fill=(190,30,20),anchor="mm"); return im
sv(zed(),"zettelS")
for k in("jupp","praes"):
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[151][0]*w,p[151][1]*h
    if k=="praes": x,y=p[50][0]*w,p[50][1]*h
    else: x,y=p[10][0]*w,p[10][1]*h+30   # Jupp: Stirn, weil Backen rot und Kinn baertig
    a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); [sv(Image.fromarray(np.clip(m*f+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),n) for f,n in((.92,"neck_"+k),(.96,"haut_"+k))]
print("ok")
