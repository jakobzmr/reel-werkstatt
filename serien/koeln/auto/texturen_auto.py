# texturen_auto.py ORDNER : Beschriftung und Teile fuer den Firmenwagen (Ford Transit, Bauform 1994 bis 2000), alles selbst gezeichnet
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/texturen.py").read().split("sv(leo(),")[0]; exec(q)
FT=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); W_=(236,236,228); G_=(28,84,54); Y_=(244,212,60); K=(26,26,28)
for n,c in dict(a_weiss=W_,a_plast=(52,54,56),a_glas=(44,58,70),a_glasH=(92,116,134),a_rost=(140,82,44),a_orange=(240,140,40),a_rot=(190,30,30),a_licht=(246,244,220),a_felge=(176,180,182),a_reifen=(30,30,32)).items(): un(n,c)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from logo import logo,schriftzug
def seite():
    im=noise(Image.new("RGB",(1040,392),W_),3,1); d=D(im); d.polygon([(0,300),(1040,262),(1040,318),(0,348)],fill=G_); d.polygon([(0,354),(1040,324),(1040,334),(0,364)],fill=Y_); s=schriftzug(1600,560).resize((720,252),1); im.paste(s,(180,18),s); d.text((560,311),"„Bei uns läuf et.“",font=FT(34),fill=Y_,anchor="mm"); [d.ellipse([x-22,y-8,x+22,y+8],fill=(150,90,50)) for x,y in((40,384),(960,380))]; return im
seite().save("t/a_seite.png")
lg=logo(); q=Image.new("RGB",(240,278),W_); l2=lg.resize((240,278),1); q.paste(l2,(0,0),l2); q.save("t/a_logo.png")
def heck():
    im=noise(Image.new("RGB",(256,256),W_),4,2); d=D(im); d.line([(128,0),(128,256)],fill=(90,92,90),width=3); [d.rectangle([x,16,x+92,92],fill=(44,58,70),outline=K,width=4) for x in(20,144)]; d.text((128,126),"PÜTZ & SOHN",font=FT(25),fill=G_,anchor="mm"); d.rectangle([0,146,256,172],fill=G_); d.text((190,206),"TRANSIT",font=FT(20),fill=K,anchor="mm"); d.text((54,206),"FORD",font=FT(20),fill=(30,60,130),anchor="mm"); d.text((66,236),"wasch misch",font=FT(15),fill=(150,140,120),anchor="mm"); return im
sv(heck(),"a_heck")
def grill():
    im=Image.new("RGB",(160,64),W_); d=D(im); d.ellipse([2,4,157,60],fill=K); [d.line([(14,y),(146,y)],fill=(70,72,74),width=2) for y in range(14,54,8)]; d.ellipse([52,18,108,46],fill=(30,60,140),outline=(220,224,230),width=3); d.text((80,31),"Ford",font=FT(18),fill=(240,242,246),anchor="mm"); return im
grill().save("t/a_grill.png")
def kenn(t="K·ÖLN 11"): im=Image.new("RGB",(200,48),(248,248,244)); d=D(im); d.rectangle([0,0,199,47],outline=K,width=3); d.rectangle([3,3,22,44],fill=(30,60,150)); d.text((112,25),t,font=FT(32),fill=K,anchor="mm"); im.save("t/a_kenn.png")
kenn(); print("ok")
