# texturen_f7.py ORDNER (nach texturen_f6.py): Zusatztexturen fuer "Wo Sie schon mal da sind", alles selbst gezeichnet
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z)
for n,c in dict(w_rinde=(112,76,48),w_laub=(70,138,62),w_laubH=(104,168,74),w_schw=(28,26,28),w_elf=(246,240,222),w_klav=(74,42,26),w_vorh=(168,28,40),w_buehne=(176,124,74),w_sonne=(250,208,60),w_creme=(250,236,214),w_erdb=(230,60,80),w_flamme=(255,206,80),w_wickel=(240,150,186),w_wickelB=(120,190,226),w_schlaf=(244,214,120),w_brand=(60,40,28)).items(): un(n,c)
def strick(g,a,b):   # Norwegerpulli
    im=Image.new("RGB",(256,256),g); d=D(im)
    for y in range(0,256,8):
        for x in range(0,256,8): d.line([(x,y),(x+4,y+6),(x+8,y)],fill=tuple(int(v*.88) for v in g),width=2)
    for y in(40,150): d.rectangle([0,y,256,y+6],fill=a); d.rectangle([0,y+62,256,y+68],fill=a); [d.polygon([(x+16,y+12),(x+28,y+34),(x+16,y+56),(x+4,y+34)],fill=(a,b)[x//32%2]) for x in range(0,256,32)]
    return im
sv(strick((176,40,44),(250,246,236),(40,90,60)),"w_strick1"); sv(strick((36,76,120),(250,246,236),(230,180,60)),"w_strick2"); sv(strick((52,110,66),(250,246,236),(200,50,50)),"w_strick3")
for i in(1,2,3): sv(Image.open(f"t/w_strick{i}.png").crop((0,108,64,148)).resize((64,64)),f"w_arm{i}")
def schuerze():   # Willis Hemd mit Blumenschuerze
    im=Image.open("t/t_willi.png").convert("RGB"); d=D(im); d.polygon([(92,46),(164,46),(176,120),(206,140),(206,256),(50,256),(50,140),(80,120)],fill=(252,238,240)); r=np.random.default_rng(3)
    for _ in range(46):
        x,y=int(r.integers(54,200)),int(r.integers(52,250))
        if y<130 and not 94<x<162: continue
        c=((224,80,120),(240,170,60),(110,150,220))[int(r.integers(3))]; [d.ellipse([x+5*np.cos(a)-3,y+5*np.sin(a)-3,x+5*np.cos(a)+3,y+5*np.sin(a)+3],fill=c) for a in np.linspace(0,5,5)]; d.ellipse([x-2,y-2,x+2,y+2],fill=(250,220,80))
    d.line([(92,46),(104,0)],fill=(224,80,120),width=7); d.line([(164,46),(152,0)],fill=(224,80,120),width=7); d.line([(50,140),(0,132)],fill=(224,80,120),width=7); d.line([(206,140),(256,132)],fill=(224,80,120),width=7); return im
sv(schuerze(),"w_schuerze")
def rinde():
    im=noise(Image.new("RGB",(256,256),(112,76,48)),10,2); d=D(im); r=np.random.default_rng(5); [d.line([(x,y),(x+int(r.integers(-4,5)),y+int(r.integers(20,60)))],fill=(76,48,30),width=3) for x in range(4,256,13) for y in range(0,256,50)]; d.ellipse([104,110,152,160],fill=(76,48,30)); d.ellipse([114,120,142,150],fill=(44,28,20)); return im
sv(rinde(),"w_baum"); sv(rinde().crop((0,0,64,64)),"w_rindeA")
def tap():   # Blumentapete
    im=Image.new("RGB",(128,128),(236,214,170)); d=D(im); [d.rectangle([x,0,x+5,128],fill=(226,196,146)) for x in range(0,128,32)]
    for x,y in((18,24),(50,88),(82,24),(114,88)): [d.ellipse([x+7*np.cos(a)-5,y+7*np.sin(a)-5,x+7*np.cos(a)+5,y+7*np.sin(a)+5],fill=(206,110,90)) for a in np.linspace(0,5,5)]; d.ellipse([x-4,y-4,x+4,y+4],fill=(240,200,90)); d.line([(x,y+12),(x+3,y+30)],fill=(110,140,80),width=3)
    return noise(im,3,1)
sv(tap(),"w_tapete")
def tap2():
    im=Image.new("RGB",(128,128),(168,196,182)); d=D(im); [d.polygon([(x+16,y),(x+30,y+16),(x+16,y+32),(x+2,y+16)],outline=(140,170,156),width=3) for x in range(0,128,32) for y in range(0,128,32)]; return noise(im,3,1)
sv(tap2(),"w_tapete2")
def liste():
    im=Image.new("RGB",(160,320),(252,248,232)); d=D(im); [d.text((12,12+i*30),z,font=FT(17),fill=(40,50,110)) for i,z in enumerate(("1. Hahn","2. Birne","3. Katze","4. Klavier","5. Bügeln","6. Füße","7. Locken","8. Theater","9. Foto","10. Hahn?"))]; return im
sv(liste(),"w_liste")
def schulwand():
    im=Image.new("RGB",(256,256),(120,190,230)); d=D(im); d.ellipse([170,20,236,86],fill=(250,210,60)); [d.ellipse([x,y,x+50,y+24],fill=(250,250,250)) for x,y in((20,40),(46,30),(96,70))]; d.ellipse([-60,160,150,320],fill=(90,160,80)); d.ellipse([110,180,320,340],fill=(110,178,90)); return noise(im,4,2)
sv(schulwand(),"w_kulisse")
def sch(n,wh,zl,bg,rand):
    im=Image.new("RGB",wh,bg); d=D(im); d.rectangle([2,2,wh[0]-3,wh[1]-3],outline=rand,width=5); [d.text((x,y),t,font=FT(s),fill=c,anchor="mm") for x,y,t,s,c in zl]; sv(noise(im,3,1),n)
K=(28,24,22); Ro=(190,26,26); We=(250,248,240)
sch("w_s_schule",(320,70),[(160,35,"SCHULTHEATER 2002",23,Ro)],We,(40,90,60)); sch("w_s_torte",(120,60),[(60,30,"80",38,Ro)],We,Ro); sch("w_s_plan",(200,120),[(100,28,"DER WALD",26,K),(100,64,"Baum: krank",22,Ro),(100,94,"Ersatz: CAN",22,K)],We,K)
def fotohg():
    im=Image.new("RGB",(128,128),(120,92,76)); d=D(im); r=np.random.default_rng(2); [d.ellipse([x-26,y-20,x+26,y+20],fill=(120+k,92+k,76+k)) for x,y,k in zip(r.integers(0,128,40),r.integers(0,128,40),r.integers(-16,26,40))]; return im.filter(ImageFilter.GaussianBlur(7))
from PIL import ImageFilter
sv(fotohg(),"w_fotohg"); sv(noise(Image.new("RGB",(64,64),(200,206,206)),3,1),"w_spuele"); print("ok")
