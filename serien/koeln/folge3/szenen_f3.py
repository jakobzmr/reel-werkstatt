# szenen_f3.py timing.json ORDNER still t.. | seg i n : "Auftrag in Duesseldorf". Kulissen: Bad (0), Buero (20), Strasse mit Ortsschild (30), Bulli innen (40), Haustuer (50)
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); buero_q=q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")]; exec(buero_q)
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["jansen"]=dict(w=.21,sl="navy",pt="cord",hd="handW",hw=.232,d=.78)
LX,LY,LZ=1.22,.30,1.06   # Leck am Rohr rechts
NX,NZ=.42,1.34           # Nische hinter der Fliese
def bad():
    w=mat("bad_wand"); box(None,(0,0,-.05),(3,6,.1),mat("bad_boden"),us=1.4); box(None,(0,0,.05),(2.9,5.8,.10),mat("wasser",1,.18)); y=1.45
    box(None,(-.72,y,1.35),(1.76,.1,2.7),w,us=.9); box(None,(1.08,y,1.35),(.80,.1,2.7),w,us=.9); box(None,(NX,y,.545),(.52,.1,1.09),w,us=.9); box(None,(NX,y,2.145),(.52,.1,1.11),w,us=.9)
    for q in(-1,1): box(None,(q*1.42,-.6,1.35),(.1,4.2,2.7),w,us=.9)
    box(None,(0,-.6,2.72),(3,4.2,.1),mat("decke")); box(None,(NX,2.0,NZ),(.62,.05,.62),mat("ziegelrot")); [box(None,(NX+q*.29,1.75,NZ),(.05,.5,.6),mat("ziegelrot")) for q in(-1,1)]; box(None,(NX,1.75,1.065),(.6,.5,.05),mat("holz"))
    m=mat("weiss"); box(None,(-.98,1.0,.36),(.80,.75,.52),m); box(None,(-.98,1.0,.60),(.66,.60,.05),mat("wasser")); [box(None,(-.98+a*.37,1.0,.63),(.06,.75,.05),m) for a in(-1,1)]; [box(None,(-.98,1.0+a*.35,.63),(.80,.05,.05),m) for a in(-1,1)]
    limb(None,(-1.25,1.38,.95),(-1.25,1.20,.95),.02,.02,mat("messing")); box(None,(-.92,1.385,1.72),(.52,.03,.66),mat("gold")); box(None,(-.92,1.365,1.72),(.44,.02,.58),mat("grau",1,.25))
    limb(None,(1.30,LY,.1),(1.30,LY,2.7),.028,.028,mat("kupfer")); limb(None,(1.30,-1.6,.55),(1.30,1.4,.55),.022,.022,mat("kupfer")); lathe(None,[(.045,-.06),(.045,.06)],mat("messing"),n=8,loc=(1.30,LY,LZ))
    lathe(None,[(.05,0),(.05,.07),(.03,.12)],mat("yel"),n=8,loc=(-.30,-.55,.10),rot=(0,0,0))
def bulli(x,y,f=1,sch=0):   # Lieferwagen, f=1 faehrt nach rechts; kein Markenzeichen
    e=empty(None,(x,y,.0+sch)); W_=mat("bulliW"); g=mat("glas",1,.15); box(e,(0,0,.98),(3.5,1.55,1.12),W_); box(e,(-f*.18,-.785,.98),(2.5,.03,1.08),mat("bulli")); box(e,(f*1.42,-.785,.70),(.66,.03,.54),mat("bulliG")); box(e,(-f*1.60,-.785,.70),(.34,.03,.54),mat("bulliG"))
    box(e,(-f*.12,0,1.80),(3.1,1.45,.56),W_); box(e,(f*1.42,0,1.66),(.42,1.42,.40),g,(0,f*.55,0)); [box(e,(f*a,-.735,1.80),(.62,.03,.36),g) for a in(.98,.18,-.60,-1.30)]
    box(e,(f*1.78,0,.62),(.10,1.6,.20),mat("grauD")); box(e,(-f*1.78,0,.62),(.10,1.6,.20),mat("grauD")); lathe(e,[(.10,-.03),(.10,.03)],mat("yel",1,.6),n=10,loc=(f*1.755,-.52,.92),rot=(0,pi/2,0))
    for a in(-1.08,1.12): lathe(e,[(.33,-.11),(.33,.11)],mat("gummi"),n=14,loc=(a,-.70,.33),rot=(pi/2,0,0)); lathe(e,[(.17,-.02),(.17,.02)],mat("grau"),n=10,loc=(a,-.82,.33),rot=(pi/2,0,0))
    for z in(.0,.22): limb(e,(-1.6,-.35+z*2,2.18),(1.1,-.35+z*2,2.18),.035,.035,mat("kupfer" if z else "grau"),n=6)
    [box(e,(a,0,2.10),(.05,1.3,.06),mat("dark")) for a in(-1.2,.7)]; return e
