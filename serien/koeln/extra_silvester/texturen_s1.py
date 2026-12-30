# texturen_s1.py (im Ordner mit t/ und Gesichtern): Zusatztexturen fuer "Silvester 1999", alles selbst gezeichnet
import sys,os,shutil
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); FS=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",z)
for n,c in dict(pferd=(134,84,48),pferdD=(92,56,32),maehne=(40,28,22),blesse=(236,226,210),nuester=(74,50,44),bart=(196,192,184),zylinder=(34,30,34),band=(120,30,36),frack=(52,44,48),leinen=(222,208,178),tweed=(112,92,70),bluse=(232,222,204),rock00=(70,48,60),gaslicht=(255,214,120),strohhut=(214,180,110),lila00=(118,84,130),federn=(240,236,230),konf1=(240,70,70),konf2=(70,170,240),konf3=(250,210,50),konf4=(90,200,110),funkeG=(255,220,90),funkeR=(255,90,90),funkeB=(110,170,255),funkeW=(255,255,240),sekt=(246,224,150),sektfl=(30,70,44),rauchd=(92,90,92)).items(): un(n,c)
def tap():   # gestreifte Tapete von 1900
    im=Image.new("RGB",(256,256),(126,84,62)); d=D(im)
    for x in range(0,256,64): d.rectangle([x,0,x+26,256],fill=(146,102,74)); [d.polygon([(x+45,y),(x+53,y+12),(x+45,y+24),(x+37,y+12)],fill=(176,134,84)) for y in range(4,256,42)]
    return noise(im,6,2)
sv(tap(),"tapete00")
def mon(a,b,f,n):
    im=Image.new("RGB",(200,150),(10,24,16)); d=D(im); [d.line([(0,y),(200,y)],fill=(14,34,22)) for y in range(0,150,4)]; d.text((100,48),a,font=FT(30),fill=f,anchor="mm"); d.text((100,96),b,font=FT(40),fill=f,anchor="mm"); d.rectangle([4,4,195,145],outline=f,width=3); sv(im,n)
mon("31.12.99","23:59",(110,255,140),"mon99"); mon("ACHTUNG","23:59",(255,80,60),"mon99r"); mon("01.01.00","1900 ?!",(255,80,60),"mon00"); mon("01.01.00","00:01",(110,255,140),"mon2000")
def kal(m,t,j,n,alt=0):
    im=Image.new("RGB",(180,180),(250,248,240) if not alt else (226,206,164)); d=D(im); d.rectangle([0,0,180,48],fill=(196,34,30) if not alt else (92,40,30)); d.text((90,24),m,font=(FT if not alt else FS)(22),fill=(255,255,255),anchor="mm"); d.text((90,96),t,font=(FT if not alt else FS)(72),fill=(24,22,26),anchor="mm"); d.text((90,156),j,font=(FT if not alt else FS)(34),fill=(196,34,30) if not alt else (92,40,30),anchor="mm"); sv(im,n)
kal("DEZEMBER","31","1999","kal99"); kal("JANUAR","1","2000","kal2000"); kal("JANUAR","1","1900","kal1900",1)
def schild():
    im=noise(Image.new("RGB",(300,150),(58,38,28)),6,2); d=D(im); d.rectangle([5,5,294,144],outline=(214,176,96),width=5); d.text((150,48),"PÜTZ & SOHN",font=FS(34),fill=(230,196,116),anchor="mm"); d.text((150,88),"Eimer · Pumpen · Öfen",font=FS(18),fill=(230,196,116),anchor="mm"); d.text((150,118),"Cöln 1900",font=FS(20),fill=(230,196,116),anchor="mm"); return im
sv(schild(),"schild00")
def pf():
    im=Image.new("RGB",(200,90),(34,84,58)); d=D(im); d.rectangle([4,4,195,85],outline=(244,212,60),width=5); d.text((100,45),"PÜTZ",font=FT(48),fill=(244,212,60),anchor="mm"); return im
sv(pf(),"decke_pf")
def hemd(gr,n,weste=None,kragen=None,knoepfe=(214,176,96)):
    im=noise(Image.new("RGB",(256,256),gr),6,3); d=D(im)
    if weste: d.polygon([(70,0),(110,0),(128,70),(146,0),(186,0),(186,256),(70,256)],fill=weste); im=noise(im,5,2); d=D(im); [d.ellipse([125,y,132,y+7],fill=knoepfe) for y in range(84,250,30)]
    if kragen: d.polygon([(96,0),(160,0),(128,64)],fill=kragen)
    return im,d
im,d=hemd((52,44,48),"",(128,60,54),(240,236,226)); d.polygon([(112,14),(144,14),(136,34),(144,54),(112,54),(120,34)],fill=(26,22,28)); d.arc([128,100,182,150],20,170,fill=(230,190,90),width=4); sv(im,"t_willi00")
im,d=hemd((222,208,178),"",(112,92,70),(222,208,178)); d.rectangle([104,0,152,16],fill=(170,50,44)); sv(im,"t_dragan00")
im,d=hemd((232,222,204),""); [d.line([(x,30),(x,256)],fill=(208,194,170),width=2) for x in range(70,190,12)]; d.rectangle([88,0,168,26],fill=(246,240,226)); d.ellipse([116,14,140,42],fill=(120,40,60),outline=(214,176,96),width=4); sv(im,"t_marlies00")
im,d=hemd((118,84,130),""); [d.ellipse([124,y,132,y+8],fill=(236,226,240)) for y in range(40,250,22)]; d.rectangle([84,0,172,30],fill=(240,232,240)); [d.ellipse([84+i*11-6,24,84+i*11+6,36],fill=(240,232,240)) for i in range(9)]; sv(im,"t_frau_schmitz00")
def kopie(a,b,russ=0,t=None):
    for e in(".json",): shutil.copy(a+e,b+e)
    for e in(".png","_lo.png"):
        im=Image.open(a+e)
        if russ:
            A=np.asarray(im.convert("RGBA")).astype(float).copy(); h,w=A.shape[:2]; g=np.random.default_rng(len(a)); m=np.asarray(Image.fromarray((g.random((9,9))*255).astype("uint8")).resize((w,h),3)).astype(float)/255; m=np.clip((m-.47)*4,0,1)*.62; yy,xx=np.mgrid[0:h,0:w]; J=json.load(open(a+".json"))["p"]
            for i in(33,133,263,362,13,14): m*=1-np.exp(-(((xx/w-J[i][0])/.05)**2+((yy/h-J[i][1])/.035)**2))
            bg=np.abs(A[...,:3]-np.median(A[:20,:20,:3].reshape(-1,3),0)).max(-1)<18 if e==".png" else np.zeros((h,w),bool); m[bg]=0; A[...,:3]=A[...,:3]*(1-m[...,None])+np.array([34,30,30])*m[...,None]; im=Image.fromarray(A.astype("uint8"),"RGBA").convert(im.mode)
        im.save(b+e)
    shutil.copy(f"t/neck_{a}.png",f"t/neck_{b}.png")
    if t: shutil.copy(f"t/t_{t}.png",f"t/t_{b}.png")
for k in("willi","marlies","dragan"): kopie(k,k+"00"); kopie(k,k+"R",1,k)
kopie("frau_schmitz","frau_schmitz00"); print("ok")
