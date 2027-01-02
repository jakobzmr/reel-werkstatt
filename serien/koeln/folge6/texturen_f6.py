# texturen_f6.py (nach texturen_f5.py und texturen_dicht.py im Ordner mit t/ und Gesichtern): Zusatztexturen fuer "Die Hochzeit", alles selbst gezeichnet
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(k_stein=(214,206,190),k_saeule=(226,220,206),k_gold=(222,178,64),k_bank=(112,70,40),k_altar=(240,238,230),k_talar=(36,34,40),k_teppich=(168,30,40),k_wachs=(250,244,222),k_rosa=(240,170,190),k_schleier=(252,250,248),k_orgel=(196,200,206),k_erdw=(120,104,88),k_erdb=(92,76,60),k_flamme=(255,214,90),k_gummi=(40,40,44)).items(): un(n,c)
H_={}
for k in("pfarrer","braut","braeutigam"):
    J=json.load(open(k+".json")); im=Image.open(k+".png").convert("RGB"); p=J["p"]; w,h=im.size; x,y=p[50][0]*w,p[50][1]*h   # Wangenfarbe, nicht Kinn: Kragen und Bart stoeren sonst
    a=np.asarray(im.crop((int(x-14),int(y-8),int(x+14),int(y+20))).resize((32,32),1)).astype(float); m=np.median(a,(0,1)); H_[k]=tuple(int(v*.95) for v in m)
    [sv(Image.fromarray(np.clip(m*f+R.normal(0,5,(32,32,1)),0,255).astype("uint8")),n) for f,n in((.92,"neck_"+k),(.95,"haut_"+k))]
def tpf():   # schwarzer Talar, weisser Kragen, goldene Stola
    im=noise(Image.new("RGB",(256,256),(38,36,42)),4,2); d=D(im); d.rectangle([108,0,148,16],fill=(246,246,240)); [d.rectangle([x,0,x+22,256],fill=(226,186,72)) or d.line([(x+3,0),(x+3,256)],fill=(160,40,40),width=3) or d.rectangle([x+8,90,x+13,130],fill=(160,40,40)) or d.rectangle([x+2,102,x+19,108],fill=(160,40,40)) for x in(74,160)]; [d.ellipse([125,y,131,y+6],fill=(90,88,94)) for y in range(30,250,24)]; return im
