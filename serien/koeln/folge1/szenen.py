# szenen.py timing.json ORDNER still t.. | seg i n : "Notdienst an Weiberfastnacht", 12 Bilder je Sekunde, eine Datei je Bild
import os,sys,json,time
exec(open(os.path.dirname(os.path.abspath(__file__))+"/figuren.py").read())
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
# ---------- Kulissen: Flur (0), Klo (10), Buero (20), Hof mit Schild (30) ----------
def flur():
    box(None,(0,2,-.05),(3,11,.1),mat("diele"),us=1.4)
    for x in(-1.35,1.35): box(None,(x,2,.55),(.1,11,1.1),mat("taefer"),us=1.1); box(None,(x,2,1.9),(.09,11,1.7),mat("putz"),us=1.5); box(None,(x*.975,2,1.12),(.06,11,.05),mat("holzD"))
    box(None,(0,2,2.75),(3,11,.1),mat("putz"),us=1.5); [box(None,(0,y,2.66),(2.7,.14,.12),mat("holzD")) for y in(-1,.6,2.2,3.8,5.4)]
    box(None,(0,6.6,1.3),(3,.1,2.8),mat("taefer"),us=1.2); box(None,(.2,6.52,1.85),(1.5,.03,.45),mat("s_brauhaus")); T=mat("holz")
    for y,sg in((1.35,"s_klo"),(3.1,"s_klo")): box(None,(-1.285,y,1.0),(.05,.86,2.0),T); box(None,(-1.25,y,1.55),(.02,.40,.17),mat(sg))
    R=random.Random(5)
    for j,y in enumerate((-.4,.9,2.4,4.2)):   # Luftschlangen und Wimpel
        for i in range(12): x=-1.2+i*.218; z=2.50-.17*sin(pi*(i+.5)/12); box(None,(x,y,z),(.11,.008,.15),mat(("red","weiss","yel","tuerk","pink")[(i+j)%5]),(0,R.uniform(-.2,.2),0))
    for i in range(70): box(None,(R.uniform(-1.2,1.2),R.uniform(-1.6,4),.003),(.035,.035,.004),mat(("red","yel","tuerk","pink","weiss")[i%5]),(0,0,R.uniform(0,3)))
def klo():
    X=10; W_=mat("fl_wand"); box(None,(X,1,-.05),(5,9,.1),mat("fl_boden"),us=1.6)
    box(None,(X-1.62,1.0,1.3),(.96,.1,2.8),W_,us=1.1); box(None,(X+1.03,1.0,1.3),(2.06,.1,2.8),W_,us=1.1); box(None,(X-.57,1.0,2.42),(1.14,.1,.64),W_,us=1.1)
    for x in(-1.14,0): box(None,(X+x,.97,1.05),(.08,.16,2.1),mat("holzD"))
    box(None,(X-.57,.97,2.12),(1.22,.16,.08),mat("holzD")); box(None,(X-.57,.90,2.32),(.5,.02,.21),mat("s_klo"))
    for x in(-2.0,2.0): box(None,(X+x,0,1.3),(.1,7,2.8),W_,us=1.1)
    box(None,(X,1,2.72),(5,9,.1),mat("decke")); box(None,(X-.6,3.6,1.3),(3.4,.1,2.8),mat("taefer"),us=1.2); [box(None,(X-.6+q*1.6,2.3,1.3),(.1,2.7,2.8),mat("taefer"),us=1.2) for q in(-1,1)]
    g=mat("grau"); lathe(None,[(.075,0),(.075,2.7)],g,n=12,loc=(X+.62,.72,0)); [lathe(None,[(.094,0),(.094,.09)],mat("grauD"),n=12,loc=(X+.62,.72,z)) for z in(.35,1.62,2.3)]; lathe(None,[(.055,0),(.055,.11)],mat("grauD"),n=12,loc=(X+.62,.70,1.02),rot=(pi/2,0,0)); lathe(None,[(.043,0),(.043,.012)],mat("dark"),n=12,loc=(X+.62,.592,1.02),rot=(pi/2,0,0)); limb(None,(X+.62,.72,.46),(X+1.4,.72,.36),.06,.06,g)
    w=mat("weiss"); lathe(None,[(.10,0),(.11,.18),(.18,.34),(.20,.40)],w,1,1.2,n=14,loc=(X+1.42,.46,0)); lathe(None,[(.205,.40),(.205,.43)],mat("holzD"),1,1.2,n=14,loc=(X+1.42,.46,0)); box(None,(X+1.42,.84,.68),(.44,.18,.36),w); limb(None,(X+1.6,.88,.86),(X+1.6,.92,2.2),.02,.02,g)
    lathe(None,[(.05,0),(.05,.10)],w,n=10,loc=(X+1.02,.90,.72),rot=(0,pi/2,0))
