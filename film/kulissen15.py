# Peugeot Partner (2006) und Firmenlogo "Krause Bau & Murks"
src=open("kulissen14.py").read(); exec(src[:src.index("# Asphalt mit Flicken")])
i=src.index("def dreck(im):"); exec(src[i:src.index('im=Image.new("RGB",(512,256),(236,236,232))')])
NA=(25,27,36); ND=(12,13,19); NL=(74,80,98)
def block(t,s,fg,bg,w=0):   # schraeger Schriftblock wie auf Handwerkerautos
    f=F(s); b=f.getbbox(t); tw,th=b[2]-b[0],b[3]-b[1]; p=int(s*.20); im=Image.new("RGBA",(tw+4*p,th+3*p),(0,0,0,0)); d=ImageDraw.Draw(im); W,H=im.size; q=p
    d.polygon([(q+3,3),(W-1,3),(W-q-1,H-1),(3,H-1)],fill=(10,12,26,255)); d.polygon([(q,0),(W-4,0),(W-q-4,H-5),(0,H-5)],fill=bg+(255,)); d.text((2*p-b[0]+2,1.2*p-b[1]+2),t,font=f,fill=(10,12,26,255)); d.text((2*p-b[0],1.2*p-b[1]),t,font=f,fill=fg+(255,)); return im
def schrift(t,s,fg,rand=W_,w=.13):   # schraege Klebeschrift mit weissem Rand
    f=F(s); p=int(s*w); b=f.getbbox(t,stroke_width=p); W,H=b[2]-b[0]+2,b[3]-b[1]+2; im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    if rand: d.text((1-b[0],1-b[1]),t,font=f,fill=rand+(255,),stroke_width=p,stroke_fill=rand+(255,))
    d.text((1-b[0],1-b[1]),t,font=f,fill=fg+(255,)); k_=.22; return im.transform((int(W+H*k_),H),0,(1,k_,-H*k_,0,1,0),3)
BL=(32,84,200); RO=(222,40,34)
def beschriftung(w,c1=BL,c2=RO,rand=W_):   # gestaffelt wie auf dem Vorbild
    im=Image.new("RGBA",(760,330),(0,0,0,0)); y=0
    for zl in(((60,"KRAUSE",84,c1),),((20,"BAU",84,c2),(222,"& MURKS",84,c1)),((70,"SANITÄTER",70,c2),)):
        for x,tx_,s,c in zl: q=schrift(tx_,s,c,rand); im.alpha_composite(q,(x,y))
        y+=q.size[1]+8
    im=im.rotate(2.5,3,expand=True); im=im.crop(im.getbbox()); return im.resize((w,int(im.size[1]*w/im.size[0])),3)
def rohre(d,L_,b=7):   # Leitungen: weiss mit blauem Kern
    for q in L_: d.line(q,fill=(236,238,244),width=b,joint="curve")
    for q in L_: d.line(q,fill=(40,84,190),width=max(1,b-5),joint="curve")
def bogen(x,y,rx,ry,a,b): return [(x+rx*np.cos(np.radians(k)),y-ry*np.sin(np.radians(k))) for k in np.linspace(a,b,14)]
def kopf(n):   # rundes Zeichen: Helm, Schnauzbart, Hammer und Kelle, schiefes Haus
    k=8; im=Image.new("RGBA",(64*k,64*k),(0,0,0,0)); d=ImageDraw.Draw(im); e=lambda *q,**a: d.ellipse([v*k for v in q],**a); p=lambda q,**a: d.polygon([(x*k,y*k) for x,y in q],**a); l=lambda q,w,c: d.line([(x*k,y*k) for x,y in q],fill=c,width=int(w*k))
    e(0,0,63,63,fill=(10,12,26)); e(1.5,1.5,61.5,61.5,fill=W_); e(4,4,59,59,fill=Ro); e(7,7,56,56,fill=Ge)
    l([(12,52),(50,17)],3.4,(126,78,40)); p([(42,13),(49,8),(58,18),(52,24)],fill=(120,124,134)); l([(52,52),(20,22)],3.4,(126,78,40)); p([(8,10),(23,14),(20,26)],fill=(190,196,206)); l([(20,20),(24,25)],2,(90,94,104))
    e(20,24,44,50,fill=(238,184,146)); p([(19,31),(45,31),(43,20),(38,14),(26,14),(21,20)],fill=W_); l([(16,31),(48,31)],3.2,(214,216,220)); l([(32,13),(32,29)],2.6,(214,216,220)); l([(19,31),(21,20),(26,14),(38,14),(43,20),(45,31)],1,(40,40,48))
    e(25,34,29,38,fill=K); e(35,34,39,38,fill=K); l([(23,32.8),(30,35)],1.5,K); l([(41,32.8),(34,35)],1.5,K); e(29.5,36,34.5,42,fill=(222,140,110)); p([(20,46),(24,40.5),(32,42),(40,40.5),(44,46),(37,45.5),(32,44.5),(27,45.5)],fill=(96,98,106))
    return im.resize((n,n),3)