def strasse():
    X=30; box(None,(X,8,-.06),(60,34,.1),mat("wiese"),us=2.2); box(None,(X,3.0,-.02),(60,3.4,.06),mat("asphalt"),us=2.0); [box(None,(X+n*2.2,3.0,.015),(1.1,.09,.01),mat("weiss")) for n in range(-9,10)]; box(None,(X,24,12),(80,.1,40),mat("him_b",1,1.0)); box(None,(X,23.5,2.2),(40,.1,4.6),mat("sky",1,.75))
    for x in(-6.5,-4.4,3.6,5.6,8): lathe(None,[(.10,0),(.08,1.3)],mat("holzD"),n=6,loc=(X+x,7.5+x*.2,0)); lathe(None,[(.3,.9),(.85,1.6),(.7,2.5),(.15,3.2)],mat("grueng"),n=8,loc=(X+x,7.5+x*.2,0))
    for x in(-9,-6,-3,0,3,6,9): lathe(None,[(.05,0),(.05,.85)],mat("weiss"),n=6,loc=(X+x,5.0,0))
    schild_(X+.12,1.1)
def schild_(x,y): box(None,(x,y,2.42),(1.32,.05,.76),mat("s_ort")); [limb(None,(x+q*.52,y+.05,0),(x+q*.52,y+.05,2.8),.03,.03,mat("steel"),n=6) for q in(-1,1)]
def haus():
    X=50; box(None,(X,1,-.05),(6,6,.1),mat("putz"),us=1.5); box(None,(X-1.75,1.0,1.4),(2.5,.12,3.0),mat("putz"),us=1.5); box(None,(X+1.75,1.0,1.4),(2.5,.12,3.0),mat("putz"),us=1.5); box(None,(X,1.0,2.62),(1.0,.12,.70),mat("putz"),us=1.5); [box(None,(X+q*.53,.97,1.13),(.10,.18,2.26),mat("weiss")) for q in(-1,1)]; box(None,(X,.97,2.24),(.96,.17,.10),mat("weiss"))
    box(None,(X+.82,.92,1.52),(.30,.03,.17),mat("s_jansen")); lathe(None,[(.018,0),(.018,.02)],mat("gold"),n=8,loc=(X+.82,.91,1.34),rot=(pi/2,0,0)); box(None,(X,3.2,1.4),(3,.1,3),mat("tapete"),us=1.2); box(None,(X,2.2,-.0),(1.6,2.4,.03),mat("teppich")); box(None,(X+.2,3.12,1.7),(.5,.03,.6),mat("gold")); box(None,(X+.2,3.10,1.7),(.42,.02,.52),mat("fenster"))
    for q in(-1,1):
        lathe(None,[(.13,0),(.17,.30)],mat("ziegelrot"),n=10,loc=(X+q*.84,.70,0)); lathe(None,[(.10,.28),(.24,.50),(.20,.78),(.04,.96)],mat("grueng"),n=9,loc=(X+q*.84,.70,0)); [lathe(None,[(.01,-.03),(.035,0),(.01,.03)],mat("blumen"),n=6,loc=(X+q*.84+.18*cos(n*1.3),.70-.20*abs(sin(n*1.1)),.45+.06*n)) for n in range(6)]