def rkiste(x,y,rz=0): e=empty(None,(x,y,0),rz); box(e,(0,0,.16),(.52,.26,.30),mat("rotkiste")); box(e,(0,0,.32),(.53,.27,.03),mat("grauD")); limb(e,(-.12,0,.37),(.12,0,.37),.012,.012,mat("dark"))
def buero():
    X=20; box(None,(X,0,-.05),(5,6,.1),mat("teppich"),us=1.5); box(None,(X,.95,1.3),(5,.1,2.8),mat("tapete"),us=1.1); [box(None,(X+q*1.9,0,1.3),(.1,6,2.8),mat("tapete"),us=1.1) for q in(-1,1)]; box(None,(X,0,2.7),(5,6,.1),mat("decke"))
    box(None,(X-.68,.88,1.78),(.62,.04,.62),mat("fenster",1,.35)); box(None,(X+.72,.88,1.74),(.42,.02,.42),mat("kalender")); box(None,(X+.05,.88,2.16),(.80,.03,.40),mat("s_firma")); box(None,(X+1.25,.88,1.7),(.42,.02,.42),mat("pinnwand"))
    box(None,(X,-.18,.37),(1.5,.62,.74),mat("furnier")); box(None,(X,-.2,.765),(1.62,.74,.05),mat("eiche"),us=.7); box(None,(X+.50,-.04,.98),(.36,.32,.32),mat("beige")); box(None,(X+.50,-.205,.99),(.29,.01,.22),mat("monitor",1,.7)); box(None,(X+.50,-.02,.81),(.22,.2,.05),mat("beigeD"))
    box(None,(X-.47,-.22,.82),(.24,.20,.06),mat("red")); box(None,(X-.05,-.34,.797),(.22,.30,.012),mat("papier"),(0,0,.15)); lathe(None,[(.04,0),(.045,.09)],mat("weiss"),n=9,loc=(X-.68,-.36,.79)); box(None,(X-1.35,.70,.65),(.5,.44,1.3),mat("beigeD")); [box(None,(X-1.35,.475,z),(.42,.01,.02),mat("dark")) for z in(.35,.75,1.12)]
    for i in range(13): x=X-1.5+i*.25; z=2.56-.20*sin(pi*(i+.5)/13); box(None,(x,.55,z),(.13,.008,.17),mat(("red","weiss","yel","tuerk","pink")[i%5]))
def hof():
    X=30; box(None,(X,0,-.05),(6,6,.1),mat("estrich"),us=1.6); box(None,(X,.95,1.5),(6,.1,3.2),mat("ziegelrot"),us=1.3); box(None,(X+.10,.86,1.62),(1.26,.05,.63),mat("s_firma")); box(None,(X-1.55,.88,1.02),(.8,.06,2.04),mat("kellertuer"))
