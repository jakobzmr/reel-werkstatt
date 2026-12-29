# texturen_f5.py (im Ordner mit t/ und Gesichtern): Zusatztexturen fuer "Die Badewanne", alles selbst gezeichnet
import sys,os,shutil
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(schaum=(246,250,254),wanneW=(216,220,222),badew=(128,192,214),welleB=(92,164,196),staub=(206,196,178),haube=(236,120,160),ente=(250,206,40),tuerkis=(60,178,176),bettw=(196,60,84),kissen=(244,232,236),praxisw=(206,224,214),kittel=(238,240,242),suppe=(214,120,40),beton2=(150,148,142),lampe=(255,236,190)).items(): un(n,c)
for k in("krause","helga","lindlar","nachbar"):
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[151][0]*w,p[151][1]*h
    a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); [sv(Image.fromarray(np.clip(m*f+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),n) for f,n in((.92,"neck_"+k),(.95,"haut_"+k))]
    globals()["h_"+k]=tuple(int(v*.95) for v in m)
def tkr():   # nackter Oberkoerper
    im=noise(Image.new("RGB",(256,256),h_krause),5,3); d=D(im); s=tuple(int(v*.80) for v in h_krause); [d.ellipse([x,84,x+11,95],fill=(196,120,104)) for x in(86,160)]; d.arc([70,60,124,108],20,160,fill=s,width=3); d.arc([134,60,188,108],20,160,fill=s,width=3)
    for i in range(60): x=128+int(R.normal(0,15)); y=60+int(R.uniform(0,50)); d.line([(x,y),(x+3,y+5)],fill=(150,104,76))
    return im
sv(tkr(),"t_krause")
def the():   # Nachthemd mit Spitze
    im=noise(Image.new("RGB",(256,256),(196,72,120)),5,2); d=D(im); d.polygon([(88,0),(168,0),(128,60)],fill=h_helga); [d.ellipse([88+i*4-5,i*6-5,88+i*4+5,i*6+5],fill=(250,226,236)) for i in range(11)]; [d.ellipse([168-i*4-5,i*6-5,168-i*4+5,i*6+5],fill=(250,226,236)) for i in range(11)]; return im
sv(the(),"t_helga")
def tna():   # Feinripp, Goldkette
    im=noise(Image.new("RGB",(256,256),(236,234,226)),4,2); d=D(im); [d.line([(x,0),(x,256)],fill=(218,216,208)) for x in range(0,256,5)]; d.pieslice([84,-60,172,70],0,180,fill=h_nachbar); [d.ellipse([128+30*np.cos(a)-4,4+44*np.sin(a)-4,128+30*np.cos(a)+4,4+44*np.sin(a)+4],fill=(226,180,60)) for a in np.linspace(0,np.pi,13)]; return im
sv(tna(),"t_nachbar")
def bm():   # Krauses Bademantel, blau gestreift, Monogramm
    im=Image.new("RGB",(256,256),(44,84,160)); d=D(im); [d.rectangle([x,0,x+13,256],fill=(226,232,240)) for x in range(0,256,32)]; im=noise(im,10,3); d=D(im); d.polygon([(90,0),(166,0),(128,120)],fill=h_nachbar); d.line([(88,0),(128,124)],fill=(250,250,250),width=14); d.line([(168,0),(128,124)],fill=(250,250,250),width=14); d.rectangle([140,84,212,118],fill=(250,250,250)); d.text((176,101),"M.K.",font=FT(24),fill=(190,30,20),anchor="mm"); return im
sv(bm(),"t_nachbarB"); sv(bm().crop((0,130,256,256)),"bmantel")
def tli():   # Arztkittel, Stethoskop
    im=noise(Image.new("RGB",(256,256),(240,242,244)),4,2); d=D(im); d.polygon([(96,0),(160,0),(128,90)],fill=(130,176,214)); d.line([(96,0),(128,96)],fill=(190,196,204),width=6); d.line([(160,0),(128,96)],fill=(190,196,204),width=6); d.line([(128,96),(128,256)],fill=(190,196,204),width=3)
    d.line([(92,0),(98,70),(112,120)],fill=(30,32,36),width=7); d.line([(164,0),(158,70),(112,120)],fill=(30,32,36),width=7); d.ellipse([100,112,126,138],fill=(170,174,182),outline=(60,62,66),width=3); d.rectangle([152,96,206,116],fill=(255,255,255),outline=(120,124,130)); d.text((179,106),"Dr. LINDLAR",font=FT(7),fill=(20,20,30),anchor="mm"); return im
sv(tli(),"t_lindlar")
def rosen():   # Schlafzimmertapete
    im=Image.new("RGB",(256,256),(232,198,190)); d=D(im); [d.ellipse([x+(y//64%2)*32-9,y-9,x+(y//64%2)*32+9,y+9],fill=(200,92,104)) or d.ellipse([x+(y//64%2)*32+7,y+6,x+(y//64%2)*32+15,y+14],fill=(110,150,96)) for x in range(16,270,64) for y in range(16,270,64)]; return noise(im,5,2)
sv(rosen(),"rosen")
def seh():
    im=Image.new("RGB",(120,180),(248,248,244)); d=D(im); [d.text((60,y),t,font=FT(z),fill=(20,20,24),anchor="mm") for t,z,y in(("A",44,28),("U T",32,68),("S C H",24,102),("P U T Z",16,130),("L I E G T",10,154))]; d.rectangle([1,1,118,178],outline=(120,124,130),width=2); return im
sv(seh(),"sehtafel")
def sch(t,n,bg=(244,204,40),fg=(20,18,16),w=300): im=Image.new("RGB",(w,80),bg); d=D(im); d.rectangle([3,3,w-4,76],outline=fg,width=4); d.text((w/2,40),t,font=FT(34),fill=fg,anchor="mm"); sv(noise(im,3,1),n)
sch("PRAXIS","s_praxis",(240,244,246),(30,90,130))
def rech():
    im=Image.new("RGB",(180,200),(246,244,236)); d=D(im); d.text((90,18),"RECHNUNG",font=FT(20),fill=(30,30,40),anchor="mm"); d.text((90,46),"Badewanne",font=FT(15),fill=(40,40,60),anchor="mm")
    [d.text((8,y),a,font=FT(15),fill=(40,40,60),anchor="lm") or d.text((172,y),b,font=FT(15),fill=(190,30,20),anchor="rm") for a,b,y in(("Runter","400 €",84),("Rauf","4000 €",118))]; d.line([(8,144),(172,144)],fill=(40,40,40),width=2); d.text((90,170),"Danke!",font=FT(20),fill=(40,40,60),anchor="mm"); return im
sv(rech(),"rechnungW")
for e in(".png",".json","_lo.png"): shutil.copy("nachbar"+e,"nachbarB"+e)
shutil.copy("t/neck_nachbar.png","t/neck_nachbarB.png"); print("ok")
