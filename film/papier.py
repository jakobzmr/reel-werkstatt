# papier.py: Zeitung von 2003 und Notizblock als Bilder
import os,random,math
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
G=os.environ["GAME"]; SB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; SR_="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F=lambda p,z:ImageFont.truetype(p,z); FR=G+"/UnifrakturCook-Bold.ttf"; HA=G+"/PatrickHand-Regular.ttf"; TI=(38,34,30)
def zeitung():
    W,H=900,1180; im=Image.new("RGB",(W,H),(232,226,208)); d=ImageDraw.Draw(im); c=W//2
    d.text((c,75),"Der Dorfbote",font=F(FR,112),fill=TI,anchor="mm"); d.line((40,145,W-40,145),fill=TI,width=5); d.text((50,172),"Dienstag, 14. Oktober 2003",font=F(SR_,30),fill=TI,anchor="lm"); d.text((W-50,172),"90 Cent",font=F(SR_,30),fill=TI,anchor="rm"); d.line((40,198,W-40,198),fill=TI,width=3)
    d.text((c,268),"FACHMANN WARNT",font=F(SB,72),fill=TI,anchor="mm"); d.text((c,362),"VOR SICH SELBST",font=F(SB,72),fill=(170,28,22),anchor="mm")
    d.text((c,434),"„Wer so baut, gehört in den Knast!“",font=F(SR_,44),fill=TI,anchor="mm")
    p=ImageOps.autocontrast(Image.open(G+"/krause.png").convert("L")); p=ImageOps.fit(p,(500,520)); a=Image.new("RGB",(500,520),(214,207,188)); b=ImageDraw.Draw(a)
    for y in range(0,520,6):
        for x in range(0,500,6): r=(1-p.getpixel((x,y))/255)**.8*4.6; b.ellipse((x+3-r,y+3-r,x+3+r,y+3+r),fill=(40,36,32))
    im.paste(a,(45,480)); d.rectangle((45,480,545,1000),outline=TI,width=4); d.text((50,1028),"Küchenbauer Krause, sauer auf Krause",font=F(SR_,29),fill=TI,anchor="lm")
    R=random.Random(2)
    def sp(x0,x1,y0,y1):
        y=y0
        while y<y1: d.line((x0,y,x1-(R.randint(0,60) if R.random()<.2 else 0),y),fill=(120,112,100),width=5); y+=17
    sp(575,W-45,490,760); d.rectangle((575,785,W-45,1000),outline=TI,width=4); d.text(((575+W-45)//2,830),"SCHULNOTE",font=F(SB,32),fill=TI,anchor="mm"); d.text(((575+W-45)//2,920),"SECHS",font=F(SB,60),fill=(170,28,22),anchor="mm"); sp(45,W-45,1070,1150); return im
def blatt(note,tx,n,stift=True):
    W,H=640,900; im=Image.new("RGB",(W,H),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(190,H-20,74): d.line((20,y,W-20,y),fill=(168,196,222),width=3)
    d.line((92,70,92,H),fill=(226,130,130),width=3); d.rectangle((0,0,W,62),fill=(176,38,32))
    for x in range(34,W,48): d.ellipse((x-9,34,x+9,52),fill=(40,30,28)); d.rounded_rectangle((x-5,-10,x+5,44),5,fill=(190,190,196))
    f=F(HA,66); b=(28,44,120); d.text((112,184),"Leserbrief",font=f,fill=b,anchor="ls"); d.line((112,196,360,196),fill=b,width=5)
    L=[]; 
    if note: L.append(note)
    c=""
    for w in tx.split():
        if d.textlength((c+" "+w).strip(),font=f)>W-150: L.append(c); c=w
        else: c=(c+" "+w).strip()
    if c: L.append(c)
    y=258; e=None
    for i,z in enumerate(L):
        q=z[:max(0,n)]; n-=len(z); rot=i==0 and note
        if q: d.text((112,y+0),q,font=f,fill=(190,30,26) if rot else b,anchor="ls"); e=(112+d.textlength(q,font=f),y)
        y+=74
    if stift:
        x,y=e or (112,258); x+=8; d.polygon([(x,y),(x+44,y+22),(x+26,y+44)],fill=(236,206,160)); d.polygon([(x,y),(x+16,y+9),(x+10,y+17)],fill=(30,40,110)); d.polygon([(x+44,y+22),(x+26,y+44),(x+330,y+290),(x+348,y+268)],fill=(240,176,30),outline=(120,80,20))
    return im
def bogen(l,tx,n):   # Personalbogen mit roter Handschrift
    W,H=700,860; im=Image.new("RGB",(W,H),(250,247,238)); d=ImageDraw.Draw(im); d.rectangle((0,0,W-1,H-1),outline=(150,140,120),width=4); d.rectangle((0,0,W,110),fill=(255,122,28)); d.text((W//2,56),"PERSONALBOGEN",font=F(SB,54),fill=(255,255,255),anchor="mm")
    b=(28,44,120); r=(196,26,22); d.text((50,190),"Name:",font=F(SB,38),fill=TI,anchor="ls"); d.text((230,190),"Marek",font=F(HA,72),fill=b,anchor="ls"); d.line((50,206,W-50,206),fill=(120,112,100),width=3)
    d.text((50,330),l,font=F(SB,48),fill=TI,anchor="ls"); d.line((50,350,W-50,350),fill=(120,112,100),width=3); f=F(HA,104); y=480; e=(50,480)
    for z in tx.split("|"):
        q=z[:max(0,n)]; n-=len(z)
        if q: d.text((50,y),q,font=f,fill=r,anchor="ls"); e=(50+d.textlength(q,font=f),y)
        y+=112
    for yy in range(700,820,40): d.line((50,yy,W-50,yy),fill=(200,194,180),width=3)
    x,y=e; x+=8; d.polygon([(x,y),(x+44,y+22),(x+26,y+44)],fill=(236,206,160)); d.polygon([(x,y),(x+16,y+9),(x+10,y+17)],fill=r); d.polygon([(x+44,y+22),(x+26,y+44),(x+330,y+290),(x+348,y+268)],fill=(200,40,34),outline=(110,20,20))
    return im
def rechnung(u):   # Rechnung vom Baumarkt, Posten erscheinen nacheinander
    W,H=700,900; im=Image.new("RGB",(W,H),(250,249,244)); d=ImageDraw.Draw(im); d.rectangle((0,0,W-1,H-1),outline=(150,140,120),width=4); d.text((W//2,90),"RECHNUNG",font=F(SB,72),fill=TI,anchor="mm"); d.text((W//2,160),"Baumarkt Schlaubauer",font=F(SR_,40),fill=TI,anchor="mm"); d.line((40,205,W-40,205),fill=TI,width=4)
    for i,(a,b) in enumerate([("1x Luft","299 €"),("1x Nichts","199 €"),("1x Unfug","301 €"),("Tüte","1 €")]):
        if u>.1+i*.22: d.text((50,290+i*95),a,font=F(SR_,58),fill=TI,anchor="ls"); d.text((W-50,290+i*95),b,font=F(SR_,58),fill=TI,anchor="rs")
    d.line((40,625,W-40,625),fill=TI,width=4)
    if u>1.0: d.text((50,730),"SUMME",font=F(SB,64),fill=(190,26,22),anchor="ls"); d.text((W-50,730),"800 €",font=F(SB,64),fill=(190,26,22),anchor="rs"); d.text((W//2,830),"Umtausch ausgeschlossen",font=F(SR_,36),fill=TI,anchor="mm")
    return im
def rein(im,p,ang,sc,x=360,y=690):   # Papier in das Bild legen
    im=im.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.55)); w=int(p.width*sc); h=int(p.height*sc); p=p.resize((w,h),Image.LANCZOS).convert("RGBA").rotate(ang,expand=True,resample=Image.BICUBIC); s=Image.new("RGBA",p.size,(0,0,0,0)); s.putalpha(p.getchannel("A").point(lambda v:v*.5)); im.paste(s,(x-p.width//2+14,y-p.height//2+18),s); im.paste(p,(x-p.width//2,y-p.height//2),p); return im
_Z=None
def zeichne(im,art,u,k):
    global _Z
    if art=="zeitung":
        _Z=_Z or zeitung(); q=min(1,u/.42) if k.get("dreh") else 1; q=q*q*(3-2*q); return rein(im,_Z,3-(1-q)*540,.12+.64*q+.012*u)
    if art=="rechnung": return rein(im,rechnung(u),-3,.88)
    if art=="bogen": return rein(im,bogen(k["l"],k["tx"],int(len(k["tx"])*min(1,u/.8))),-3,.9)
    n=999; tx=k.get("tx",""); note="Note: sechs!" if (k.get("note") or k.get("no")) else ""
    if k.get("tipp"): v=min(1,u/k["tipp"]); n=int(len(note if k.get("no") else tx)*v)+(len(note) if k.get("note") else 0)
    return rein(im,blatt(note,tx,n),-3,.93)
if __name__=="__main__": zeitung().resize((256,336),1).save(G+"/t/zeitung.png"); zeitung().save("z.png"); blatt("Note: sechs!","Finger weg! Der kann nicht mal eine Schraube halten!",50).save("b.png")