flur(); klo(); buero(); hof(); welt(.62)
for y in(-1.0,1.6,4.2): al((.1,y,2.55),34,.9,(1,.86,.66),(0,y+.3,0))
al((-.5,-2.6,2.2),46,1.0,(1,.93,.84),(0,.2,1.3))
al((9.2,-2.0,2.5),62,1.0,(1,.97,.92),(10.1,.4,1.0)); al((11.2,-1.4,2.5),26,.8,(.86,.93,1),(10.2,.4,1.1)); al((9.45,2.0,2.6),26,.7,(1,.84,.62),(9.45,1.8,0))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); al((29,-2.4,2.9),95,1.4,(1,.96,.9),(30,.3,1.3))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
rkiste(9.55,-.05,.3)
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
MUSS=[((-.28,-.12,.20),(-.075,-.25,.0),{"dir":(.35,-.2,-1)}),((.28,-.12,.20),(.075,-.25,.0),{"dir":(-.35,-.2,-1)})]
KOPF=[((-.38,-.14,.52),(-.185,-.10,.74),{"dir":(.25,0,1)}),((.38,-.14,.52),(.185,-.10,.74),{"dir":(-.25,0,1)})]
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and (w in wh or wh=="X") else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; still=k.get("still")
    def hops(n): return 0 if still else .022*abs(sin(t*6.2+n*1.7)), 0 if still else .05*sin(t*3.1+n*2.1)
    def jeck(n,q,loc,rz=0,**kw):   # wartender Jeck, tritt von einem Bein aufs andere
        h,w=hops(n); ruf=k.get("ruf"); arms=kw.pop("arms",KOPF if ruf else MUSS); kw.setdefault("hrot",(0,w*.8,w))
        kw.setdefault("jaw",(.030*min(1,.35+e) if wh=="X" else 0) if ruf else .012 if still else 0)
        return figur(q,(loc[0],loc[1],h),rz+w*.6,arms,**kw)
    def kuh(n,loc,rz=0,ab=0,**kw):
        kw.pop("anger",0)   # Pascal im Kuhkostuem, ab = Kopf abgenommen 0..1
        if ab: ha=((-.34,-.16,.22),(-.17,-.36,.18),{"dir":(.3,-.4,.8)}); hb=((.34,-.16,.22),(.17,-.36,.18),{"dir":(-.3,-.4,.8)}); r=figur("pascal",(loc[0],loc[1],0),rz,[ha,hb],hrot=(.10,0,.04*sin(t*3)),jaw=j("S"),blink=bl(3),**kw); kuhkopf(r[1],(0,-.46,.24),(-.25,0,.1),.86); return r
        r=jeck(n,"pascal",loc,rz,jaw=0,**kw); kuhkopf(r[1],(0,-.05,.79),(.05,.05*sin(t*3.1),0)); return r
    def schlange(ab=0,erste=1):
        if erste: jeck(0,"pirat",(.42,.25),-.1,jaw=j("R") if not k.get("ruf") else .028*min(1,.35+e),blink=bl(1))
        kuh(1,(-.10,1.15),.05,ab); jeck(2,"clown",(.62,1.55),-.12); jeck(3,"biene",(.18,2.1),0); jeck(4,"funke",(.70,2.6),-.1); jeck(5,"clown2",(-.05,3.0),.1); jeck(6,"biene",(.50,3.5),0); jeck(7,"clown",(.0,4.2),0); jeck(8,"funke",(.62,4.7),0)
    def willi(loc,rz,g=0,kis=0,**kw):
        z=.03*tk; ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]
        if g==1: ar[1]=((.39,-.18,.36+z),(.31,-.38,.56+z*2),{"point":1,"dir":(-.75,-.55,.12)})
        if g==2: ar=[((-.42,-.10,.26),(-.42,-.30,.40+z),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-z),{"dir":(.4,-.5,.7)})]
        kw.setdefault("jaw",j("W")); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1)))
        if kis: ar[0]=((-.33,-.03,.20),(-.33,-.07,-.06),{})
        r=figur("willi",loc,rz,ar,**kw)
        if kis: box(r[1],(-.33,-.07,-.33),(.40,.20,.26),mat("rotkiste")); box(r[1],(-.33,-.07,-.17),(.18,.03,.05),mat("dark"))
        return r
    def tuerjecken():   # die Schlange schaut durch die Klotuer
        X=10; jeck(0,"pirat",(X-.72,1.35),.12,jaw=(j("R") if not k.get("ruf") else .028*min(1,.35+e)),blink=bl(1)); jeck(2,"clown",(X-.30,1.62),-.1); kuh(1,(X-.62,2.1),.05); jeck(3,"biene",(X-1.02,1.95),.2); jeck(4,"funke",(X-.15,2.35),-.1); jeck(5,"clown2",(X-.95,2.75),.1)
    def maschine(x,y):   # Rohrreinigungsspirale mit Trommel, Feder laeuft in die Reinigungsoeffnung
        z=empty(None,(x,y,0)); box(z,(0,0,.05),(.42,.34,.06),mat("grauD")); dr=empty(z,(0,0,.30)); dr.rotation_euler=(t*14 if k.get("dreh") else .4,0,0); lathe(dr,[(.10,-.13),(.215,-.10),(.215,.10),(.10,.13)],mat("rotkiste"),n=10,rot=(0,pi/2,0)); box(dr,(0,0,.17),(.24,.05,.10),mat("yel")); [limb(z,(q*.19,.0,.06),(q*.17,0,.32),.014,.014,mat("dark")) for q in(-1,1)]
        P=[Vector((x+.15,y,.34)),Vector((x+.30,y+.02,.62)),Vector((x+.36,y+.16,.92)),Vector((10.62,.57,1.02))]; [limb(None,P[n],P[n+1],.017,.017,mat("steel")) for n in range(3)]
    X=10
    # ---------- Buero ----------
    if s=="marlies":
        X=20; g=k.get("g",0); arm=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.32,-.12,.24),(.20,-.34,.10),{})]
        if g==1: arm[1]=((.36,-.16,.40),(.36,-.32,.66+.03*tk),{"dir":(.2,-.2,1)})
        if g==2: arm=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})]
        y=k.get("yell"); m=figur("marlies",(X-.02,.30),.05 if not y else .30,arm,hrot=(.03-.06*(1 if y else 0),.04*tk,.06*sin(t*1.9)),jaw=j("M",.034 if y else .024),blink=bl(2),anger=.5,lean=-.06)
        if g!=2:
            h=empty(m[1],(-.150,-.11,.80)); h.rotation_euler=(.1,.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.24),R); box(h,(.02,-.01,.115),(.075,.075,.06),R); box(h,(.032,-.03,-.115),(.09,.085,.06),R)
        else: box(m[1],(.17,-.46,.50),(.26,.012,.35),mat("rechnung2"),(-.12,0,.05))
        lathe(m[2],[(.012,-.03),(.032,-.01),(.032,.012),(.012,.034)],mat("red"),n=9,loc=(0,-.155 if m[2].get("w") else -.15,-.012))   # Pappnase
        if y: cam((X+.10,-1.75+.10*p,1.40),(X-.02,.2,1.42),36)
        elif g==2: cam((X+.05,-1.75,1.42),(X+.02,.1,1.33),37)
        else: cam((X+.22,-2.35+.15*p,1.42),(X+.02,.1,1.32),41)
    if s=="koebes_tel":
        m=figur("koebes",(-.35,1.0),.25,[((-.36,-.08,.20),(-.30,-.26,.12),{}),((.40,-.10,.40),(.20,-.12,.66),{"dir":(-.12,0,1)})],hrot=(.0,-.05,.05*tk),jaw=j("K",.034),anger=1,blink=bl(4)); h=empty(m[1],(.165,-.11,.80)); h.rotation_euler=(.1,-.16,0); [box(h,q,z,mat("dark")) for q,z in(((0,0,0),(.045,.055,.24)),((-.02,-.01,.115),(.075,.075,.06)),((-.03,-.03,-.115),(.09,.085,.06)))]
        kuh(1,(.45,1.9),0); jeck(2,"clown",(.82,2.4),0); jeck(3,"biene",(.35,2.9),0); jeck(4,"funke",(.0,3.3),0); cam((.12,-.9,1.52),(-.12,1,1.52),40)
    # ---------- Flur ----------
    if s=="schlange":
        schlange(); figur("koebes",(-.62,.10),.42,[((-.42,-.10,.26),(-.44,-.30,.40+.04*tk),{"dir":(-.4,-.4,.8)}),((.42,-.10,.26),(.44,-.30,.42-.04*tk),{"dir":(.4,-.4,.8)})],jaw=j("K",.032),anger=1,blink=bl(4),hrot=(0,.05*tk,-.1)); cam((-.10,-2.9+.25*p,1.66),(.02,.6,1.26),44)
    if s=="koebes":
        kuh(1,(.55,1.4),0); jeck(2,"clown",(.20,1.9),0); jeck(3,"biene",(.75,2.3),0); jeck(4,"funke",(.1,2.9),0)
        g=k.get("g",0); ar=[((-.38,-.08,.22),(-.32,-.26,.10),{}),((.40,-.14,.34),(.30,-.36,.56+.03*tk),{"point":1,"dir":(.1,-.2,1)})] if g else [((-.42,-.10,.26),(-.42,-.30,.44+.04*tk),{"dir":(-.4,-.4,.8)}),((.42,-.10,.26),(.42,-.30,.44-.04*tk),{"dir":(.4,-.4,.8)})]
        figur("koebes",(-.12,.15),.10,ar,jaw=j("K",.034),anger=1,blink=bl(4),hrot=(-.02,.05*tk,0)); cam((.10,-1.55,1.50),(-.08,.1,1.50),42)
    if s=="zwei":   # Pirat und Willi im Flur
        jeck(0,"pirat",(.36,.10),-.55,jaw=j("R",.032),blink=bl(1),arms=[((-.36,-.14,.26),(-.38,-.34,.36+.03*tk),{"dir":(-.8,-.4,.25)}),MUSS[1]]); willi((-.40,.05,0),.42,kis=1,anger=.4,hrot=(.0,.03*tk,.12)); kuh(1,(.10,1.5),0); jeck(2,"clown",(.62,1.9),0); jeck(3,"biene",(-.25,2.3),0); jeck(4,"funke",(.35,2.9),0); cam((.0,-2.0,1.52),(-.02,.1,1.43),43)
    if s=="pirat":
        jeck(0,"pirat",(.05,.10),-.15,jaw=j("R",.034),blink=bl(1),arms=KOPF if k.get("g")==2 else [((-.36,-.14,.30),(-.34,-.34,.50+.03*tk),{"dir":(-.3,-.3,1)}),((.36,-.14,.30),(.34,-.34,.50-.03*tk),{"dir":(.3,-.3,1)})] if not k.get("zeig") else [((-.40,-.02,.50),(-.62,.10,.66),{"point":1,"dir":(-1,.45,.2)}),MUSS[1]]); kuh(1,(-.42,1.15),.1); jeck(2,"clown",(.55,1.6),0); jeck(3,"biene",(.05,2.1),0); jeck(4,"funke",(.55,2.8),0); cam((-.02,-1.55,1.52),(.02,.1,1.52),41)
    if s=="willi":
        willi((.05,.10,0),-.10,g=k.get("g",0),kis=not k.get("g"),anger=.5); kuh(1,(-.45,1.5),0); jeck(2,"clown",(.55,1.9),0); jeck(3,"biene",(.05,2.4),0); cam((.02,-1.6,1.52),(.03,.1,1.50),41)
    if s=="titel":   # Titelbild: Willi vorn, dahinter die verzweifelte Schlange
        willi((0,-.25,0),0,kis=1,anger=.3,jaw=.004,blink=0,hrot=(.0,0,.05)); jeck(0,"pirat",(.47,.35),-.25,jaw=.034,arms=KOPF); kuh(1,(-.47,.40),.2); jeck(2,"clown",(.22,1.05),-.1,jaw=.03,arms=KOPF); jeck(3,"biene",(-.16,1.35),0,jaw=.03); jeck(4,"funke",(.62,1.6),0,jaw=.03); jeck(5,"clown2",(-.55,1.7),0,jaw=.03,arms=KOPF); cam((0,-3.0,1.56),(0,.1,1.56),45)
    if s=="still":   # alle starren
        schlange(k.get("ab",0)); cam((.12,-1.9+.35*p,1.55),(.22,.9,1.42),40)
    if s=="kuh":
        ab=k.get("ab",0); jeck(2,"clown",(.50,1.55),-.1,hrot=(0,0,-.55)); jeck(0,"pirat",(.46,.75),.0,hrot=(0,0,-.75),jaw=.012); jeck(3,"biene",(-.52,1.6),0,hrot=(0,0,.4)); jeck(4,"funke",(.10,2.3),0); hu=.10*abs(sin(u*11)) if k.get("hust") and .1<u<.8 else 0; kuh(1,(-.10,.70),.03,ab,lean=hu); cam((-.04,-1.05+.12*p,1.52),(-.05,.7,1.46),43)
    # ---------- Klo ----------
    if s=="rohr":
        kl=k.get("klopf"); ar=[((-.36,-.08,.22),(-.31,-.27,.10),{}),((.36,-.14,.30),(.31,-.26,.46),{"dir":(-.1,-.2,1)})]
        if kl: q=.05*max(0,sin(u*19)); ar[1]=((.42,-.18,.40),(.36+q,-.30,.68),{"dir":(-.3,0,1)})
        tuerjecken(); figur("willi",(X+.24,.40),.10,ar,hrot=(0,.04 if kl else .34,.10),jaw=j("W"),blink=0 if kl else 1); figur("can",(X-.30,.02),-.55,HANG,hrot=(.03,0,-.1),blink=bl(5),jaw=j("C")); cam((X+.02,-2.45+.2*p,1.45),(X+.08,.4,1.32),46)
    if s=="willi_k":
        tuerjecken(); willi((X+.12,.15,0),-.05,g=k.get("g",0),anger=k.get("an",.5)); cam((X+.02,-1.55,1.50),(X+.05,.1,1.50),42)
    if s=="dragan":
        g=k.get("g",0); tuerjecken(); z=.03*tk; ar=[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})]
        if g==2: ar[1]=((.33,-.16,.34),(.26,-.38,.54),{"dir":(0,-.1,1)}); 
        if g==3: ar[1]=((.32,-.14,.32),(.17,-.33,.60+z),{"dir":(-.8,-.2,.6)})
        figur("dragan",(X+.10,.20),-.05,ar,hrot=(.04,0,.05*sin(t*1.7)),jaw=j("D",.020),blink=max(bl(6),.35)); cam((X+.0,-1.5,1.50),(X+.05,.1,1.48),41)
    if s=="can":
        tuerjecken(); g=k.get("g",0); ar=HANG if not g else [((-.33,-.14,.26),(-.34,-.32,.46+.03*tk),{"dir":(-.3,-.3,1)}),((.33,-.14,.26),(.34,-.32,.46-.03*tk),{"dir":(.3,-.3,1)})]
        if g==2: ar=MUSS
        r=figur("can",(X+.10,.15),-.05,ar,hrot=(-.02,.04*tk,.05),jaw=j("C",.03),blink=bl(5),anger=0); cam((X+.02,-1.45,1.46),(X+.06,.1,1.42),41)
    if s=="rauche":   # Willi sitzt auf der Kiste und will rauchen
        tuerjecken(); jw=j("W"); kis=empty(None,(X+.05,.12,0)); box(kis,(0,0,.20),(.62,.34,.38),mat("rotkiste")); box(kis,(0,0,.40),(.63,.35,.03),mat("grauD"))
        fz=k.get("feuer",0); ar=[((-.38,-.10,.18),(-.26,-.36,.06),{}),((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)}) if fz else ((.38,-.12,.20),(.26,-.36,.06),{})]
        m=figur("willi",(X+.05,.10,-.44),0,ar,hrot=(.0,.03*tk,.05*sin(t*1.5)),jaw=jw,blink=.35,sitz=1); zigi(m,fz,k.get("aus") and p>k["aus"])
        if k.get("pust"): pr=figur("pirat",(X-.55,.02),1.15,MUSS,hrot=(.12,0,.15),jaw=.012 if wh is None else j("R"),lean=.34)
        if k.get("nah"): cam((X+.0,-1.45,1.22),(X-.02,.1,1.20),38)
        else: cam((X-.02,-2.5+.15*p,1.32),(X-.10,.4,1.16),46)
    if s=="menge":
        tuerjecken(); cam((X-.55,-.55+.12*p,1.52),(X-.58,1.5,1.50),42)
    if s=="spirale":
        tuerjecken(); maschine(X+.24,-.42); q=t*9 if k.get("dreh") else 0; figur("can",(X-.26,.22),-.35,HANG,hrot=(.16,0,-.1),jaw=j("C"),blink=bl(5)); figur("dragan",(X+.22,.22),-.05,[((-.30,-.14,.20),(-.10,-.38,.14+.03*sin(q)),{}),((.30,-.16,.18),(.16,-.42,.16+.03*cos(q)),{})],lean=.14,hrot=(.10,0,.05),jaw=j("D"),blink=max(bl(6),.3)); cam((X+.08,-2.9+.2*p,1.42),(X+.08,.3,.98),47)
    if s=="fund":   # Can haelt das naechste Fundstueck hoch
        tuerjecken(); it=k["was"]; z=.02*sin(t*8); r=figur("can",(X+.14,.15),-.05,[HANG[0],((.33,-.18,.32),(.13,-.42,.50+z),{"dir":(-.3,-.1,1)})],hrot=(-.04,.05,.08),jaw=j("C",.03),blink=bl(5)); fundstueck(r[1],it,(.10,-.45,.60+z)); cam((X+.02,-1.45,1.45),(X+.07,.1,1.36),40)
    if s=="glas":
        tuerjecken(); z=.012*sin(t*3); m=willi((X+.10,.15,0),0,g=0,hrot=(.03,0,-.12),jaw=j("W"),anger=.3) if 0 else figur("willi",(X+.06,.15),0,[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.18,.36),(.20,-.44,.50+z),{"dir":(-.2,-.1,1)})],hrot=(.04,.04,.12),jaw=j("W"),anger=.4,blink=0); bierglas(m[1],(.17,-.50,.62+z)); cam((X+.04,-1.55+.2*p,1.45),(X+.09,.1,1.45),40)
    if s=="koebes_k":
        tuerjecken(); figur("koebes",(X+.10,.20),0,KOPF if k.get("g")==2 else [((-.38,-.08,.22),(-.32,-.26,.10),{}),((.42,-.12,.34),(.33,-.40,.52),{"point":1,"dir":(.0,-1,.25)})],hrot=(0,.03*tk,0),jaw=max(j("K",.036),.006),anger=1,blink=0); cam((X+.04,-1.5+.2*p,1.50),(X+.08,.1,1.50),41)
    if s=="klau":   # Koebes zieht ihm die Zigarette weg
        tuerjecken(); kis=empty(None,(X+.18,.12,0)); box(kis,(0,0,.20),(.62,.34,.38),mat("rotkiste")); m=figur("willi",(X+.18,.10,-.44),0,[((-.38,-.10,.18),(-.26,-.36,.06),{}),((.38,-.12,.24),(.20,-.30,.56),{"dir":(-.3,-.1,1)})],hrot=(-.05,.0,.25),jaw=max(.010,j("W")),blink=0,sitz=1)
        q=ez((p-.15)/.3); h=(.20-.05*q,-.40,.30+.22*q); figur("koebes",(X-.52,.10),.55,[HANG[0],((.36,-.20,.34),h,{"dir":(.2,-.2,1)})],hrot=(.12,0,.25),anger=1,jaw=j("K",.034)); m2=empty(None,(X-.52,.10,.86),.55); cg=empty(m2,(h[0],h[1]-.02,h[2]+.13)); cg.rotation_euler=(0,.6,0); stange(cg); cam((X-.13,-2.25,1.38),(X-.13,.1,1.24),44)
    # ---------- Firmenschild ----------
    if s=="schild":
        X=30; q=ez((p-.12)/.62) if not k.get("fertig") else 1; streich(X,q); hx=X-.18+.60*q; figur("willi",(X+.62,-.10),-.45,[((-.42,-.06,.50),(-.40,.10,.72),{"dir":(-.3,.4,.8)}),((.38,-.06,.22),(.34,-.2,.08),{})],hrot=(0,0,.15),anger=.8,jaw=j("W")); kuh(1,(X-.52,-.25),.25,1); cam((X+.05,-3.6+.3*p,1.45),(X+.05,.4,1.30),46)
    if s=="schildnah":
        X=30; q=ez((p-.10)/.65) if not k.get("fertig") else 1; streich(X,q); hx=X-.26+.74*q; h=empty(None,(hx,-9 if k.get("fertig") else .72,1.555)) if 1 else empty(None,(hx,.72,1.555)); limb(h,(0,.06,0),(.06,-.05,-.12),.012,.012,mat("eiche")); box(h,(-.005,.075,.01),(.035,.03,.05),mat("red")); hand(h,(.05,-.06,-.16),(-.25,.5,.8),mat("handW")); limb(h,(.05,-.06,-.16),(.24,-.42,-.42),.05,.075,mat("gruen")); cam((X+.10,-.75,1.62),(X+.10,.86,1.60),43)