def logo(w):   # ganzes Logo, Breite w
    im=Image.new("RGBA",(620,330),(0,0,0,0)); a=block("KRAUSE",96,W_,Ro); b=block("BAU",60,W_,(36,84,196)); c=block("& MURKS",60,Ro,W_); im.alpha_composite(a,(150,40)); im.alpha_composite(b,(128,40+a.size[1]+2)); im.alpha_composite(c,(128+b.size[0]+6,40+a.size[1]+2)); im.alpha_composite(kopf(190),(0,8))
    d=ImageDraw.Draw(im); y=40+a.size[1]+b.size[1]+8; d.text((136,y),"Meisterbetrieb (fast)",font=F(32),fill=Ge); im=im.crop(im.getbbox()); im=im.rotate(4,3,expand=True); im=im.crop(im.getbbox()); return im.resize((w,int(im.size[1]*w/im.size[0])),3)
L=logo(620); L.save("t/logo_krause.png"); kopf(256).save("t/logo_kopf.png")
X0,X1,Z0,Z1,M=-1.92,1.72,.20,1.76,300; PX=lambda x,z:((x-X0)*M,(Z1-z)*M)
def seite(sp_):   # sp_: Gegenseite, Schrift gespiegelt zeichnen
    w,h=int((X1-X0)*M),int((Z1-Z0)*M); im=grund(NA,h=h,w=w,g=3,fl=((60,10),)); d=ImageDraw.Draw(im); P=lambda q:[PX(*a) for a in q]
    d.rectangle((0,PX(0,1.01)[1],w,PX(0,.985)[1]),fill=NL); d.rectangle((0,PX(0,1.70)[1],w,PX(0,1.62)[1]),fill=(44,48,60))   # Lichtkante
    gl=[(-1.10,1.06),(-.66,1.50),(-.20,1.53),(-.17,1.06)]; d.polygon(P([(-1.17,1.03),(-.69,1.54),(-.16,1.57),(-.12,1.03)]),fill=(8,10,16)); d.polygon(P(gl),fill=(70,92,112)); d.polygon(P([(-.95,1.08),(-.62,1.48),(-.50,1.49),(-.80,1.08)]),fill=(120,146,172)); d.polygon(P([(-.34,1.08),(-.30,1.20),(-.24,1.20),(-.24,1.08)]),fill=(30,40,54))
    fu=(8,10,22)
    for q in([(-1.22,1.02),(-1.16,.72),(-1.02,.34),(-.10,.34),(-.08,1.00),(-.13,1.60),(-.68,1.59)],[(0,.36),(0,1.58),(.78,1.60)],[(.80,1.60),(.80,.80)],[(1.55,1.60),(1.58,.40)]): d.line(P(q),fill=fu,width=4); d.line([(x+3,y) for x,y in P(q)],fill=NL,width=1)
    d.line(P([(.04,1.08),(1.52,1.08)]),fill=fu,width=3); [d.rounded_rectangle(P([(x,z+.05),(x+.16,z)]),8,fill=(10,12,18),outline=(80,86,110)) for x,z in((-.34,.93),(.04,.93))]
    d.rectangle(P([(-1.02,.63),(1.02,.55)]),fill=(58,62,74)); d.line(P([(-1.02,.63),(1.02,.63)]),fill=(92,96,108),width=2); d.rectangle(P([(1.52,.66),(1.72,.38)]),fill=(58,62,74)); d.rectangle(P([(-1.92,.66),(-1.52,.28)]),fill=(50,54,66)); d.line(P([(-1.92,.665),(-1.50,.665)]),fill=fu,width=4); d.rectangle(P([(-1.92,.31),(1.72,.2)]),fill=(18,20,26))
    for x in(-1.16,1.06): (a,b),(c,e)=PX(x-.40,.72),PX(x+.40,-.08); d.ellipse((a,b,c,e),fill=(7,7,9)); d.arc((a-5,b-5,c+5,e+5),180,360,fill=NL,width=4)
    d.rounded_rectangle(P([(.06,1.58),(1.50,1.06)]),20,outline=(60,64,80),width=4); d.rectangle(P([(1.56,1.02),(1.70,.66)]),fill=(196,24,24)); d.rectangle(P([(1.58,.90),(1.69,.78)]),fill=(232,226,222)); d.rectangle(P([(-1.38,.85),(-1.28,.81)]),fill=(244,150,40))
    def kl(l,x,z):   # Mitte x,z
        if sp_: l=l.transpose(0)
        a,b=PX(x,z); im.paste(l,(int(a-l.size[0]/2),int(b-l.size[1]/2)),l)
    def tx(t,s,c,x,z,rot=0):
        f=F(s); b=f.getbbox(t); q=Image.new("RGBA",(b[2]+8,b[3]+8),(0,0,0,0)); ImageDraw.Draw(q).text((4,4),t,font=f,fill=c); kl(q.rotate(rot,0,expand=True),x,z)
    Lr=[[(.16,1.60),(.16,1.00),(.22,.86),(.22,.66)],[(.20,1.60),(.20,1.01),(.26,.87),(.26,.66)],bogen(.66,1.38,.60,-.26,180,90)[:0]+[(.34,1.74),(.34,1.05)]+[(.50+.16*np.cos(np.radians(a)),1.05+.10*np.sin(np.radians(a))) for a in np.linspace(180,360,12)]+[(.66,1.74)],[(.98,1.44)]+[(1.22+.22*np.cos(np.radians(a)),1.44+.20*np.sin(np.radians(a))) for a in np.linspace(180,10,14)]+[(1.45,1.0),(1.50,.80),(1.50,.72)],[(1.20,1.34),(1.20,1.02),(1.27,.88),(1.27,.74)],[(1.24,1.34),(1.24,1.03),(1.31,.89),(1.31,.74)]]
    rohre(d,[P(q) for q in Lr]); k0=PX(1.50,.70); [d.ellipse((k0[0]-5+2*i,k0[1]+14*i,k0[0]+5+2*i,k0[1]+14*i+13),fill=(110,180,240)) for i in range(3)]
    kl(beschriftung(375),.60,1.245); kl(kopf(112),1.27,1.475); tx("(fast Meisterbetrieb)",20,W_,.64,.955); [tx(t,s,c,-.60,z) for t,s,c,z in(("Pfuschgasse 3",24,W_,.895),("Tel. besetzt",24,W_,.81),("Fax kaputt",24,W_,.725))]; tx("Dübel immer da!",26,Ge,.80,.845)
    riss(d,*PX(1.2,.82),9,(146,96,60),3); riss(d,*PX(-1.25,.95),8,(110,120,150),2)
    im=dreck(im); kl(schrift("KUNDENDIENST",42,(240,48,38),None).rotate(2,3,expand=True),-.24,.44); tx("(morgen)",26,Ge,.44,.46); tx("WASCH MICH",20,(226,216,196),.62,.74) ; sp(im,"p_seite2" if sp_ else "p_seite")
