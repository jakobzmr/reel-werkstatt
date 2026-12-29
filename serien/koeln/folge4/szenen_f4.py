# szenen_f4.py timing.json ORDNER still t.. | seg i n : "Loss et laufe!". Kulissen: Stadionkeller (0), Buero (20), Stadion mit Anzeigetafel (60), Ehrentribuene (80)
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); buero_q=q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")]; exec(buero_q)
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["jupp"]=dict(w=.235,sl="platz",pt="platzH",hd="haut_jupp",hw=.245,d=.80,dick=1); STY["praes"]=dict(w=.235,sl="anzug",pt="anzug",hd="haut_praes",hw=.240,d=.80,dick=1)
for n_ in("koebes","jansen","pascal"): STY["gast_"+n_]=dict(STY["praes"])
LX,LY,LZ=.62,1.10,1.18   # Bruchstelle am dicken Rohr
def keller():
    w=mat("kellerwand"); box(None,(0,0,-.05),(4.4,6,.1),mat("kellerboden"),us=1.4); box(None,(0,1.55,1.35),(4.4,.1,2.7),w,us=2.7); [box(None,(q*1.75,-.6,1.35),(.1,4.4,2.7),w,us=2.7) for q in(-1,1)]; box(None,(0,-.6,2.72),(4.4,4.6,.1),mat("beton"))
    g=mat("rohrG"); limb(None,(-1.8,LY+.06,LZ),(1.8,LY+.06,LZ),.095,.095,g,n=12); [lathe(None,[(.135,-.05),(.135,.05)],mat("grauD"),n=12,loc=(x,LY+.06,LZ),rot=(0,pi/2,0)) for x in(-1.2,LX-.13,LX+.13,1.4)]; [box(None,(x,LY+.06,LZ/2),(.05,.05,LZ),mat("steel")) for x in(-.55,1.2)]
    for z,m in((2.45,"kupfer"),(2.32,"grau"),(2.20,"messing")): limb(None,(-1.8,1.36,z),(1.8,1.36,z),.032,.032,mat(m))
    limb(None,(1.45,1.3,0),(1.45,1.3,2.6),.05,.05,mat("kupfer")); box(None,(.02,1.48,1.98),(.62,.03,.19),mat("s_kab")); box(None,(0,.4,2.66),(1.0,.12,.05),mat("flut",1,3))
    horn_(-1.08,1.42,2.02)
def horn_(x,y,z,s=1,rz=0):   # Lautsprecher
    e=empty(None,(x,y,z)); e.scale=(s,)*3; e.rotation_euler=(pi/2+.12,0,rz); lathe(e,[(.05,-.05),(.055,.05),(.10,.13),(.20,.24),(.205,.25)],mat("grau"),n=14,cap=False); lathe(e,[(.17,.20),(.06,.10)],mat("schwarz"),n=14); box(e,(0,0,-.05),(.12,.12,.10),mat("red"))
def stadion():
    X=60; box(None,(X,6,-.05),(40,24,.1),mat("rasen"),us=4); box(None,(X,24,8),(80,.1,40),mat("nacht",1,.8)); box(None,(X,13,.45),(34,.15,.9),mat("weiss")); box(None,(X,12.9,.45),(34,.02,.34),mat("red"))
    [box(None,(X,14+r*1.1,.5+r*.75),(34,1.1,.8),mat("beton"),us=3) for r in range(5)]; [limb(None,(X+q*3.3,17.6,2),(X+q*3.3,17.6,6.3),.12,.12,mat("steel")) for q in(-1,1)]
    for q in(-1,1): limb(None,(X+q*7.4,20,0),(X+q*7.4,20,12),.16,.12,mat("steel")); box(None,(X+q*7.4,19.8,12.3),(2.2,.2,1.3),mat("flut",1,3.0))
    [limb(None,(X+q*2.2,11.6,0),(X+q*2.2,11.6,1.9),.06,.06,mat("weiss")) for q in(-1,1)]; limb(None,(X-2.2,11.6,1.9),(X+2.2,11.6,1.9),.06,.06,mat("weiss"))
def tribuene():
    X=80; box(None,(X,0,.2),(9,6,.4),mat("beton"),us=1.5); box(None,(X,3.0,1.8),(9,.1,4),mat("holzD"),us=1.4); box(None,(X,2.92,2.45),(1.7,.03,.42),mat("s_ehren")); [box(None,(X+n*.72,1.25,.95),(.56,.14,.75),mat("sitz")) for n in range(-4,5)]; [box(None,(X+q*1.9,2.9,1.9),(.10,.05,2.4),mat("gold")) for q in(-1,1)]