sv(tpf(),"t_pfarrer")
def tbr():   # Brautkleid mit Spitze und Perlen
    im=noise(Image.new("RGB",(256,256),(250,248,244)),3,2); d=D(im); d.pieslice([80,-70,176,62],0,180,fill=H_["braut"]); [d.ellipse([128+50*np.cos(a)-6,-4+66*np.sin(a)-6,128+50*np.cos(a)+6,-4+66*np.sin(a)+6],fill=(226,222,216),outline=(200,194,186)) for a in np.linspace(0,np.pi,17)]; [d.ellipse([128+34*np.cos(a)-3,2+30*np.sin(a)-3,128+34*np.cos(a)+3,2+30*np.sin(a)+3],fill=(255,255,255),outline=(190,186,180)) for a in np.linspace(0,np.pi,15)]; [d.ellipse([x-4+(y//20%2)*12,y-4,x+4+(y//20%2)*12,y+4],outline=(222,216,208),width=2) for x in range(0,256,24) for y in range(90,250,20)]; return im
sv(tbr(),"t_braut")
def tbg():   # hellgrauer Anzug, rosa Krawatte, Anstecker
    im=noise(Image.new("RGB",(256,256),(150,156,168)),5,2); d=D(im); d.polygon([(96,0),(160,0),(128,120)],fill=(250,250,250)); d.polygon([(120,0),(136,0),(141,70),(128,92),(115,70)],fill=(226,96,140)); d.polygon([(96,0),(84,30),(128,132),(126,110)],fill=(120,126,140)); d.polygon([(160,0),(172,30),(128,132),(130,110)],fill=(120,126,140)); [d.ellipse([124,y,132,y+8],fill=(60,62,70)) for y in(150,186)]; d.ellipse([172,58,190,76],fill=(250,250,250)); d.ellipse([177,63,185,71],fill=(240,200,60)); return im
sv(tbg(),"t_braeutigam"); sv(tbg().crop((0,140,80,256)),"k_anzug")
def glas(n,cs,mitte):   # Bleiglasfenster
    r=np.random.default_rng(len(n)+cs[0][0]); im=Image.new("RGB",(128,256),(30,28,34)); d=D(im)
    for y in range(6,250,30):
        for x in range(6,120,24): c=cs[int(r.integers(len(cs)))]; d.polygon([(x+1,y+1),(x+22,y+1+int(r.integers(6))),(x+21,y+27),(x+1,y+25)],fill=c)
    d.ellipse([24,64,104,144],fill=(30,28,34)); d.ellipse([28,68,100,140],fill=(250,222,120)); mitte(d); im.save("t/"+n+".png")
def fisch(d): d.ellipse([40,90,80,118],fill=(40,90,170)); d.polygon([(76,104),(92,90),(92,118)],fill=(40,90,170)); d.ellipse([48,98,53,103],fill=(255,255,255))
def dom(d): [d.polygon([(x,128),(x+7,78),(x+14,128)],fill=(60,50,60)) for x in(48,66)]; d.rectangle([48,112,80,130],fill=(60,50,60))
def hahn_(d): d.rectangle([46,92,80,102],fill=(150,60,40)); d.rectangle([44,92,54,116],fill=(150,60,40)); d.rectangle([60,82,66,94],fill=(150,60,40)); d.rectangle([52,78,74,84],fill=(190,30,30)); d.ellipse([45,119,53,131],fill=(60,140,210))
C1=[(60,110,200),(200,50,60),(70,160,110),(230,180,60),(130,70,160)]; C2=[(210,70,60),(50,130,190),(240,190,70),(90,170,120)]; C3=[(80,60,170),(50,150,170),(220,90,110),(240,200,90)]
glas("k_glas1",C1,fisch); glas("k_glas2",C2,dom); glas("k_glas3",C3,hahn_)
def boden():
    im=Image.new("RGB",(128,128),(198,190,176)); d=D(im); [d.rectangle([x*32,y*32,x*32+31,y*32+31],fill=((206,198,184),(140,120,108))[(x+y)%2],outline=(110,98,88)) for x in range(4) for y in range(4)]; return noise(im,6,2)
sv(boden(),"k_boden")
def sch(n,wh,zl,bg,rand):
    im=Image.new("RGB",wh,bg); d=D(im); d.rectangle([2,2,wh[0]-3,wh[1]-3],outline=rand,width=5); [d.text((x,y),t,font=FT(s),fill=c,anchor="mm") for x,y,t,s,c in zl]; sv(noise(im,3,1),n)
K=(28,24,22); Ro=(190,26,26); We=(250,248,240); Go=(240,200,90)
sch("k_lieder",(150,230),[(75,28,"LIEDER",26,We),(75,78,"47 11",38,We),(75,130,"11 11",38,We),(75,182,"0221",38,We)],(70,44,28),Go)
sch("k_rauch",(220,140),[(110,36,"RAUCHEN",32,Ro),(110,76,"nur für",28,K),(110,112,"Weihrauch",30,K)],We,Ro)
sch("k_heute",(240,170),[(120,30,"HEUTE",34,K),(120,76,"14 Uhr Trauung",24,K),(120,110,"14 Uhr Rohrbruch",22,Ro),(120,144,"Bitte leise!",22,K)],We,(120,76,40))
sch("k_kollekte",(200,110),[(100,34,"FÜR DAS",26,K),(100,74,"NEUE ROHR",28,Ro)],Go,K)
sch("k_1743",(220,90),[(110,28,"ROHR ANNO",26,K),(110,62,"1743",34,Ro)],We,K)
sch("k_gruft",(240,130),[(120,36,"BITTE RUHE",32,K),(120,86,"hier wird geschlafen",19,K)],(190,184,170),K)
def duess():   # Ballonherz-Banner der Gaeste
    im=Image.new("RGB",(300,90),(250,248,244)); d=D(im); d.text((150,30),"JUST MARRIED",font=FT(30),fill=(200,50,90),anchor="mm"); d.text((150,66),"Sabine + Thorsten",font=FT(24),fill=(60,60,90),anchor="mm"); return im
sv(duess(),"k_banner"); print("ok")