seite(False); seite(True)
# Front (y -.75.. .75, z .2..1.0) und Heck (z .2..1.76)
m=340; w=int(1.5*m); Q=lambda y,z:((y+.75)*m,(1.02-z)*m)
im=grund(NA,h=int(.82*m),w=w,g=3,fl=((60,8),)); d=ImageDraw.Draw(im); G=(12,13,18); CH=(196,202,212)
d.polygon([Q(-.37,.86),Q(.37,.86),Q(.32,.70),Q(-.32,.70)],fill=G,outline=(6,8,16)); [d.line((*Q(-.35+.02*i,.825-.045*i),*Q(.35-.02*i,.825-.045*i)),fill=(84,90,108),width=5) for i in range(3)]
d.rectangle((*Q(-.75,.68),*Q(.75,.655)),fill=(8,10,20)); d.rectangle((*Q(-.75,.655),*Q(.75,.64)),fill=NL); d.polygon([Q(-.42,.44),Q(.42,.44),Q(.36,.26),Q(-.36,.26)],fill=G); [d.line((*Q(-.38,z),*Q(.38,z)),fill=(58,62,76),width=4) for z in(.40,.35,.30)]; [(d.ellipse((*Q(q*.55-.06,.42),*Q(q*.55+.06,.30)),fill=G),d.ellipse((*Q(q*.55-.04,.40),*Q(q*.55+.04,.32)),fill=(214,222,232))) for q in(-1,1)]; d.rectangle((0,Q(0,.24)[1],w,999),fill=(14,15,20))
d.rectangle((*Q(-.265,.585),*Q(.265,.465)),fill=W_,outline=K,width=4); d.rectangle((*Q(-.255,.577),*Q(-.215,.473)),fill=(30,70,190)); d.text(Q(.02,.525),"KUR:WA 60",font=F(30),fill=K,anchor="mm")
sp(dreck(im),"p_front")
# Loewenwappen, frei gezeichnet
k=6; im=Image.new("RGB",(48*k,48*k),(60,66,80)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,48*k-1,48*k-1),6*k,fill=(28,32,44),outline=CH,width=3*k); l=lambda q,wd:d.line([(x*k,y*k) for x,y in q],fill=CH,width=int(wd*k),joint="curve")
l([(20,16),(24,24),(21,33)],7); l([(21,33),(15,36),(14,42)],4); l([(22,33),(29,36),(28,42)],4); l([(24,20),(32,17),(37,20)],3.5); l([(24,25),(32,26),(36,30)],3.5); l([(20,32),(12,30),(11,22),(8,20)],2.2); d.ellipse((14*k,6*k,27*k,19*k),fill=CH); d.polygon([(24*k,8*k),(33*k,12*k),(25*k,17*k)],fill=CH); im.resize((96,96),3).save("t/p_wappen.png")
# Scheinwerfer
im=Image.new("RGB",(128,128),(186,206,222)); d=ImageDraw.Draw(im); d.rectangle((0,0,127,127),outline=(70,80,96),width=5); d.rectangle((6,70,122,122),fill=(150,172,192)); [d.line((x,72,x,120),fill=(206,222,234),width=2) for x in range(12,120,8)]; d.ellipse((24,62,70,108),fill=(246,250,255),outline=(90,104,120),width=3); d.ellipse((72,64,110,102),fill=(246,250,255),outline=(90,104,120),width=3); d.polygon([(70,10),(122,10),(122,56),(84,50)],fill=(244,160,50)); d.polygon([(8,40),(60,12),(50,40)],fill=(232,242,250)); im.save("t/p_licht.png")
Q=lambda y,z:((y+.75)*m,(Z1-z)*m); im=grund(NA,h=int((Z1-Z0)*m),w=w,g=3,fl=((60,8),)); d=ImageDraw.Draw(im); d.line((*Q(0,1.66),*Q(0,.42)),fill=(6,8,16),width=6)
BB=lambda y0,z0,y1,z1:(*Q(min(y0,y1),max(z0,z1)),*Q(max(y0,y1),min(z0,z1)))
for q in(-1,1): d.rounded_rectangle(BB(q*.05,1.50,q*.58,1.04),16,fill=(40,50,62),outline=(6,7,10),width=6); d.polygon([Q(q*.3-.2,1.07),Q(q*.3-.02,1.47),Q(q*.3+.1,1.47),Q(q*.3-.08,1.07)],fill=(62,76,92)); d.line((*Q(q*.06,1.07),*Q(q*.40,1.02)),fill=(8,8,10),width=8); d.rectangle(BB(q*.63,1.0,q*.745,.62),fill=(200,24,24)); d.rectangle(BB(q*.645,.86,q*.735,.76),fill=(234,228,224))
rohre(d,[[Q(-.50,1.04)]+[Q(-.34+.16*np.cos(np.radians(a)),1.36+.10*np.sin(np.radians(a))) for a in np.linspace(180,10,10)]+[Q(-.14,1.06)],[Q(.12,1.50),Q(.16,1.2),Q(.22,1.06)],[Q(.46,1.30),Q(.50,1.06)]],5)
l_=beschriftung(250,W_,W_,(36,42,54)); im.paste(l_,(int(Q(-.44,0)[0]),int(Q(0,1.42)[1])),l_); k_=kopf(56); im.paste(k_,(int(Q(.38,0)[0]),int(Q(0,1.48)[1])),k_); q_=schrift("KUNDENDIENST",34,(240,48,38),None); im.paste(q_,(int(w/2-q_.size[0]/2),int(Q(0,1.615)[1])),q_)
d.text(Q(-.34,.93),"PARTNER",font=F(22),fill=(150,156,168),anchor="mm"); d.text(Q(.34,.99),"IN CRIME",font=F(22),fill=(150,156,168),anchor="mm"); [d.text(Q(.13,z),t_,font=F(18),fill=W_,anchor="lm") for t_,z in(("Pfuschgasse 3",.89),("Tel. besetzt",.83),("Fax kaputt",.77))]
d.rectangle((0,Q(0,.60)[1],w,Q(0,.36)[1]),fill=(58,62,74)); d.line((0,Q(0,.60)[1],w,Q(0,.60)[1]),fill=(96,100,114),width=3); [d.ellipse((*Q(y_-.02,.50),*Q(y_+.02,.46)),fill=(34,36,44)) for y_ in(-.5,-.18,.18,.5)]
d.rectangle((*Q(-.60,.76),*Q(-.07,.64)),fill=W_,outline=K,width=4); d.rectangle((*Q(-.59,.75),*Q(-.55,.65)),fill=(30,70,190)); d.text(Q(-.315,.70),"KUR:WA 60",font=F(29),fill=K,anchor="mm"); im=dreck(im); ImageDraw.Draw(im).text(Q(0,.30),"auch Dreck ist Lack",font=F(20),fill=(230,222,206),anchor="mm"); sp(im,"p_heck")
# Haube (Fahrtrichtung unten), Lack, Glas, Radkappe
im=grund(NA,h=256,w=512,g=3,fl=((70,16),)); d=ImageDraw.Draw(im); [d.line(q,fill=c,width=b) for q in((40,0,100,256),(472,0,412,256)) for c,b in((ND,9),(NL,3))]; l_=beschriftung(290); im.paste(l_,(112,70),l_); [d.ellipse((x,8,x+14,16),fill=(8,10,16)) for x in(170,330)]; sp(im,"p_haube")
im=grund(NA,h=128,w=128,g=4,fl=((40,12),)); sp(im,"p_lack")
im=Image.new("RGB",(512,256),(34,46,60)); d=ImageDraw.Draw(im); d.polygon([(40,256),(190,0),(270,0),(120,256)],fill=(112,142,168)); d.polygon([(150,256),(300,0),(322,0),(172,256)],fill=(90,118,144)); [d.rounded_rectangle((x,110,x+80,256),16,fill=(24,28,36)) for x in(96,336)]; [d.rounded_rectangle((x+18,72,x+62,118),10,fill=(24,28,36)) for x in(96,336)]; d.rectangle((228,0,284,26),fill=(10,12,16)); d.rectangle((0,0,511,255),outline=(6,8,12),width=9); d.rectangle((400,16,452,44),fill=(60,150,80)); d.text((426,30),"TÜV?",font=F(14),fill=W_,anchor="mm"); sp(im,"p_scheibe")
im=Image.new("RGB",(128,128),(22,22,25)); d=ImageDraw.Draw(im); d.ellipse((20,20,108,108),fill=(188,192,200)); d.ellipse((24,24,104,104),fill=(206,210,216)); [d.ellipse((64+28*np.cos(a)-8,64+28*np.sin(a)-8,64+28*np.cos(a)+8,64+28*np.sin(a)+8),fill=(44,46,52)) for a in np.arange(7)*6.283/7]; d.ellipse((50,50,78,78),fill=(170,174,182),outline=(120,124,132),width=2); d.polygon([(30,96),(60,70),(48,108)],fill=(150,120,86)); sp(im,"p_felge")
# Banner und Bautafel mit neuem Logo
im=Image.new("RGB",(512,160),(22,52,140)); d=ImageDraw.Draw(im); d.rectangle((3,3,508,156),outline=W_,width=5); k_=kopf(132); im.paste(k_,(14,14),k_); b=block("KRAUSE BAUT",52,W_,Ro); im.paste(b,(150,18),b); d.text((322,118),"Das muss so!",font=F(46),fill=Ge,anchor="mm"); [d.ellipse((x,y,x+10,y+10),fill=(150,154,164)) for x in(8,494) for y in(8,142)]; sp(im,"d_plane")
im=Image.open("t/d_bautafel.png").convert("RGB"); d=ImageDraw.Draw(im); d.rectangle((10,10,245,112),fill=W_); d.text((166,28),"HIER BAUT",font=F(22),fill=Bl,anchor="mm"); k_=kopf(78); im.paste(k_,(12,18),k_); b=block("KRAUSE",32,W_,Ro); im.paste(b,(92,46),b); sp(im,"d_bautafel")