keller(); buero(); stadion(); tribuene(); welt(.55)
al((-.9,-2.2,2.5),52,1.0,(1,.94,.82),(0,.2,1.2)); al((1.1,-1.6,2.5),24,.8,(.80,.90,1),(.1,.3,1.1)); al((0,.7,2.6),20,.9,(1,.97,.9),(0,1.2,0))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); al((56,-2,13),5200,3,(1,.97,.9),(60,14,1)); al((67,2,12),2600,3,(.88,.94,1),(60,14,2)); al((79,-2.6,3.2),120,1.4,(1,.96,.9),(80,.8,1.4)); al((81.6,-1.8,3),50,1,(.86,.92,1),(80,.8,1.4))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
KOPF=[((-.38,-.14,.52),(-.185,-.10,.74),{"dir":(.25,0,1)}),((.38,-.14,.52),(.185,-.10,.74),{"dir":(-.25,0,1)})]
FALT=[((-.30,-.14,.24),(-.035,-.32,.38),{"dir":(.15,-.1,1)}),((.30,-.14,.24),(.035,-.32,.38),{"dir":(-.15,-.1,1)})]
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m):   # Zigarette, wird nie angezuendet
    h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15,0,.15); stange(c)
def bock(x,y,z,rz=0,kau=0,nick=0,dreh=0,zig=0,zettel=0,t=0):   # Geissbock mit rot-weissem Schal, schaut bei rz=0 zur Kamera (-y)
    e=empty(None,(x,y,z),rz); f=mat("fell"); d=mat("fellD"); hn=mat("horn"); b=empty(e,(0,.10,.66)); b.rotation_euler=(pi/2,0,0); lathe(b,[(.10,-.46),(.19,-.38),(.215,-.10),(.20,.16),(.17,.32),(.08,.42)],f,.86,1,n=12)
    for q in(-1,1):
        for yy in(-.18,.42): limb(e,(q*.11,yy,.58),(q*.12,yy-.02,.30),.062,.040,f); limb(e,(q*.12,yy-.02,.31),(q*.12,yy,.05),.038,.030,f); box(e,(q*.12,yy-.012,.03),(.07,.09,.06),mat("dark"))
    limb(e,(0,.52,.76),(0,.62,.90),.035,.012,d); limb(e,(0,-.20,.76),(0,-.40,1.10),.135,.085,f,n=10); [lathe(e,[(.125-.01*n,-.018),(.128-.01*n,.018)],mat("red" if n%2 else "weiss"),n=10,loc=(0,-.262-.030*n,.86+.052*n),rot=(.55,0,0)) for n in range(4)]; box(e,(.07,-.40,.80),(.075,.03,.24),mat("red"),(-.1,0,.05)); box(e,(.07,-.415,.76),(.078,.03,.05),mat("weiss"),(-.1,0,.05))
    h=empty(e,(0,-.42,1.17)); h.rotation_euler=(nick,0,dreh); s=empty(h,(0,0,0)); s.rotation_euler=(2.02,0,0); lathe(s,[(.075,-.10),(.105,-.03),(.100,.06),(.072,.17),(.060,.25),(.035,.285)],f,.92,1,n=12)
    box(h,(0,-.262,-.112),(.066,.03,.04),mat("nase"),(.35,0,0)); [box(h,(q*.018,-.279,-.108),(.010,.008,.014),mat("schwarz")) for q in(-1,1)]
    k=.018+.022*abs(sin(t*9)) if kau else .006; u=empty(h,(.014*sin(t*9) if kau else 0,-.165,-.150-k)); lathe(u,[(.02,-.10),(.046,-.06),(.050,.06),(.03,.09)],f,1,.5,n=9,rot=(1.95,0,0)); lathe(u,[(.004,-.19),(.026,-.07),(.030,-.02)],d,n=7,loc=(0,-.05,0))
    for q in(-1,1):
        lathe(h,[(.004,-.022),(.026,-.012),(.026,.012),(.004,.022)],mat("auge",1,.35),n=10,loc=(q*.082,-.095,.045),rot=(0,pi/2,0)); box(h,(q*.102,-.098,.045),(.010,.030,.011),mat("schwarz")); box(h,(q*.082,-.095,.075),(.045,.06,.012),d,(0,q*.25,0))
        limb(h,(q*.09,.03,.05),(q*.23,.03,.01),.034,.012,d); P=[Vector((q*(.040+.022*n+.004*n*n),.02+.055*n+.004*n*n,.085+.075*n-.012*n*n)) for n in range(5)]; [limb(h,P[n],P[n+1],.032-.006*n,.027-.006*n,hn,n=7) for n in range(4)]
    if zig: c=empty(h,(.035,-.262,-.158)); c.rotation_euler=(pi/2+.1,0,.55+.25*sin(t*9)*kau); stange(c)
    if zettel: z_=empty(h,(.0,-.262,-.165)); z_.rotation_euler=(.12*sin(t*9),.10*sin(t*9),0); box(z_,(0,0,-.10),(.26,.008,.28),mat("rechnungS"))
    return e,h
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; wz=k.get("w",0); X=0
    im_keller=s not in("marlies","willi_b","jupp_b","bock_b","tafel","tribuene")
    def tropf(n,x0,y0,z0,vx,vy,vz,sd=6,gr=.018,boden=None):   # Tropfen auf Wurfbahnen, laufen im Kreis
        R=random.Random(sd); bo=wz+.02 if boden is None else boden
        for m_ in range(n):
            v=(R.random()+t*1.5)%1; x=x0+R.uniform(-1,1)*vx*v; y=y0+R.uniform(vy,vy*.2)*v; z=z0+R.uniform(.25,1)*vz*v-3.2*v*v
            if bo<z<2.6: box(None,(x,y,z),(gr,gr,gr*2),mat("nass",1,.5),(m_,m_*2,0))
    def leck(st):
        if st<=0: return
        if st<1: tropf(14,LX,LY-.10,LZ,.25,-.35,.4,gr=.014); return
        for q in range(int(4+2*st)):   # mehrere duenne Strahlen im Bogen, zerfallen am Ende in Tropfen
            R=random.Random(q+20); zx=R.uniform(-1,.75)*(.55+.25*st); zy=-R.uniform(.25,1)*(.55+.12*st); hz=R.uniform(.9,1.7)*(.62+.24*st); T_=1.15; P=[Vector((LX+zx*v,LY-.10+zy*v,LZ+hz*v-1.75*v*v)) for v in[T_*m_/11 for m_ in range(12)]]
            for m_ in range(11):
                if P[m_+1].z>wz and P[m_].z<2.6 and (m_<6 or (m_+i+q)%3): f_=(.014+.009*st)*(1.15-.06*m_)*(1+.3*sin(t*37+m_*2.3+q)); limb(None,P[m_],P[m_+1],f_,f_*.9,mat("nass",1,.45),n=6)
        tropf(int(16+16*st),LX,LY-.10,LZ,1.1+.25*st,-1.3,2.4+.5*st,gr=.014)
        if st>=2: [box(None,(LX+.10*cos(m_*2.1+i),LY-.12,LZ+.10*sin(m_*2.1+i)),(.07,.05,.07),mat("weiss",1,.3),(m_,i,0)) for m_ in range(7)]
    if im_keller:
        if wz>.01:
            box(None,(0,0,wz/2),(3.4,6,wz),mat("flutw",1,.12))
            for m_ in range(7): r0=(t*.55+m_*.143)%1; cx=(-1.1,.7,-.2,1.2,-.7,.25,1.0)[m_]; cy=(.6,.2,.9,.8,-.1,-.3,.55)[m_]; lathe(None,[(.05+.32*r0,wz+.002),(.065+.33*r0,wz+.006)],mat("weiss",1,.1),n=14,loc=(cx,cy,0),cap=False) if r0<.8 else None
        if s!="platzt" and k.get("leck",0)<1 and k.get("leck",0)>0: leck(.5)
        elif s not in("hammer",): leck(min(1,k.get("leck",0)) if s!="platzt" else k["leck"]*min(1,.35+u*3))
    def willi(loc,rz,g=0,**kw):
        z=.03*tk; ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]
        if g==1: ar[1]=((.39,-.18,.36+z),(.31,-.38,.56+z*2),{"point":1,"dir":(.3,-.35,.9)})
        if g==2: ar=[((-.42,-.10,.26),(-.42,-.30,.40+z),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-z),{"dir":(.4,-.5,.7)})]
        ar=kw.pop("arms",ar); kw.setdefault("jaw",j("W")); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,ar,**kw)
    def dragan(loc,rz,**kw):
        kw.setdefault("jaw",j("D",.020)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); ar=kw.pop("arms",[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})]); return figur("dragan",loc,rz,ar,**kw)
    def can(loc,rz,**kw):
        kw.setdefault("jaw",j("C",.03)); kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(-.02,.04*tk,.05)); return figur("can",loc,rz,kw.pop("arms",HANG),**kw)
    def jupp(loc,rz,**kw):
        kw.setdefault("jaw",j("J",.030)); kw.setdefault("blink",bl(3)); kw.setdefault("hrot",(0,.04*tk,.05*sin(t*1.8))); return figur("jupp",loc,rz,kw.pop("arms",HANG),**kw)
    HOCH=lambda f:[((-.36,-.10,.66),(-.40+.03*sin(t*11+f),-.14,.98),{"dir":(-.1,0,1)}),((.36,-.10,.66),(.40+.03*sin(t*11+f),-.14,.98),{"dir":(.1,0,1)})]
    AUF=[((-.33,-.14,.26),(-.34,-.32,.46+.03*tk),{"dir":(-.3,-.3,1)}),((.33,-.14,.26),(.34,-.32,.46-.03*tk),{"dir":(.3,-.3,1)})]
    def zange(par,loc,rot):   # Rohrzange
        z_=empty(par,loc); z_.rotation_euler=rot; z_.scale=(.72,)*3; box(z_,(0,0,.0),(.045,.03,.46),mat("red")); box(z_,(.02,0,.26),(.12,.04,.08),mat("steel")); box(z_,(.05,0,.34),(.07,.04,.04),mat("steel"))
    # ---------- Buero ----------
    if s=="marlies":
        X=20; g=k.get("g",0); y=k.get("yell"); arm=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.32,-.12,.24),(.20,-.34,.10),{})]
        if g==2: arm=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})]
        m=figur("marlies",(X-.02,.30),.05 if not y else .30,arm,hrot=(.03-.06*(1 if y else 0),.04*tk,.06*sin(t*1.9)+(.25 if g==1 else 0)),jaw=j("M",.034 if y else .024),blink=max(bl(2),.3 if g==1 else 0),anger=.4,lean=-.06)
        if g!=2: h=empty(m[1],(-.150,-.11,.80)); h.rotation_euler=(.1,.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.24),R); box(h,(.02,-.01,.115),(.075,.075,.06),R); box(h,(.032,-.03,-.115),(.09,.085,.06),R)
        else: box(m[1],(.17,-.46,.47),(.33,.012,.37),mat("rechnungS"),(-.12,0,.05))
        if y: cam((X+.10,-1.75+.10*p,1.40),(X-.02,.2,1.42),36)
        elif g: cam((X+.05,-1.75,1.42),(X+.02,.1,1.33),37)
        else: cam((X+.22,-2.35+.15*p,1.42),(X+.02,.1,1.32),41)
    if s=="willi_b":
        X=19.35; m=willi((X,.28,0),.18,arms=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.36,-.16,.30),(.16,-.42,.44),{"dir":(-.2,-.1,1)})],hrot=(.06,.03*tk,.05),anger=.3); box(m[1],(.14,-.48,.54),(.20,.008,.15),mat("zettelD" if k.get("dd") else "zettelS"),(-.2,0,.08)); cam((X+.08,-1.55+.1*p,1.50),(X+.05,.1,1.46),42)
    if s=="jupp_b": X=19.35; jupp((X,.28),.10,arms=[HANG[0],((.36,-.16,.30),(.20,-.40,.44+.03*tk),{"point":1,"dir":(.0,-.3,1)})]); cam((X+.08,-1.55+.1*p,1.50),(X+.05,.1,1.46),42)
    if s=="bock_b":
        X=19.5; willi((X-.42,.75,0),.2,blink=bl(0),hrot=(.14,0,.25)); jupp((X+.40,.85),-.15,hrot=(.12,0,-.2),blink=.4) if k.get("zettel") else 0; bock(X+.05,.18,.18,-.15,kau=1,nick=.05*sin(t*4),t=t,zig=0 if k.get("zettel") else 1,zettel=k.get("zettel",0)); cam((X+.06,-1.65+.25*p,1.52),(X+.02,.2,1.30),44)
    # ---------- Stadion ----------
    if s=="tafel":
        X=60; ju=k.get("jubel",0); box(None,(X,17.4,7.1),(9.4,.3,4.7),mat("s_"+k["st"],1,1.5)); box(None,(X,17.6,7.1),(9.8,.2,5.1),mat("grauD"))
        for r in range(5):
            for c in range(4): o_=(.24*abs(sin(t*8.5+c*1.7+r*2.3)) if ju else .015*sin(t*2+c+r)); box(None,(X-9.75+c*6.5+(r%2)*.7,13.85+r*1.1,1.45+r*.75+o_),(6.5,.05,1.05),mat(f"fans{(c+r)%4}",1,.35))
        box(None,(X,12.6,.95),(4.4,.03,1.9),mat("gitter",(5,2)) if 0 else mat("gitter")) if 0 else None
        R=random.Random(3)
        if ju:   # Konfetti
            for n in range(60): x=X+R.uniform(-5,5); y=R.uniform(5,12); z=(R.uniform(0,9)-t*2.2)%8; box(None,(x,y,z),(.10,.02,.10),mat(("red","weiss")[n%2],1,.4),(t*5+n,n,t*3))
        for n,(x,y,c) in enumerate(((-1.6,7.6,"red"),(-.5,8.4,"red"),(1.3,8.0,"red"),(.5,9.8,"tuerk"),(2.3,9.2,"tuerk"),(-2.5,9.6,"tuerk"))):   # winzige Spieler
            h_=.22*abs(sin(t*9+n)) if (ju and c=="red") or (k["st"]=="11" and c=="tuerk") else 0; g_=empty(None,(X+x+(.15*sin(t*1.5+n)),y,h_),n); lathe(g_,[(.09,.45),(.17,.62),(.19,.95),(.07,1.05)],mat(c),n=8); [limb(g_,(q*.08,0,.5),(q*.09,0,.05),.07,.05,mat("hautP"),n=6) for q in(-1,1)]; [limb(g_,(q*.18,0,.95),(q*.30,0,1.38 if h_ else .55),.05,.04,mat("hautP"),n=6) for q in(-1,1)]; lathe(g_,[(.03,1.03),(.11,1.10),(.12,1.22),(.05,1.32)],mat("hautK"),n=8)
        v=min(1,u/.5); lathe(None,[(.02,-.13),(.12,-.05),(.12,.05),(.02,.13)],mat("weiss"),n=9,loc=(X-.6+1.9*v,7.8+4.4*v,.15+1.4*v*(1.25-v)*1.6)) if ju else lathe(None,[(.02,-.13),(.12,-.05),(.12,.05),(.02,.13)],mat("weiss"),n=9,loc=(X+.2,7.6,.13))
        cam((X+.1,-1.6+.5*p,2.2),(X,14,4.35),43 if not ju else 41)
    # ---------- Ehrentribuene ----------
    if s=="tribuene":
        X=80; z=1.30+.02*sin(t*3); box(None,(X,-.5,z/2),(9,6.4,z),mat("flutw",1,.12)); _FO.setdefault("gast_jansen",foto("jansen"))
        for n,(x,g_) in enumerate(((-.62,"praes"),(.66,"praes"))): pass
        figur("praes",(X,.55,.12),0,[((-.36,-.12,.40),(-.34,-.34,.62),{"dir":(-.1,-.2,1)}),((.36,-.12,.40),(.30,-.36,.64+.01*sin(t*4)),{"dir":(-.1,-.2,1)})],blink=0,hrot=(0,.03*sin(t*2),.25*sin(t*1.7)),jaw=.006)
        for x,y,r_ in((-.40,-.75,.10),(.42,-.70,-.12)): figur("praes",(X+x,y,-.10),pi+r_,HANG,blink=1,hrot=(0,0,.12*sin(t*2+x)))
        c_=empty(None,(X-.36+.25*p,-.15,z+.01+.01*sin(t*4)),.3); lathe(c_,[(.02,0),(.20,.005),(.21,.03)],mat("weiss"),n=14); [lathe(c_,[(.03,.02),(.032,.05)],mat("braun"),n=8,loc=(cos(n)*.10,sin(n)*.10,0)) for n in range(0,6,2)]
        for m_ in range(6): r0=(t*.5+m_*.17)%1; lathe(None,[(.10+.45*r0,z+.002),(.12+.46*r0,z+.006)],mat("weiss",1,.1),n=16,loc=(X+(-1.0,.2,.9,-.4,.5,0)[m_],(.3,.4,.1,-.6,-.5,.0)[m_],0),cap=False)
        cam((X+.02,-2.7+.25*p,1.95),(X,.3,1.62),46)
    # ---------- Keller ----------
    if s=="jupp":
        ar=[HANG[0],((.34,-.12,.26),(.30,-.34,.40),{"dir":(0,-.2,1)})]
        if k.get("g"): ar[1]=((.40,-.02,.44),(.52,.06,.36),{"point":1,"dir":(.8,.5,-.1)})
        if k.get("weint"): ar=[((-.34,-.16,.34),(-.17,-.24,.66),{"dir":(.3,.1,1)}),HANG[1]]
        if k.get("jubel"): ar=HOCH(0)
        if k.get("panik"): ar=KOPF
        if k.get("stolz"): ar=[((-.33,-.14,.26),(.02,-.28,.36),{"dir":(.8,0,.4)}),HANG[1]]
        m=jupp((-.26 if k.get('stolz') else -.12,.10),.02,arms=ar,blink=.6 if k.get("weint") else 0 if k.get("panik") or k.get("jubel") else bl(3),jaw=j("J",.038 if k.get("jubel") or k.get("panik") else .030),bob=.06*abs(sin(t*9)) if k.get("jubel") else 0)
        if k.get("weint"):
            box(m[1],(-.17,-.25,.76),(.13,.02,.13),mat("weiss"),(0,.1,.1))
            for q in(-1,1): v=(t*.9+.4*(q>0))%1; lathe(m[2],[(.002,.016),(.008,0),(.003,-.007)],mat("nass",1,.6),n=6,loc=(q*.05,-.135-.012*v,.0-.085*v))
        k.get("stolz") and bock(.40,.55,.42,-.3,kau=1,t=t); cam((-.02,-1.62+.1*p,1.52),(-.05,.1,1.50),43)
    if s=="willi":
        an=k.get("an",.35); id_=k.get("idee"); willi((-.12,.10,0),-.02,g=k.get("g",0),anger=an,jaw=j("W",.036),arms=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.36,-.16,.30),(.15,-.27,.53),{"dir":(-.4,.1,1)})] if id_ else None or ([((-.42,-.10,.26),(-.42,-.30,.40+.03*tk),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-.03*tk),{"dir":(.4,-.5,.7)})] if k.get("g")==2 else [((-.37,-.08,.22),(-.32,-.27,.10),{}),((.39,-.18,.36),(.31,-.38,.56+.05*tk),{"point":1,"dir":(.3,-.35,.9)})] if k.get("g")==1 else [((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]),hrot=(-.12,.03*tk,.10) if id_ else (.02,.05*tk,.06*sin(t*2.1))); (jupp if k.get("w",0)>.3 or an>.5 else can)((-.72,.95),.25); cam((-.02,-1.65,1.50),(-.03,.1,1.48),43)
    if s=="can":
        r_=k.get("rohr"); m=can((-.08,.10),0,arms=AUF if not r_ else [((-.33,-.16,.30),(-.12,-.36,.40),{"dir":(.3,-.2,.8)}),((.33,-.16,.30),(.12,-.36,.44),{"dir":(-.3,-.2,.8)})])
        if r_: limb(m[1],(-.34,-.38,.34),(.36,-.38,.52),.045,.045,mat("rohrG"),n=10); [lathe(m[1],[(.068,-.02),(.068,.02)],mat("grauD"),n=10,loc=(q*.33,-.38,.43+q*.088),rot=(0,pi/2-.25,0)) for q in(-1,1)]
        willi((.62,.95,0),-.25,blink=bl(1),hrot=(.05,0,-.2)); cam((-.02,-1.6,1.46),(-.03,.1,1.43),43)
    if s=="dragan":
        na=k.get("nah"); m=dragan((-.10,.12),.02,anger=.8 if na else 0,arms=[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.33,-.16,.34),(.17,-.36,.50),{"dir":(-.2,-.1,1)})] if not k.get("stolz") else [((-.30,-.14,.26),(-.05,-.27,.40),{"dir":(.7,0,.6)}),((.30,-.10,.22),(.24,-.28,.20),{"dir":(-.1,-.4,.2)})]); k.get("stolz") or zange(m[1],(.17,-.40,.66),(0,.2,.1)); cam((-.02,-1.5+(.42 if na else 0)+.08*p,1.52),(-.07,.1,1.51),42)
    if s=="dreh":
        z_=.05*sin(u*15); m=figur("dragan",(LX-.42,.62),2.55,[((-.30,-.18,.36),(-.12,-.44+z_,.36),{"dir":(.2,-.8,.3)}),((.30,-.18,.36),(.10,-.44+z_,.36),{"dir":(-.2,-.8,.3)})],blink=.35); zange(None,(LX-.02,LY-.12,LZ-.10+z_),(0,-.5+z_*4,0)); willi((-.62,.70,0),.7,hrot=(.05,0,.4)); cam((.08,-2.15+.2*p,1.55),(.12,1.0,1.28),45)
    if s=="reiss":
        q=ez((p-.35)/.5); m=figur("can",(LX-.38,.48-.25*q),2.7,[((-.30,-.22,.36),(-.12,-.46,.34),{"dir":(.2,-.8,.3)}),((.30,-.22,.36),(.12,-.46,.34),{"dir":(-.2,-.8,.3)})],lean=-.25*q,jaw=.02); limb(None,(LX-.30,LY-.12-.30*q,LZ+.02),(LX+.22,LY-.12-.18*q,LZ+.10*q),.05,.05,mat("rohrG"),n=10); jupp((-.70,.75),.5,blink=0); cam((.08,-2.15+.2*p,1.55),(.12,1.0,1.28),45)
    if s=="platzt":
        z_=.025*sin(t*50)*max(0,1-p); ar=[((-.36,-.12,.52),(-.22,-.34,.74),{"dir":(.2,-.3,1)}),((.36,-.12,.52),(.22,-.34,.74),{"dir":(-.2,-.3,1)})]; f_=ez(u/.35); dragan((-.14-.16*f_,.42-.15*f_),.35,arms=ar,blink=0,lean=.10,jaw=.02); willi((-.62,.80,0),.4,arms=ar,blink=0,jaw=.034,anger=0); can((.92,.30),-.45,arms=ar,blink=1,jaw=.03); cam((.16+z_,-2.75+.2*p,1.60+z_),(.16,1.0,1.36),52)
    if s=="laut":
        horn_(-.06,.85,1.96,1.0,.75); box(None,(-.09,1.15,1.93),(.05,.65,.05),mat('steel')); cam((.34+.012*sin(t*30)*e,-1.25+.15*p,1.62),(0,.8,1.93),30)
        for m_ in range(3): r0=(t*1.4+m_/3)%1; o_=lathe(None,[(.22+.22*r0,0),(.235+.23*r0,.004)],mat("yel",1,.8),n=18,loc=(.14+.20*r0,.55-.22*r0,1.94-.03*r0),rot=(pi/2+.12,0,.75),cap=False) if wh and r0<.8 else None
    if s=="rauche":
        ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)})]; m=willi((-.10,.10,0),0,arms=ar,blink=.35); zigi(m); l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel")); dragan((-.66,.95),.2); jupp((.60,1.0),-.2,blink=.5); cam((-.04,-1.6+.1*p,1.52),(-.05,.1,1.50),42)
    if s=="klau":
        q=ez(p/.36)-.45*ez((p-.52)/.4); weg=p>.40; m=willi((-.30,.12,0),.05,blink=1 if .40<p<.60 else 0,hrot=(0,0,.30 if weg else 0),jaw=.014 if weg else 0); weg or zigi(m); box(None,(1.05,.05,.30),(1.1,.5,.60),mat("holz")); bock(.92-.33*q,-.13,.42,-pi/2+.35,nick=-.10+.12*sin(t*6),kau=weg,zig=weg,t=t); cam((.02,-1.9+.1*p,1.54),(.0,.1,1.47),46)
    if s=="bock":
        willi((-.52,.95,0),.25,blink=0,hrot=(.05,0,.2)); can((.55,1.0),-.2,blink=0,hrot=(.05,0,-.2)); box(None,(0,.45,.22),(.9,1.3,.44),mat("holz")); bock(.02,.42,.44,.18*sin(t*1.5),kau=1,zig=p<.72,nick=-.04+.05*sin(t*5),dreh=.12*sin(t*2.2),t=t); cam((.02,-1.05+.15*p,1.62),(.01,.2,1.56),42)
    if s=="praes":
        g_=empty(None,(-.75+2.2*p,-.30,wz+.02+.03*sin(t*4)),pi/2+.06*sin(t*3)); m=figur("praes",(0,1.0,0),0,[HANG[0],((.33,-.22,.30),(.16,-.40,.40),{"dir":(-.2,-1,.2)})],blink=0,hrot=(.22,0,-.55),jaw=0); m[0].parent=g_; m[0].rotation_euler=(-pi/2+.10,0,0); m[0].location=(0,-.85,.02)
        l_=empty(m[1],(.15,-.52,.42)); l_.rotation_euler=(pi/2,0,0); lathe(l_,[(.024,-.08),(.026,.07)],mat("yel",1,.4),n=10); lathe(l_,[(.026,.07),(.028,.09)],mat("weiss"),n=10)
        willi((-.45,.72,0),.1,blink=0,hrot=(.14,0,.6-1.2*p),arms=HANG); can((.42,.80),-.1,blink=0,hrot=(.14,0,.6-1.2*p),jaw=.02); cam((0,-2.5,1.75),(0,.2,1.05),50)
    if s=="hammer":
        q=ez(p/.55); m=figur("dragan",(LX-.42,.50),2.6,[((-.30,-.15,.46),(-.10,-.30-.20*q,.95-.55*q),{"dir":(.2,-.6,.6)}),((.30,-.15,.46),(.10,-.30-.20*q,.95-.55*q),{"dir":(-.2,-.6,.6)})],lean=.18*q,anger=1); h_=empty(m[1],(0,-.33-.22*q,.98-.55*q)); h_.rotation_euler=(-.4+1.75*q,0,0); limb(h_,(0,0,-.20),(0,0,.42),.018,.018,mat("holz")); box(h_,(0,0,.44),(.12,.24,.11),mat("steel")); leck(1); willi((-.62,.75,0),.7,blink=0); cam((.10,-1.75+.2*p,1.56),(.18,1.0,1.34),46)
    if s=="hahn":
        dr=u*4.5; r0_=empty(None,(.02,-.36,1.20)); r0_.rotation_euler=(pi/2-.15,0,0); r_=empty(r0_,(0,0,0)); r_.rotation_euler=(0,0,dr); P=[Vector((.24*cos(n*pi/8),.24*sin(n*pi/8),0)) for n in range(17)]; H_=mat("handrad"); [limb(r_,P[n],P[n+1],.024,.024,H_,n=7) for n in range(16)]; [limb(r_,(0,0,0),P[n],.018,.018,H_,n=6) for n in(0,4,8,12)]; limb(None,(.02,-.34,1.20),(.02,.0,1.15),.03,.03,mat("messing")); a_=.35*sin(u*9); willi((0,.12,0),0,arms=[((-.40,-.16,.36),(-.23,-.44,.36+a_*.25),{"dir":(.4,-.5,.5)}),((.40,-.16,.36),(.25,-.44,.36-a_*.25),{"dir":(-.4,-.5,.5)})],anger=1,jaw=j("W",.042),blink=0); box(None,(.55,.9,1.75),(.50,.03,.16),mat("s_haupt")); cam((.02,-1.95+.2*p,1.52),(.02,.1,1.42),43)
    if s=="alle":
        bb=lambda f:.09*abs(sin(t*8+f)); willi((-.36,.20,bb(0)),.15,arms=HOCH(0),jaw=.034,blink=0); jupp((.32,.15,bb(1)),-.12,arms=HOCH(1),jaw=.036,blink=.7); dragan((-.86,.75,bb(2)),.2,arms=HOCH(2),jaw=.01); can((.86,.72,bb(3)),-.2,arms=HOCH(3),jaw=.034); bock(.0,.95,wz-.25+bb(4)*.5,0,kau=1,t=t); cam((0,-2.35+.25*p,1.68),(0,.2,1.55),52); tropf(50,0,-.2,2.3,1.5,.4,.3,9,.02)
    if s=="titel":
        w_=willi((-.26,.05,0),.05,arms=HOCH(0),jaw=.036,blink=0); jupp((.10,.95),0,arms=KOPF,jaw=.02,blink=0); box(None,(.50,.55,.20),(.7,1.2,.40),mat("holz")); bock(.42,.25,.34,-.12,zig=1,t=t); wz=.05; leck(2.4); cam((.04,-2.35,1.55),(.04,.1,1.66),47)
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
