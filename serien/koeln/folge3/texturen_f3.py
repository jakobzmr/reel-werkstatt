# texturen_f3.py ORDNER : Zusatztexturen fuer "Auftrag in Duesseldorf" (nach texturen.py, _f1 und _f2), alles selbst gezeichnet
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(navy=(30,42,76),cord=(196,176,136),rosa=(236,190,196),bulliW=(226,224,214),bulliG=(34,92,62),asphalt=(92,92,94),wiese=(104,146,70),wasser=(112,166,196),glas=(70,92,104),gummi=(34,32,32),leitpf=(238,238,232),grueng=(60,104,54),fassH=(170,112,60),blumen=(220,90,120)).items(): un(n,c)
def tj():   # Blazer, rosa Hemd, Halstuch
    im=noise(Image.new("RGB",(256,256),(30,42,76)),6,3); d=D(im); d.polygon([(96,0),(160,0),(128,132)],fill=(240,204,208)); d.polygon([(104,0),(152,0),(140,44),(128,60),(116,44)],fill=(150,60,110)); [d.ellipse([x,y,x+5,y+5],fill=(236,200,120)) for x,y in((112,8),(126,14),(140,8),(120,28),(134,30))]; d.line([(96,0),(128,132)],fill=(16,24,48),width=5); d.line([(160,0),(128,132)],fill=(16,24,48),width=5); [d.ellipse([x,y,x+9,y+9],fill=(226,186,90)) for x in(112,138) for y in(150,184,218)]; d.polygon([(178,64),(204,60),(200,78),(180,80)],fill=(240,204,208)); return im
sv(tj(),"t_jansen")
def schild(n,w,h,bg,Z,rand):
    im=Image.new("RGB",(w,h),bg); d=D(im); d.rounded_rectangle([5,5,w-6,h-6],14,outline=rand,width=6); [d.text((w/2,y),t,font=FT(z),fill=c,anchor="mm") for t,y,z,c in Z]; sv(noise(im,3,1),n)
schild("s_ort",420,240,(250,204,20),[("Düsseldorf",104,62,(20,18,16)),("Landeshauptstadt",182,34,(20,18,16))],(20,18,16))
schild("s_jansen",200,110,(222,180,80),[("H. JANSEN",56,30,(60,36,20))],(130,90,30))
def seite():   # Bulli-Seite mit Firma
    im=noise(Image.new("RGB",(384,200),(226,224,214)),5,2); d=D(im); d.rectangle([0,104,384,200],fill=(34,92,62)); d.rectangle([0,98,384,106],fill=(244,212,60)); d.text((196,134),"PÜTZ & SOHN",font=FT(38),fill=(244,212,60),anchor="mm"); d.text((196,172),"Sanitär · Heizung · Köln",font=FT(20),fill=(236,234,222),anchor="mm"); return im
sv(seite(),"bulli")
def fl(a,f,n=4,b=0):
    im=Image.new("RGB",(128,128),f); d=D(im); s=128//n; [d.rectangle([i*s+1,j*s+1,i*s+s-2,j*s+s-2],fill=tuple(int(v+R.integers(-6,6)) for v in a(i,j))) for i in range(n) for j in range(n)]; return noise(im,4,2)
sv(fl(lambda i,j:(206,226,226),(150,176,178)),"bad_wand"); sv(fl(lambda i,j:(240,238,230) if (i+j)%2 else (60,110,120),(110,120,120)),"bad_boden"); sv(fl(lambda i,j:(206,226,226),(150,176,178),1),"kachel")
def asph(): im=noise(Image.new("RGB",(128,128),(92,92,94)),12,6); return im
sv(asph(),"asphalt")
def wiese(): im=noise(Image.new("RGB",(128,128),(104,146,70)),16,14); return im
sv(wiese(),"wiese")
def fassd(): im=Image.new("RGB",(256,128),(180,120,64)); d=D(im); [d.line([(x,0),(x,128)],fill=(120,74,38),width=2) for x in range(0,256,18)]; [d.rectangle([0,y,256,y+12],fill=(90,90,94)) for y in(12,104)]; d.ellipse([78,30,178,98],fill=(240,236,224),outline=(180,30,26),width=5); d.text((128,64),"KÖLSCH",font=FT(20),fill=(180,30,26),anchor="mm"); return noise(im,5,2)
sv(fassd(),"fassK"); sv(noise(Image.new("RGB",(64,64),(236,184,60)),5,2),"koelsch")
def rech():
    im=Image.new("RGB",(180,200),(246,244,236)); d=D(im); d.text((90,18),"RECHNUNG",font=FT(20),fill=(30,30,40),anchor="mm")
    [d.text((8,y),a,font=FT(11 if len(a)>15 else 13),fill=(40,40,60),anchor="lm") or d.text((172,y),b,font=FT(13),fill=(40,40,60),anchor="rm") for a,b,y in(("Rohr","100",52),("Auslandszoschlach","300",80),("Schmerzensjeld","500",108))]; d.line([(8,130),(172,130)],fill=(40,40,40),width=2); d.text((172,162),"900 €",font=FT(28),fill=(190,30,20),anchor="rm"); return im
sv(rech(),"rechnungJ")
def zed(): im=Image.new("RGB",(120,90),(250,240,170)); d=D(im); d.text((60,30),"Rohrbruch",font=FT(15),fill=(40,40,90),anchor="mm"); d.text((60,60),"DÜSSELDORF",font=FT(15),fill=(190,30,20),anchor="mm"); return im
sv(zed(),"zettelD")
def skyline():   # weit weg: flache Stadt mit schlankem Turm, erfunden
    im=Image.new("RGB",(512,96),(150,190,226)); d=D(im); x=0
    while x<512: w=int(R.integers(16,44)); h=int(R.integers(14,46)); d.rectangle([x,96-h,x+w,96],fill=(116,136,156)); x+=w
    d.rectangle([330,16,337,96],fill=(104,122,142)); d.ellipse([320,20,347,36],fill=(104,122,142)); d.line([(333,0),(333,20)],fill=(104,122,142),width=2); return noise(im,3,1)
sv(skyline(),"sky")
J=json.load(open("jansen.json")); im=Image.open("jansen.png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h
a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); sv(Image.fromarray(np.clip(m*.92+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),"neck_jansen")
print("ok")
