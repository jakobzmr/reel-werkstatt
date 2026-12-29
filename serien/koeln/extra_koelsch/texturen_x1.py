# texturen_x1.py ORDNER : Zusatztexturen fuer "Koelsch us dem Hahn", alles selbst gezeichnet
import sys,os,shutil
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(rblau=(44,96,176),rgold=(222,166,44),schaum=(252,248,236),klar=(196,226,238),emaille=(236,234,226),kueche=(206,214,176)).items(): un(n,c)
def schild(t,n,bg,fg,w=300):
    im=Image.new("RGB",(w,80),bg); d=D(im); d.rectangle([3,3,w-4,76],outline=fg,width=4); d.text((w/2,40),t,font=FT(38),fill=fg,anchor="mm"); sv(noise(im,3,1),n)
schild("WASSER","s_wasser",(34,84,164),(240,244,250)); schild("KÖLSCH","s_koelsch",(214,158,36),(60,24,10))
def fl():   # Kuechenfliesen mit Zierreihe
    im=Image.new("RGB",(256,256),(214,204,184)); d=D(im)
    for j in range(8):
        for i in range(8): c=int(R.integers(-6,7)); d.rectangle([i*32+1,j*32+1,i*32+30,j*32+30],fill=(238+c,230+c,208+c) if j!=2 else ((196+c,120,60) if i%2 else (238+c,214+c,150)))
    return noise(im,4,2)
sv(fl(),"kfliese")
def tpz():   # Pascal: Duesseldorfer Sakko, rosa Hemd, Tuch
    im=noise(Image.new("RGB",(256,256),(32,44,80)),5,2); d=D(im); d.polygon([(92,0),(164,0),(128,150)],fill=(238,186,200)); d.line([(92,0),(128,150)],fill=(16,22,44),width=6); d.line([(164,0),(128,150)],fill=(16,22,44),width=6); d.polygon([(100,0),(156,0),(140,40),(128,52),(116,40)],fill=(210,186,120)); [d.ellipse([124,y,133,y+9],fill=(220,190,90)) for y in(170,206)]; d.polygon([(158,76),(184,76),(178,96),(164,94)],fill=(238,186,200)); return im
sv(tpz(),"t_pascalz")
def rech():
    im=Image.new("RGB",(180,200),(246,244,236)); d=D(im); d.text((90,18),"ANGEBOT",font=FT(20),fill=(30,30,40),anchor="mm")
    [d.text((8,y),a,font=FT(13),fill=(40,40,60),anchor="lm") or d.text((172,y),b,font=FT(13),fill=(40,40,60),anchor="rm") for a,b,y in(("Zurückbauen","100 €",58),("So lassen","2000 €",92))]; d.rectangle([3,78,176,106],outline=(190,30,20),width=3); d.line([(8,130),(172,130)],fill=(40,40,40),width=2); d.text((90,162),"PROST!",font=FT(30),fill=(190,30,20),anchor="mm"); return im
sv(rech(),"rechnungX")
import pathlib
for e in(".png",".json","_lo.png"): shutil.copy("pascal"+e,"pascalz"+e)
t=[p for p in pathlib.Path(".").rglob("neck_pascal.png")]; [shutil.copy(p,p.with_name("neck_pascalz.png")) for p in t]; print("ok",t)