def innenraum():
    X=40; d=mat("grauD"); box(None,(X,2.3,1.3),(1.9,.05,2.2),d); box(None,(X,2.26,1.75),(1.1,.03,.45),mat("him_b",1,1.0)); [box(None,(X+q*.98,1.0,1.3),(.06,2.6,2.2),mat("bulliW")) for q in(-1,1)]; [box(None,(X+q*.94,.35,1.62),(.03,.75,.42),mat("him_b",1,.9)) for q in(-1,1)]; box(None,(X,1.0,2.12),(2.0,2.6,.06),mat("decke"))
    [box(None,(X+q*.40,.52,.98),(.50,.16,.95),mat("schwarz")) for q in(-1,1)]; box(None,(X,-.42,.72),(2.0,.45,.62),mat("schwarz")); box(None,(X,-.42,1.04),(2.0,.50,.04),d)
    for n in range(4): limb(None,(X-.78+n*.07,2.2,.9+n*.06),(X-.80+n*.07,.95,1.85+n*.04),.03,.03,mat(("kupfer","grau","kupfer","messing")[n]),n=7)
    box(None,(X+.62,1.5,1.12),(.5,.3,.3),mat("rotkiste"))
bad(); strasse(); buero(); haus(); innenraum(); welt(.55)
al((-.9,-2.2,2.5),50,1.0,(1,.95,.86),(0,.2,1.2)); al((1.0,-1.6,2.5),24,.8,(.82,.92,1),(.1,.3,1.1)); al((0,.8,2.6),16,.9,(1,.97,.9),(0,1.2,0))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); al((26,-6,9),1700,3,(1,.95,.86),(30,2,1.2)); al((40,-2.2,2.4),44,1.1,(1,.95,.88),(40,.3,1.3)); al((40,1.4,2.0),8,.5,(1,.95,.88),(40,1.4,1)); al((49,-2.4,2.9),95,1.4,(1,.96,.9),(50,.6,1.3)); al((50,2.2,2.5),20,.6,(1,.86,.66),(50,2.2,0)); NL=al((NX,1.62,1.62),2.2,.12,(1,.86,.55),(NX,1.8,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
KOPF=[((-.38,-.14,.52),(-.185,-.10,.74),{"dir":(.25,0,1)}),((.38,-.14,.52),(.185,-.10,.74),{"dir":(-.25,0,1)})]
FALT=[((-.30,-.14,.24),(-.035,-.32,.38),{"dir":(.15,-.1,1)}),((.30,-.14,.24),(.035,-.32,.38),{"dir":(-.15,-.1,1)})]
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m,fz,knick=0):   # Zigarette, wird nie angezuendet
    h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15+knick,0,.15); stange(c)
    if fz: l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel"))
def glas(b,p):   # Altbierglas
    e=empty(b,p); lathe(e,[(.050,-.10),(.054,-.09),(.058,.09),(.058,.10)],mat("altbraun"),n=14,smooth=False); lathe(e,[(.056,.10),(.060,.125),(.03,.14)],mat("weiss"),n=14)