def streich(X,q):
    if q>.02: L=.80*q; box(None,(X-.27+L/2,.829,1.553+.02*q-.01),(L,.008,.045),mat("red"),(0,-.05,0))
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m,fz,aus):   # Zigarette im Mund, wird nie angezuendet; Feuerzeug mit Flamme
    h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15,0,.15); stange(c)
    if fz:
        l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel"))
        if not aus: q=1+.2*sin(m[1].location.z*50+time.time()*0); lathe(l,[(.004,.045),(.013,.062),(.009,.085),(.001,.115*q)],mat("flamme",1,5),n=7)
def fundstueck(b,w,p):
    e=empty(b,p)
    if w=="nase": lathe(e,[(.02,-.055),(.052,-.02),(.052,.02),(.02,.055)],mat("red"),n=10,loc=(0,-.03,.04)); limb(e,(-.045,-.02,.04),(-.10,.0,-.10),.004,.004,mat("weiss")); limb(e,(.045,-.02,.04),(.07,.0,-.12),.004,.004,mat("weiss"))
    else:
        m=mat(w); box(e,(0,-.02,.08),(.055,.028,.055),m); box(e,(.004,-.03,-.10),(.085,.012,.31),m,(0,.06,0)); box(e,(.018,-.03,-.27),(.062,.012,.062),m,(0,.06+pi/4,0))
    for q in((-.03,-.33),(.03,-.38)): lathe(e,[(.002,.02),(.010,0),(.004,-.010)],mat("tuerk"),n=6,loc=(q[0],-.03,q[1]))
def bierglas(b,p):
    e=empty(b,p); lathe(e,[(.050,-.10),(.054,-.09),(.058,.09),(.058,.10)],mat("altglas"),n=16,smooth=False); lathe(e,[(.050,.101),(.050,.103)],mat("altbraun"),n=16)
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
