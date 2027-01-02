# szenen_f6.py timing.json ORDNER still t.. | seg i n : "Die Hochzeit". Kirche bei x=0 (Boden z=0), Kriechkeller darunter (Boden z=-KT), Buero bei x=20
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); exec(q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")])
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["pfarrer"]=dict(w=.215,sl="k_talar",pt="k_talar",hd="haut_pfarrer",hw=.235,d=.76); STY["braut"]=dict(w=.18,sl="k_schleier",pt="k_schleier",hd="haut_braut",hw=.215,d=.74,frau=1); STY["braeutigam"]=dict(w=.215,sl="k_anzug",pt="k_anzug",hd="haut_braeutigam",hw=.23,d=.74,sc=1.03)
KT=2.05
def kerze(x,y,z,h=.30,an=1): lathe(None,[(.07,0),(.03,.03),(.02,.16),(.055,.18)],mat("k_gold"),n=9,loc=(x,y,z)); limb(None,(x,y,z+.18),(x,y,z+.18+h),.026,.024,mat("k_wachs"))
def strauss(x,y,z,s=1,sd=1,par=None,vase=1):
    e=empty(par,(x,y,z)); e.scale=(s,)*3; R=random.Random(sd); vase and lathe(e,[(.07,0),(.10,.12),(.07,.22),(.09,.26)],mat("weiss"),n=9)
    for n in range(15): a=R.uniform(0,6.28); d=R.uniform(.02,.17); h=.42+R.uniform(-.08,.10)-d*.5; limb(e,(0,0,.22),(d*cos(a),d*sin(a),h),.008,.006,mat("gruen"),n=4); lathe(e,[(.02,-.03),(.055,0),(.03,.04)],mat(("k_rosa","weiss","red","yel")[n%4]),n=7,loc=(d*cos(a),d*sin(a),h))
def kirche():
    w=mat("k_stein"); box(None,(0,3.6,3.6),(7.2,.15,7.2),w,us=1.6); [box(None,(q*3.3,1.0,3.6),(.15,5.4,7.2),w,us=1.6) for q in(-1,1)]
    HL=.42   # Loch im Boden vor dem Altar: dort steigt das Wasser hoch und klettert Willi heraus
    [box(None,(q*(3.3+HL)/2,.4,-.06),(3.3-HL,6.6,.12),mat("k_boden"),us=1.3) for q in(-1,1)]; box(None,(0,(-2.9+.42)/2,-.06),(2*HL,3.32,.12),mat("k_boden"),us=1.3); box(None,(0,(1.16+3.7)/2,-.06),(2*HL,2.54,.12),mat("k_boden"),us=1.3)
    box(None,(0,-1.35,.006),(.95,3.0,.012),mat("k_teppich")); [box(None,(q*.49,-1.35,.008),(.04,3.0,.014),mat("k_gold")) for q in(-1,1)]
    for i,x in enumerate((-2.15,0,2.15)):   # Bleiglasfenster mit Steinrahmen
        box(None,(x,3.50,2.95),(1.10,.06,2.15),mat("k_saeule")); box(None,(x,3.46,2.95),(.90,.04,1.95),mat(f"k_glas{i+1}",1,1.15)); lathe(None,[(.55,-.03),(.55,.03)],mat("k_saeule"),n=16,loc=(x,3.50,4.0),rot=(pi/2,0,0))
    for q in(-1,1):   # Saeulen
        for y in(.0,2.7): lathe(None,[(.27,0),(.27,.16),(.19,.24),(.18,3.5),(.27,3.75),(.30,3.95)],mat("k_saeule"),n=12,loc=(q*2.25,y,0)); [lathe(None,[(.03,0),(.07,.04),(.03,.08)],mat(("k_rosa","weiss")[n%2]),n=6,loc=(q*2.25+.21*cos(n*.9),y+.21*sin(n*.9),1.0+n*.11)) for n in range(18)]
    for n in range(9): x=-1.02+n*.255; h=1.5-.9*abs(sin(n*pi/8-pi/2))*.0+.55*abs(n-4)/4; lathe(None,[(.03,0),(.075,.14),(.075,h),(.078,h+.02)],mat("k_orgel"),n=9,loc=(x,3.30,.95)); box(None,(x,3.222,1.20),(.06,.02,.05),mat("dark"))
    box(None,(0,3.28,.48),(2.5,.45,.96),mat("k_bank"),us=.9); box(None,(0,3.04,.66),(1.0,.05,.10),mat("weiss")); [box(None,(-.45+.1*n,3.02,.69),(.05,.05,.05),mat("dark")) for n in range(10)]
    # Altar mit Decke, Kerzen, Blumen, Buch
    box(None,(0,1.95,.47),(1.9,.62,.94),mat("k_saeule"),us=.8); box(None,(0,1.95,.96),(2.05,.74,.05),mat("k_altar")); box(None,(0,1.575,.84),(.80,.012,.24),mat("k_altar")); [box(None,(-.36+.08*n,1.57,.71),(.05,.012,.05),mat("k_gold")) for n in range(10)]; box(None,(0,1.62,.45),(.07,.03,.50),mat("k_gold")); box(None,(0,1.62,.55),(.28,.03,.07),mat("k_gold"))
    [kerze(x,1.90,.985) for x in(-.86,.86)]; strauss(-1.35,1.55,0,1.5,3); strauss(1.38,1.5,0,1.5,5); box(None,(.42,1.80,1.00),(.34,.24,.05),mat("red"),(0,0,.1))
    # Kanzel, Taufbecken, Tafeln, Opferstock
    lathe(None,[(.10,0),(.10,.9),(.34,1.05),(.38,1.55),(.40,1.60)],mat("k_bank"),n=8,loc=(-2.55,1.5,0)); box(None,(1.55,3.50,2.15),(.34,.03,.52),mat("k_lieder",1,.3)); box(None,(-1.55,3.50,2.15),(.50,.03,.32),mat("k_rauch",1,.3)); lathe(None,[(.26,0),(.12,.10),(.10,.62),(.32,.82),(.34,.92),(.28,.90)],mat("k_saeule"),n=10,loc=(2.45,1.35,0)); lathe(None,[(.28,.86),(.01,.87)],mat("badew",1,.2),n=10,loc=(2.45,1.35,0)); box(None,(2.20,.62,.62),(.22,.18,.32),mat("k_bank")); box(None,(2.20,.525,.62),(.19,.01,.11),mat("k_kollekte",1,.2)); limb(None,(2.20,.62,0),(2.20,.62,.48),.03,.03,mat("dark"))
    # Herzballons, Banner
    box(None,(0,3.10,1.86+1.10),(.01,.01,.01),mat("dark")); [limb(None,(-1.75+.12*n,.95,.0),(-1.85+.17*n,.95,2.0+.22*(n%2)),.004,.004,mat("dark"),n=4) for n in range(4)]; [lathe(None,[(.02,-.19),(.14,-.06),(.16,.05),(.08,.15),(.01,.17)],mat(("red","k_rosa","weiss","red")[n]),n=10,loc=(-1.85+.17*n,.95,2.15+.22*(n%2))) for n in range(4)]
    # Putz & Sohn sind da: Werkzeug, Rohre, Eimer
    box(None,(.80,.62,.13),(.46,.24,.24),mat("red")); limb(None,(.62,.62,.32),(.98,.62,.32),.014,.014,mat("dark")); [limb(None,(.95+.07*n,1.15,.03),(1.75+.05*n,.75,.03+.02*n),.028,.028,mat(c)) for n,c in enumerate(("kupfer","grau","kupfer"))]; box(None,(-1.05,.52,.006),(.5,.4,.012),mat("papier"),(0,0,.3))
    R=random.Random(8); [box(None,(R.choice((-1,1))*R.uniform(.45,.75),R.uniform(.35,1.25),.03),(R.uniform(.06,.16),R.uniform(.05,.12),.05),mat(("k_stein","k_boden")[n%2]),(0,0,R.uniform(0,3))) for n in range(18)]; [box(None,(R.uniform(-1.7,1.7),R.uniform(-1.8,1.2),.012),(.035,.028,.004),mat(("k_rosa","red","weiss")[n%3]),(0,0,R.uniform(0,3))) for n in range(70)]
def bank(y,leute=1):   # Kirchenbaenke mit Gaesten von hinten
    for q in(-1,1):
        box(None,(q*1.62,y,.62),(1.9,.06,.50),mat("k_bank"),us=.8); box(None,(q*1.62,y,.88),(1.96,.10,.05),mat("k_bank")); strauss(q*.72,y-.02,.72,.42,int(y*10)+q)
def keller():
    z=-KT; box(None,(0,.4,z-.04),(6.6,5.0,.08),mat("k_erdb"),us=1.2); box(None,(0,2.0,z+.95),(6.6,.12,1.95),mat("ziegelrot"),us=1.3); [box(None,(q*2.3,.2,z+.95),(.12,4.0,1.95),mat("ziegelrot"),us=1.3) for q in(-1,1)]
    [box(None,(q*(3.0+.44)/2,.3,-.135),(2.56,4.4,.03),mat("holz"),us=.7) for q in(-1,1)]; box(None,(0,-.75,-.135),(.9,2.2,.03),mat("holz"),us=.7); box(None,(0,1.8,-.135),(.9,1.25,.03),mat("holz"),us=.7)
    [box(None,(x,.3,-.20),(.16,4.0,.16),mat("holzD")) for x in(-1.5,-.62,.62,1.5)]
    for h,m,r_ in((1.55,"kupfer",.045),(1.34,"grau",.06),(.30,"rost" if os.path.exists(G+"/t/rost.png") else "holz",.09)): rohr(None,(-2.3,1.86,z+h),(2.3,1.86,z+h),r_,m)
    # Das krumme Rohr von 1743, mitten im Bild
    P=[(.66,1.25,z),(.60,1.20,z+.45),(.82,1.15,z+.78),(.56,1.12,z+1.10),(.74,1.10,z+1.42),(.66,1.08,z+2.0)]; [rohr(None,P[i],P[i+1],.085,("grau","kupfer")[i%2]) for i in range(5)]; [lathe(None,[(.10,-.05),(.125,-.02),(.125,.02),(.10,.05)],mat("messing"),n=8,loc=p) for p in P[1:5]]; box(None,(.66,.98,z+.95),(.44,.02,.18),mat("k_1743",1,.3),(0,0,-.1))
    for q,x in((-1,-1.55),(1,1.75)): box(None,(x,1.45,z+.32),(1.05,.60,.60),mat("k_stein"),us=.7); box(None,(x,1.45,z+.65),(1.15,.68,.08),mat("k_saeule"))
    box(None,(-1.55,1.14,z+.36),(.62,.02,.33),mat("k_gruft")); box(None,(-.20,1.30,z+1.40),(.44,.02,.31),mat("k_heute",1,.25))
    limb(None,(-.30,1.55,z),(-.30,1.45,z+1.9),.025,.025,mat("holz")); limb(None,(.08,1.55,z),(.08,1.45,z+1.9),.025,.025,mat("holz")); [limb(None,(-.30,1.53,z+.25+.27*n),(.08,1.53,z+.25+.27*n),.018,.018,mat("holz")) for n in range(7)]
    box(None,(-.95,.35,z+.12),(.46,.24,.24),mat("red")); R=random.Random(4); [box(None,(R.uniform(-2,2),R.uniform(-.5,1.6),z+.02),(R.uniform(.04,.13),R.uniform(.04,.1),.05),mat(("ziegelrot","k_stein","k_erdw")[n%3]),(0,0,R.uniform(0,3))) for n in range(46)]
    for x,y in((-1.62,1.32),(-1.35,1.50)): kerze(x,y,z+.69,.14)
kirche(); keller(); bank(-1.75); bank(-2.55); buero()
qd=open(HIER+"/../folge5/dicht_f5.py").read(); exec(qd[:qd.index("dicht_keller();")]); dicht_buero()   # Buero so voll wie in Folge 5
welt(.42)
al((-1.6,-2.4,4.2),150,1.6,(1,.93,.82),(0,.8,1.0)); al((2.2,-1.6,3.6),60,1.2,(.86,.90,1),(0,1.0,1.0)); al((0,2.6,4.4),60,1.2,(1,.86,.66),(0,1.8,.9))
al((-1.0,-1.6,-.5),34,.8,(1,.86,.62),(.1,.8,-1.0)); al((1.5,-.8,-.45),14,.6,(.80,.88,1),(.3,1.0,-1.0)); al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def zigi(m,h_=0): h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15-1.1*h_,0,.15); lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)   # wird nie angezuendet
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); V=k.get("v",0); a=k.get("t0",a); b=k.get("t1",b); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5); g=k.get("g",0)
    j=lambda w,g_=.028:g_*min(1,e*1.15) if wh==w else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; z=-KT; wk=0
    def flammen(ps): [lathe(None,[(.004,0),(.022,.03),(.012,.07),(.002,.10)],mat("k_flamme",1,4),n=6,loc=(x+.006*sin(t*9+n),y,z_)) for n,(x,y,z_) in enumerate(ps)]
    def strahl(h=2.3,br=.13):   # Wasser schiesst aus dem Loch vor dem Altar
        for n in range(7): f=n/6; limb(None,(.05*sin(t*13+n),.80,h*f*.86-.1),(.05*sin(t*13+n+1),.80,h*(f+1/6)*.86-.1),br*(1+.25*sin(t*17+n*2)),br*(1+.25*sin(t*17+n*2+2)),mat("badew" if n%2 else "welleB",1,.25),n=8)
        R=random.Random(6)
        for n in range(46): v=(R.random()+t*1.0)%1; f=R.uniform(0,6.28); r_=R.uniform(.5,1.5)*v; h_=h*.9+.5*v-2.9*v*v; h_>.03 and box(None,(r_*cos(f),.80+.7*r_*sin(f),h_),(.035,.035,.06),mat("schaum" if n%3==0 else "badew",1,.3),(n,n*2,0))
        for n in range(7): f=n*.9; lathe(None,[(.04,-.07),(.13,0),(.05,.08)],mat("schaum",1,.15),n=7,loc=(.16*cos(f),.80+.14*sin(f),h*.88+.05*sin(t*11+n)))
        lathe(None,[(1.35,.004),(1.4+.03*sin(t*3),.014)],mat("badew",1,.12),1.2,.75,n=20,loc=(0,.75,0))
    def pfarrer(loc=(0,2.42,.10),rz=0,**kw):
        kw.setdefault("blink",bl(1)); kw.setdefault("hrot",(.02,.04*tk,.03*sin(t*1.7))); m=figur("pfarrer",loc,rz,kw.pop("arms",[((-.34,-.16,.26),(-.14,-.38,.30),{"dir":(.5,-.3,.3)}),((.34,-.16,.26),(.14,-.38,.30),{"dir":(-.5,-.3,.3)})]),jaw=j("P",.030),**kw); return m
    def braut(loc=(-.78,.80,0),rz=.45,**kw):
        kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(.0,.05*tk,.04*sin(t*2.0))); m=figur("braut",loc,rz,kw.pop("arms",[((-.28,-.14,.26),(-.08,-.30,.16),{"dir":(.5,-.3,.3)}),((.28,-.14,.26),(.08,-.30,.16),{"dir":(-.5,-.3,.3)})]),jaw=kw.pop("jaw",j("B",.032)),**kw)
        lathe(m[0],[(.52,.02),(.44,.30),(.30,.66),(.19,.96)],mat("k_schleier"),1,.9,n=16); kr=empty(m[2],(0,.02,.10)); [lathe(kr,[(.012,-.015),(.03,0),(.012,.02)],mat(("weiss","k_rosa")[n%2]),n=6,loc=(.115*cos(f),.10*sin(f)-.02,.03)) for n in range(11) for f in[n/10*pi*1.25-.4+pi*0]]
        sl=empty(m[2],(0,.13,.02)); [limb(sl,(x*.10,0,.06),(x*.24+.02*sin(t*3),.10+.03*abs(x),-.62),.05,.075,mat("k_schleier"),n=6) for x in(-1.1,-.4,.4,1.1)]; strauss(0,-.34,-.02,.55,2,m[1],0); return m
    def brm(loc=(.80,.84,0),rz=-.45,**kw): kw.setdefault("blink",bl(3)); kw.setdefault("hrot",(-.03,.04*tk,.03*sin(t*1.5))); return figur("braeutigam",loc,rz,kw.pop("arms",HANG),jaw=j("G",.030),**kw)
    def willi(loc,rz=0,**kw): kw.setdefault("jaw",j("W",.034)); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,kw.pop("arms",[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]),**kw)
    def dragan(loc,rz=0,**kw): kw.setdefault("jaw",j("D",.022)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); return figur("dragan",loc,rz,kw.pop("arms",HANG),**kw)
    def can(loc,rz=0,**kw): kw.setdefault("jaw",j("C",.03)); kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(-.02,.04*tk,.05)); return figur("can",loc,rz,kw.pop("arms",HANG),**kw)
    def schirm(m,h=(.14,-.30,.40)): limb(m[1],h,(h[0]-.06,h[1]+.06,1.30),.011,.011,mat("dark")); e_=empty(m[1],(h[0]-.06,h[1]+.06,1.12)); lathe(e_,[(.56,0),(.48,.10),(.28,.20),(.02,.25)],mat("red"),n=10)
    def gaeste():   # Hinterkoepfe in den Baenken, wippen
        for n,(x,y,c,h_) in enumerate(((-.56,-1.95,"navy","holzD"),(-1.12,-1.95,"k_rosa","yel"),(.58,-1.95,"gruen","grau"),(1.14,-1.95,"lila","dark"))): zz=.02*sin(t*3+n*2); lathe(None,[(.20,.35),(.23,.60),(.16,.86),(.06,.92)],mat(c),n=10,loc=(x,y,zz)); lathe(None,[(.05,-.14),(.11,-.05),(.12,.04),(.07,.13),(.01,.15)],mat(h_),n=10,loc=(x,y,1.08+zz)); n==1 and lathe(None,[(.24,0),(.25,.02),(.13,.03),(.12,.11),(.02,.13)],mat("k_rosa"),n=12,loc=(x,y,1.16+zz))
    def lampe(): l=empty(None,(-.42,.95,-.30)); l.rotation_euler=(0,.2*sin(t*2.6),0); limb(l,(0,0,0),(0,0,-.10),.008,.008,mat("dark"),n=4); lathe(l,[(.02,-.20),(.045,-.16),(.02,-.10)],mat("k_flamme",1,3),n=8)
    al_=[(x,1.90,1.48) for x in(-.86,.86)]; gr=[(-1.62,1.32,z+1.02),(-1.35,1.50,z+1.02)]
    if s in("kirche","pfarrer","braut","brm","schock","starr","kerze","can","ring","willik","hoch","ende","titel"):
        flammen(al_[:1] if k.get("aus") and u>.10 else al_); gaeste()
    auf=lambda y:((-.34,-.14,.30),(-.16,-.30,.55),{"dir":(.2,-.2,1)}) if y<0 else ((.34,-.14,.30),(.16,-.30,.55),{"dir":(-.2,-.2,1)})
    HOCH=[((-.38,-.10,.46),(-.30,-.20,.80),{"dir":(.1,0,1)}),((.38,-.10,.46),(.30,-.20,.80),{"dir":(-.1,0,1)})]
    def platz(h=1.15,br=.11,**kw): strahl(h*min(1,.3+u*4) if kw.get("neu") else h,br); pfarrer((.05,2.42,.12),blink=0)
    def reihe(**kw): braut((-.52,.62,0),.30,**kw.get("b",{})); return brm((.54,.62,0),-.30,**kw.get("g",{}))
    S_=[((-.34,-.16,.30),(-.14,-.30,.42),{"dir":(0,0,1)}),HANG[1]]
    if s=="kirche": platz(1.28,.13,neu=1); braut((-.66,.35,0),.35,blink=0,hrot=(.0,0,-.3)); m=brm((.68,.45,0),-.30,blink=0,arms=S_); schirm(m,(-.14,-.30,.44)); wk=.03*max(0,1-u*2); cam((.0,-4.15+.35*p,1.62),(0,1.0,1.28),46)
    if s=="braut": platz(1.0); braut((-.30,.10,0),.10); brm((.85,1.0,0),-.5,arms=S_); cam((-.10,-1.50+.10*p,1.42),(-.16,.6,1.28),46)
    if s=="brm":
        braut((-.72,.95,0),.5,hrot=(0,0,-.5)); pfarrer(hrot=(.05,0,.12)); brm((.14,.10,0),-.06,blink=0,arms=[((-.36,-.12,.34),(-.52,-.26,.56),{"dir":(-.3,-.3,1)}),((.36,-.12,.34),(.52,-.26,.56),{"dir":(.3,-.3,1)})] if k.get("stolz") else HANG); cam((.06,-1.75+.10*p,1.56),(.08,.6,1.46),46)
    if s=="pfarrer":
        if k.get("w"): strahl(.80,.09)
        pfarrer(hrot=(.04,.04*tk,.02),blink=.35 if k.get("w") else bl(1)); braut((-.92,1.0,0),.8,hrot=(0,0,.5)); brm((.96,1.05,0),-.8,hrot=(0,0,-.5)); cam((.10,-.35+.10*p,1.74),(-.02,2.4,1.52),46)
    if s=="schock": pfarrer(hrot=(.35,0,0),blink=0); reihe(b=dict(blink=0,hrot=(.38,0,-.2)),g=dict(blink=0,hrot=(.38,0,.2))); wk=.006; cam((.0,-2.35+.25*p,1.72),(0,1.0,1.30),48)   # alle starren auf das Loch im Boden
    if s=="starr": q_=ez(u*3); pfarrer(hrot=(.05,0,.30*q_),blink=0); braut((-.50,.62,0),.35,blink=0,hrot=(0,0,.75*q_)); brm((.52,.62,0),-.20,blink=0,hrot=(-.05,.05*sin(u*9),-.1)); cam((.04,-2.0+.2*p,1.62),(.04,1.0,1.38),50)   # alle schauen den Braeutigam an
    if s=="kerze":
        aus=k.get("aus"); m=willi((.30,1.02,0),.45,arms=[HANG[0],((.38,-.14,.34),(.34,-.34,.58),{"dir":(.2,-.2,.8)})],hrot=(.10 if not aus else 0,0,.30),blink=.35 if not aus else 0); zigi(m); pfarrer((1.02,2.42,.10),-.20,hrot=(.18 if aus and u<.3 else .02,0,-.15),blink=0 if not aus else .3); limb(None,(.86,1.90,1.16),(.86,1.90,1.47),.026,.024,mat("k_wachs"))
        if aus: [lathe(None,[(.01,-.02),(.022+.01*n,0),(.01,.02)],mat("staub"),n=6,loc=(.86+.03*sin(n+t*3),1.90,1.50+((u*.5+n*.09)%.45))) for n in range(5)]
        cam((.62,-.95+.08*p,1.66),(.62,1.9,1.46),44)
    if s in("can","ring"):
        kl=s=="ring"
        if not kl: pfarrer((-.50,2.42,.10)); braut((.95,1.1,0),-.6)
        m=can((.10,.20,0),0,blink=0,arms=[((-.30,-.16,.24),(-.13,-.36,.26),{"dir":(.5,-.3,.3)}),((.30,-.16,.24),(.13,-.36,.26),{"dir":(-.5,-.3,.3)})]); kis=empty(m[1],(0,-.44,.34)); box(kis,(0,0,0),(.34,.24,.06),mat("k_rosa"),(.35,0,0)); [lathe(kis,[(r_*.7,-.012),(r_,0),(r_*.7,.012)],mat(c_),n=14,loc=(x_,-.01,.05),rot=(.35+.5,0,0),cap=False) for x_,r_,c_ in((-.08,.05,"k_gummi"),(.07,.072,"k_gummi"))]; [box(kis,(q*.15,-.1,.0),(.03,.03,.05),mat("k_gold")) for q in(-1,1)]
        if kl: cam((.10,-1.05+.05*p,1.66),(.10,-.20,1.14),30); braut((-.62,.75,0),.45,blink=0,hrot=(.4,0,-.4)); brm((.78,.8,0),-.45,blink=0,hrot=(.4,0,.4))
        else: cam((.10,-1.62+.1*p,1.52),(.10,.3,1.30),45)
    if s=="willik": q_=ez(u/1.1); m=willi((-.02,.05,0),1.5*(1-q_),hrot=(.04,0,.06*tk),blink=.45); zigi(m); dragan((.72,.85,0),-.3,blink=.3); pfarrer((-.55,2.42,.10)); cam((-.02,-1.62+.30*p,1.52),(-.02,.1,1.48),44)
    def reiten(h):   # der Braeutigam sitzt oben auf der Fontaene
        m=figur("braeutigam",(.0,.80,h-.80+.05*sin(t*9)),.0,HOCH,hrot=(-.15,0,.2*sin(t*6)),blink=0,jaw=.034,sitz=1); return m
    if s=="hoch": h=.1+2.2*ez((u-.2)/.45); strahl(max(.2,h),.15); reiten(max(.72,h)); pfarrer((-.60,2.42,.12),hrot=(-.35,0,-.2),blink=0); braut((-.82,.40,0),.3,blink=0,hrot=(-.42,0,-.3)); willi((.84,.45,0),-.3,blink=.45); wk=.05*max(0,1-abs(u-.35)*2.5); cam((.0,-3.9,1.5),(0,.9,1.25+.55*ez((u-.2)/.5)),50)
    if s=="ende": strahl(1.95,.15); reiten(1.95); pfarrer((-.55,2.42,.12),hrot=(-.3,0,-.2),blink=0); m=braut((-.72,.35,0),.2,arms=S_,jaw=0); schirm(m,(-.14,-.30,.44)); willi((.58,.15,0),-.15,blink=.4); dragan((1.12,.55,0),-.3); can((-1.25,.6,0),.3); cam((.0,-3.9-.5*p,1.55),(0,.9,1.55),54)
    if s=="titel": strahl(1.10,.15); figur("braeutigam",(.02,.80,.32),.0,HOCH,hrot=(-.10,0,.15),blink=0,jaw=.036,sitz=1); m=braut((-.66,.55,0),.35,arms=S_,jaw=.03,blink=0,hrot=(-.30,0,-.35)); pfarrer((-.50,2.42,.12),hrot=(-.2,0,-.2),blink=0); m=willi((.50,-.30,0),-.18,jaw=0,blink=.35,hrot=(.02,0,.10)); zigi(m); cam((.0,-3.3,1.60),(.0,.9,1.72),50)
    if s in("unten","williu"): flammen(gr); lampe()
    if s=="unten": willi((.34,.72,z),-.1,blink=.3,hrot=(-.15,0,.2)); dragan((-.34,.42,z),.15,hrot=(-.18,.04*tk,-.05)); can((.98,1.0,z),-.45,hrot=(-.35,0,0),blink=0); cam((.02,-2.15+.1*p,z+1.35),(.02,.6,z+1.22),52)
    if s=="williu":
        ro=k.get("rohr"); m=willi((-.12 if ro else .0,.42,z),-.12,arms=[HANG[0],((.38,-.06,.36),(.52,.04,.56),{"dir":(.6,.4,.3)}) if ro else ((.37,-.08,.22),(.32,-.27,.10),{})],hrot=(-.06-.1*(V==1),.07*tk,-.35 if ro else 0),blink=0 if ro else bl(0)); dragan((-.72,1.0,z),.3); ro or can((.78,1.0,z),-.4,blink=0,hrot=(-.35,0,0))
        cam((.18,-1.45+.12*p,z+1.48),(.20,.5,z+1.36),48) if V==0 else cam((.42,-1.0+.05*p,z+.85),(.06,.6,z+1.46),56)
    if s=="marlies":
        X=20; m=figur("marlies",(X+.12,.30),-.05,[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})],hrot=(.03,.04*tk,.06*sin(t*1.9)+.05),jaw=j("M",.028),blink=max(bl(2),.3 if g==1 else 0),anger=.35,lean=-.06); lathe(m[1],[(.036,-.012),(.055,0),(.036,.012)],mat("k_gummi"),n=14,loc=(.13,-.44,.56),rot=(pi/2,0,0),cap=False)
        cam((X+.06,-1.95+.10*p,1.48),(X+.10,.2,1.28),46) if not V and not g else cam((X+.10,-1.45+.08*p,1.50),(X+.12,.2,1.38),42)
    if wk: R=random.Random(i); o=SC.camera; o.location=o.location+Vector((R.uniform(-wk,wk),0,R.uniform(-wk,wk)))
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