def kleindom(x,y,z,s=1):
    e=empty(None,(x,y,z)); e.scale=(s,)*3; a=mat("dom_aussen",1,.25); box(e,(0,.05,.10),(.12,.16,.20),a); lathe(e,[(.09,0),(.005,.09)],a,1,1,n=4,loc=(0,.05,.20),rot=(0,0,pi/4))
    for q in(-1,1): box(e,(q*.095,0,.14),(.075,.075,.28),a); lathe(e,[(.05,0),(.045,.02),(.002,.22)],a,n=6,loc=(q*.095,0,.28)); [box(e,(q*.095,-.039,h),(.022,.004,.07),mat("yel",1,2.5)) for h in(.08,.20)]
    box(e,(0,-.032,.13),(.035,.004,.06),mat("yel",1,2.5)); box(e,(0,-.032,.03),(.035,.004,.06),mat("holzD"))
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0
    offen=any(q[2]=="wand" and q[0]<=a for q in TJ["shots"]) or k.get("offen"); was=next((q[3]["was"] for q in TJ["shots"] if q[2]=="wand"),"fass"); inbad=s in("bad","rauche","can","dragan","fliese","wand","willi","knien","jansen","trost","starren","qual","can_tuer","fall")
    NL.data.energy=2.2 if offen else 0
    def leck(st=1):   # Wasser spritzt aus dem Rohr
        R=random.Random(6)
        for n in range(26):
            v=(R.random()+t*1.9)%1; w=R.uniform(-.7,.7); h=R.uniform(.2,1.1); x=LX-v*(.45+.35*R.random())*st; z=LZ+h*v*.5-1.0*v*v
            if z>.12: box(None,(x,LY-.05+w*v*.35,z),(.016,.016,.034),mat("nass",1,.5),(n,n*2,0))
        for n in range(5): r0=(t*.6+n*.2)%1; lathe(None,[(.10+.5*r0,.101),(.12+.5*r0,.104)],mat("weiss",1,.1),n=14,loc=(.75,.1,0),cap=False) if r0<.75 else None
    def nische():
        if not offen: box(None,(NX,1.45,NZ),(.52,.10,.52),mat("kachel")); return
        R=random.Random(1); [box(None,(NX+(-.27 if n%2 else .27)+R.uniform(-.015,.015),1.395,NZ-.24+n*.04),(.05,.02,.045),mat("putz"),(0,R.uniform(0,2),0)) for n in range(13)]
        if was=="fass":
            lathe(None,[(.13,-.17),(.155,-.10),(.16,0),(.155,.10),(.13,.17)],mat("fassK",1,.15),n=14,loc=(NX-.02,1.72,1.29)); limb(None,(NX-.02,1.57,1.17),(NX-.02,1.47,1.17),.012,.012,mat("messing")); limb(None,(NX-.02,1.48,1.17),(NX-.02,1.48,1.13),.012,.010,mat("messing")); box(None,(NX-.02,1.50,1.20),(.015,.015,.05),mat("schwarz")); lathe(None,[(.022,0),(.024,.10)],mat("koelsch",1,.4),n=10,loc=(NX+.17,1.55,1.09)); lathe(None,[(.024,.10),(.025,.125)],mat("weiss"),n=10,loc=(NX+.17,1.55,1.09))
        else:
            kleindom(NX,1.70,1.09,.95)
            for q in(-1,1): lathe(None,[(.018,0),(.018,.06)],mat("weiss"),n=8,loc=(NX+q*.20,1.58,1.09)); lathe(None,[(.002,.06),(.008,.075),(.001,.10+.008*sin(t*17+q))],mat("flamme",1,5),n=6,loc=(NX+q*.20,1.58,1.09))
    if inbad: leck(); nische()
    def willi(loc,rz,g=0,**kw):
        z=.03*tk; ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]
        if g==1: ar[1]=((.39,-.18,.36+z),(.31,-.38,.56+z*2),{"point":1,"dir":(.3,-.35,.9)})
        if g==2: ar=[((-.42,-.10,.26),(-.42,-.30,.40+z),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-z),{"dir":(.4,-.5,.7)})]
        ar=kw.pop("arms",ar); kw.setdefault("jaw",j("W")); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,ar,**kw)
    def dragan(loc,rz,**kw):
        kw.setdefault("jaw",j("D",.020)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); ar=kw.pop("arms",[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})]); return figur("dragan",loc,rz,ar,**kw)
    def can(loc,rz,**kw):
        kw.setdefault("jaw",j("C",.03)); kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(-.02,.04*tk,.05)); return figur("can",loc,rz,kw.pop("arms",HANG),**kw)
    def jansen(loc,rz,**kw):
        kw.setdefault("jaw",j("J",.028)); kw.setdefault("blink",bl(3)); kw.setdefault("hrot",(0,.04*tk,.05*sin(t*1.8))); return figur("jansen",loc,rz,kw.pop("arms",FALT),**kw)
    AUF=[((-.33,-.14,.26),(-.34,-.32,.46+.03*tk),{"dir":(-.3,-.3,1)}),((.33,-.14,.26),(.34,-.32,.46-.03*tk),{"dir":(.3,-.3,1)})]
    # ---------- Buero ----------
    if s=="marlies":
        X=20; g=k.get("g",0); y=k.get("yell"); arm=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.32,-.12,.24),(.20,-.34,.10),{})]
        if g==2: arm=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})]
        m=figur("marlies",(X-.02,.30),.05 if not y else .30,arm,hrot=(.03-.06*(1 if y else 0),.04*tk,.06*sin(t*1.9)+(.25 if g==1 else 0)),jaw=j("M",.034 if y else .024),blink=max(bl(2),.3 if g==1 else 0),anger=.4,lean=-.06)
        if g!=2: h=empty(m[1],(-.150,-.11,.80)); h.rotation_euler=(.1,.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.24),R); box(h,(.02,-.01,.115),(.075,.075,.06),R); box(h,(.032,-.03,-.115),(.09,.085,.06),R)
        else: box(m[1],(.17,-.46,.47),(.33,.012,.37),mat("rechnungJ"),(-.12,0,.05))
        if y: cam((X+.10,-1.75+.10*p,1.40),(X-.02,.2,1.42),36)
        elif k.get("still"): cam((X+.12,-1.30+.10*p,1.36),(X+.12,.0,1.27),33)
        elif g: cam((X+.05,-1.75,1.42),(X+.02,.1,1.33),37)
        else: cam((X+.22,-2.35+.15*p,1.42),(X+.02,.1,1.32),41)
    if s=="willi_b":
        X=19.35; st=k.get("starr"); m=willi((X,.28,0),.18,arms=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.36,-.16,.30),(.16,-.42,.44),{"dir":(-.2,-.1,1)})],hrot=(.10 if wh is None or st else .02,.03*tk,.05),anger=k.get("an",.5) if not st else 0,blink=0 if st else bl(0)); box(m[1],(.14,-.48,.54),(.20,.008,.15),mat("zettelD"),(-.2,0,.08)); cam((X+.08,-1.55+.1*p,1.50),(X+.05,.1,1.46),42)
    # ---------- Strasse ----------
    if s=="fahrt":
        X=30; h=k.get("heim"); f=-1 if h else 1; x=X-3.4+6.2*p if not h else X+3.0-6.6*p; bulli(x,2.2,f,.018*sin(t*23)); cam((X-.2,-4.6,1.55),(X-.1,3,1.50),52)
        for n in range(6): v=(t*1.6+n*.17)%1; lathe(None,[(.02,-.05-.10*v),(.05+.12*v,0),(.02,.05+.10*v)],mat("rauch"),n=7,loc=(x-f*(1.9+v*.9),1.9,.30+v*.35))
    if s=="schild": bulli(29.3,2.35,1,.0); cam((30.12,-2.0+.4*p,1.75),(30.12,1.1,2.22),46)
    if s=="grenze":
        X=30; bulli(X-1.9,3.4); m=willi((X-.02,.05,0),-.02,g=k.get("g",0),arms=None or ([((-.30,-.18,.30),(.12,-.32,.30),{"dir":(1,-.1,.1)}),((.30,-.18,.26),(-.12,-.36,.24),{"dir":(-1,-.1,.1)})] if not k.get("g") else [((-.37,-.08,.22),(-.32,-.27,.10),{}),((.39,-.18,.36),(.31,-.38,.56+.03*tk),{"point":1,"dir":(.1,-.2,1)})]),anger=.7); dragan((X-.62,.75),.2); can((X-1.0,1.25),.2); cam((X+.08,-2.1+.1*p,1.50),(X+.08,.1,1.62),47)
    if s=="dragan_g": X=30; dragan((X+.02,.0),.05); bulli(X-1.9,3.4); cam((X+.08,-1.9,1.46),(X+.07,.1,1.60),47)
    if s=="can_g": X=30; can((X+.02,.0),.05,arms=AUF); bulli(X-1.9,3.4); cam((X+.08,-1.9,1.42),(X+.07,.1,1.57),47)
    if s=="titel": X=30; willi((X-.02,-.10,0),0,arms=KOPF,jaw=.032,anger=0,blink=0,hrot=(0,0,.05)); dragan((X-.60,.60),.2,blink=.35); can((X+.62,.50),-.15,jaw=.02); cam((X,-3.0,1.62),(X,.1,1.62),45)
    # ---------- Haustuer ----------
    if s=="tuer":
        X=50; q=ez((p-.45)/.4); d=empty(None,(X-.48,.97,0),-1.5*q if 1 else 0); d.rotation_euler[2]=1.35*q; box(d,(.48,0,1.1),(.96,.05,2.18),mat("bulliG")); lathe(d,[(.02,0),(.025,.05)],mat("gold"),n=8,loc=(.86,-.03,1.05),rot=(pi/2,0,0)); q>.1 and jansen((X+.02,1.55),0); cam((X+.05,-2.6+.2*p,1.45),(X+.02,1,1.35),45)
    if s=="jansen_t":
        X=50; g=k.get("g"); ar=[((-.40,-.10,.30),(-.52,-.28,.50+.03*tk),{"dir":(-.6,-.3,.6)}),((.40,-.10,.30),(.52,-.28,.50-.03*tk),{"dir":(.6,-.3,.6)})] if g==1 else [HANG[0],((.34,-.18,.32),(.18,-.42,.44+.02*tk),{"dir":(-.2,-.2,1)})]
        m=jansen((X+.0,.72),.02,arms=ar,hrot=(-.04,.05*tk,.05)); g==2 and glas(m[1],(.16,-.48,.55+.02*tk)); cam((X+.02,-1.1+.08*p,1.52),(X+.0,.7,1.48),42)
    if s=="willi_t":
        X=26.4; w=k.get("wehr"); bulli(X+.6,3.6); m=willi((X,.05,0),0,arms=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.18,.36),(.22,-.48,.46),{"dir":(.0,-.3,1)})] if w else [((-.34,-.12,.26),(-.05,-.30,.32),{"dir":(.5,-.2,.5)}),((.37,-.08,.22),(.32,-.27,.10),{})],anger=.3 if w else 0,hrot=(.04,.04*tk,.06)); can((X-.66,.9),.2); dragan((X+.68,.9),-.2); cam((X+.02,-1.75+.1*p,1.50),(X,.1,1.47),43)
    # ---------- Bad ----------
    if s=="bad": jansen((-.52,.62),.35,arms=KOPF); willi((.02,.35,0),.55,hrot=(.05,0,.35)); dragan((.52,.78),.2); can((-.88,.15),.4); leck(1.6); cam((-.05,-2.55+.25*p,1.52),(.08,.4,1.20),50)
    if s=="rauche":
        fz=k.get("feuer",0); sl=k.get("strahl") and u>.25; w=k.get("weg"); ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)}) if fz else ((.34,-.16,.26),(.13,-.27,.36),{"dir":(-.6,.1,.1)}) if w else ((.37,-.08,.22),(.32,-.27,.10),{})]
        m=willi((-.10,.10,0),0,arms=ar,hrot=(.0,.03*tk,-.08 if sl else (.45 if p<.55 else .1) if w else .05*sin(t*1.5)),blink=1 if sl else .35); w or zigi(m,fz,.9 if k.get("strahl") and u>.5 else 0); dragan((-.62,.95),.2,blink=.35 if not k.get("strahl") else 0) if 1 else 0; can((.58,1.02),-.2)
        if sl:
            A_=Vector((LX,LY,LZ)); Z_=Vector((-.03,-.30,1.525)); P=[A_.lerp(Z_,n/8)+Vector((0,0,.34*sin(pi*n/8)*.6)) for n in range(9)]; [limb(None,P[n],P[n+1],0.015+.004*sin(t*40+n),.015,mat("nass",1,.45),n=6) for n in range(8)]; R=random.Random(i)
            for n in range(30): d=Vector((R.uniform(-1,1),R.uniform(-1,.2),R.uniform(-.6,1)))*R.uniform(.03,.24); box(None,Z_+d,(.014,.014,.022),mat("nass",1,.6),(n,n,0))
        cam((-.04,-1.6+.1*p,1.52),(-.05,.1,1.50),42)
    if s=="can": can((-.06,.12),.0,arms=AUF if not k.get("g") else KOPF); cam((-.02,-1.5,1.46),(-.03,.1,1.42),43)
    if s=="can_tuer": can((-.06,.0),.0,arms=[HANG[0],((.38,-.10,.50),(.40+.08*sin(t*12),-.20,.80),{"dir":(.15*sin(t*12),-.1,1)})],hrot=(-.05,.06*tk,.05),jaw=j("C",.036)); willi((.55,.75,0),-.35,blink=0,hrot=(0,0,-.35)); jansen((-.68,.85),.3,blink=0,hrot=(0,0,.35)); cam((-.02,-1.65,1.50),(-.02,.1,1.46),44)
    if s=="dragan": g=k.get("g"); dragan((-.10,.12),.02,arms=[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.33,-.16,.30),(.19,-.38,.46+.03*tk),{"point":1,"dir":(.35,.1,.9)})] if g else None or [((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})]); cam((-.02,-1.5,1.50),(-.06,.1,1.48),42)
    if s=="fliese":
        q=ez((p-.60)/.3); z=.03*max(0,sin(u*19)) if u<.7 else 0; figur("dragan",(-.06,.86),2.35,[((-.28,-.18,.30),(-.14,-.44+z,.44),{"dir":(.2,-.8,.4)}),((.28,-.18,.30),(.12,-.44+z,.44),{"dir":(-.2,-.8,.4)})],hrot=(0,0,0),blink=.35); willi((-.74,.55,0),.9,hrot=(0,0,.5)); cam((.12,-1.6+.15*p,1.52),(.10,1.2,1.32),47)
        if q>.02 and 0: box(None,(NX-.3*q,1.2-.3*q,NZ),(.5,.05,.5),mat("kachel"),(0,0,.4*q))
    if s=="wand": cam((NX-.06+.06*p,.42+.22*p,1.42),(NX,1.6,NZ-.02),43)
    if s=="willi": willi((-.12,.10,0),-.02,g=k.get("g",0),anger=k.get("an",.35),jaw=j("W",.034)); can((-.66,1.0),.3); cam((-.02,-1.65,1.50),(-.03,.1,1.48),43)
    if s=="knien": m=willi((-.10,.05,-.50),.0,arms=FALT,hrot=(.10,.02*tk,.05),blink=.55); can((.50,.70,-.10),-.25,hrot=(.05,0,-.3)); dragan((-.66,.90),.25); cam((-.02,-1.75+.1*p,1.12),(-.02,.1,1.08),44)
    if s=="jansen":
        L=k.get("leis"); w=k.get("wein"); ar=[((-.30,-.16,.32),(-.03,-.30,.46),{"dir":(.3,.1,.9)}),((.30,-.16,.32),(.05,-.33,.44),{"dir":(-.3,.1,.9)})]
        if L: ar=[HANG[0],((.33,-.18,.34),(.05,-.36,.535),{"point":1,"dir":(-.08,.05,1)})]
        if k.get("beicht"): ar=[((-.42,-.08,.34),(-.50,-.22,.62+.03*tk),{"dir":(-.4,-.2,1)}),((.42,-.08,.34),(.50,-.22,.62-.03*tk),{"dir":(.4,-.2,1)})]
        m=jansen((-.10,.12),.02,arms=ar,jaw=j("J",.036 if k.get("beicht") else .026),blink=.75 if w else 0 if L or k.get("beicht") else bl(3),hrot=(.06 if w else 0,.05*sin(t*9)*(1 if w else .4),.30*sin(t*2.6) if L else .04),lean=.05 if L else 0)
        if w:   # Traenen
            for q in(-1,1): v=(t*.9+.4*(q>0))%1; lathe(m[2],[(.002,.016),(.008,0),(.003,-.007)],mat("nass",1,.6),n=6,loc=(q*.05,-.135-.012*v,.0-.085*v))
        cam((-.02,-1.55+.1*p,1.52),(-.06,.1,1.49),41)
    if s=="trost":
        w=willi((-.30,.12,0),.25,blink=max(bl(0),.4),hrot=(.05,.03*tk,.25)); m=jansen((.34,.16),-.12,hrot=(.18,.10,-.1),blink=.8,jaw=0); limb(w[1],(.25,0,.47),(.46,-.06,.45),.08,.06,mat("gruen")); limb(w[1],(.46,-.06,.45),(.60,-.26,.44),.06,.045,mat("gruen")); hand(w[1],(.60,-.27,.44),(.35,-.5,-.6),mat("handW")); cam((.02,-2.15+.12*p,1.50),(.02,.1,1.42),48)
    if s=="starren": willi((-.10,.05,0),.0,blink=0,hrot=(0,0,0)); jansen((-.60,.42),.12,blink=0,arms=KOPF if not k.get("still") else FALT); dragan((.52,.40),-.1,blink=0); can((.16,.95),0,blink=0); cam((-.02,-2.2+.25*p,1.55),(-.02,.2,1.42),46)
    if s=="qual":
        z=.012*sin(t*37); jansen((-.62,.75),.25,blink=0,hrot=(0,0,.3)); can((.60,.90),-.25,blink=0,hrot=(0,0,-.2)); willi((-.06+z,.05,0),0,arms=[((-.33,-.16,.34),(-.08,-.22,.52),{"dir":(.4,.0,.8)}),((.33,-.16,.34),(.08,-.22,.50),{"dir":(-.4,.0,.8)})],anger=1,blink=.8,hrot=(-.06-.06*p,z*3,.10*sin(t*8)),jaw=j("W",.030)); cam((-.02,-1.75+.45*p,1.52),(-.05,.1,1.53),41)
    if s=="fall":
        q=min(1,u/.42)**2; can((.62,.25),-.5,hrot=(.1,0,-.3),blink=0); jansen((-.66,.35),.4,blink=0,arms=KOPF); r=willi((-.02,-.42,0),0,arms=HANG,blink=0 if q<1 else 1,jaw=.0 if q<1 else .012,hrot=(0,0,0)); r[0].rotation_euler=(-1.42*q,0,0); r[0].location[2]=.10*q
        if u>.42:
            R=random.Random(4); v=u-.42
            for n in range(60): an=R.uniform(0,6.28); w=R.uniform(.3,1.3); h=.12+R.uniform(1.2,3.6)*v-4.9*v*v; h>.11 and box(None,(cos(an)*w*v,.2+sin(an)*w*v-.1,h),(.03,.03,.05),mat("nass",1,.5),(n,n*2,v*5))
            [lathe(None,[(.3+v*.9+n*.15,.101),(.34+v*.9+n*.15,.112)],mat("weiss",1,.15),n=18,loc=(0,.2,0),cap=False) for n in range(3)]
        cam((0,-2.75,1.75),(0,.1,.95),50)
    # ---------- Bulli innen ----------
    if s=="bulli":
        X=40; hb=.008*sin(t*21); willi((X+.33,.22,-.42+hb),.0,arms=[((-.36,-.20,.24),(-.17,-.42,.34),{"dir":(.2,-.2,1)}),((.36,-.20,.24),(.15,-.42,.34),{"dir":(-.2,-.2,1)})],hrot=(0,.03*tk,.05 if wh!="W" else -.05),blink=max(bl(0),.2)); dragan((X-.36,.24,-.36+hb),.0,hrot=(.02,0,.2)); jansen((X-.02,1.05,.02+hb),0,arms=[((-.34,-.12,.30),(-.26,-.34,.44),{"dir":(0,-.4,.8)}),((.34,-.12,.30),(.26,-.34,.44),{"dir":(0,-.4,.8)})],hrot=(-.03,.05*tk,.04),jaw=j("J",.034)); 
        P=[Vector((X+.33+.17*cos(n*pi/6),-.20,.97+.17*sin(n*pi/6)*.8)) for n in range(13)]; [limb(None,P[n],P[n+1],.014,.014,mat("dark"),n=6) for n in range(12)]; cam((X,-2.05+.08*p,1.52),(X,.3,1.40),51)
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
