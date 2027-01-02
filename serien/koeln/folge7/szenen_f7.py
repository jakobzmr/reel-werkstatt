# szenen_f7.py timing.json ORDNER still t.. | seg i n : "Wo Sie schon mal da sind". Wohnzimmer x=0, Kueche x=8, leeres Zimmer im vierten Stock x=14, Buero x=20, Schulbuehne x=28, Treppenhaus x=36, Fotowand x=42
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; SLX={}; TX={}
exec(open(F1+"figuren.py").read().replace('mat("t_"+k)','mat(TX.get(k,"t_"+k))').replace('sl=mat(s["sl"])','sl=mat(SLX.get(k,s["sl"]))').replace('kurz=k in("can","dragan")','kurz=k in("can","dragan") and k not in SLX'))   # TX/SLX: andere Kleider fuer dieselbe Figur
q=open(F1+"szenen.py").read(); exec(q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")])
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
buero(); qd=open(HIER+"/../folge5/dicht_f5.py").read(); exec(qd[:qd.index("dicht_keller();")]); dicht_buero()
def raum(X,wand,boden,y=2.1,b=2.0,h=2.75): box(None,(X,.2,-.05),(2*b+.1,5.4,.1),mat(boden),us=1.5); box(None,(X,y,h/2),(2*b+.1,.1,h),mat(wand),us=.9); [box(None,(X+q*b,.2,h/2),(.1,5.4,h),mat(wand),us=.9) for q in(-1,1)]; box(None,(X,.2,h),(2*b+.1,5.4,.08),mat("decke")); box(None,(X,y-.07,.07),(2*b,.04,.14),mat("holzD"))
def fenster(X,y,z,w=.9,h=1.1,tex="x_fenster"): bild(X,y,z,w,h,tex,0,.6); [box(None,(X+q*(w/2+.08),y-.04,z+.02),(.18,.07,h+.16),mat("rosen")) for q in(-1,1)]; limb(None,(X-w/2-.2,y-.06,z+h/2+.10),(X+w/2+.2,y-.06,z+h/2+.10),.018,.018,mat("messing")); box(None,(X,y-.08,z-h/2-.03),(w+.1,.18,.04),mat("weiss"))
def wohnzimmer():
    raum(0,"w_tapete","diele"); fenster(-1.15,2.03,1.55); bild(.10,2.03,1.95,.36,.44,"x_opa",-.06,.12); bild(.62,2.03,1.98,.24,.24,"x_hochzeit",.08,.1); bild(.34,2.03,1.50,.50,.22,"x_heimat",.03,.2); box(None,(0,-.15,.006),(3.0,1.9,.010),mat("x_teppich"))
    e=ding(None,(1.05,1.98,1.85)); box(e,(0,0,0),(.24,.14,.28),mat("holzD")); [box(e,(q*.07,0,.18),(.20,.18,.03),mat("braun"),(0,q*.75,0)) for q in(-1,1)]; lathe(e,[(.08,-.01),(.08,.01)],mat("weiss"),n=10,loc=(0,-.08,-.02),rot=(pi/2,0,0)); [limb(e,(q*.05,-.03,-.14),(q*.05,-.03,-.45-.12*q),.006,.006,mat("yel"),n=4) for q in(-1,1)]
    box(None,(1.35,1.76,.40),(1.05,.46,.80),mat("holzD"),us=1); box(None,(1.35,1.525,.40),(.92,.02,.62),mat("x_buecher")); box(None,(1.20,1.74,1.02),(.52,.40,.44),mat("dark")); box(None,(1.20,1.535,1.03),(.42,.01,.34),mat("x_tv1",1,.7)); box(None,(1.20,1.60,1.25),(.40,.30,.015),mat("weiss"),us=.3); lathe(None,[(.05,0),(.09,.10),(.05,.18)],mat("tuerkis"),n=9,loc=(1.66,1.74,.80)); pflanze(1.68,1.0,0,1.1,3)
    pflanze(-1.68,1.62,0,1.0,5); limb(None,(-.62,1.80,0),(-.62,1.80,1.50),.018,.018,mat("messing")); lathe(None,[(.24,0),(.12,.28)],mat("lampe",1,.9),n=10,loc=(-.62,1.80,1.45)); box(None,(-.10,1.86,.42),(.60,.30,.84),mat("eiche"),us=.9); [lathe(None,[(.04,0),(.055,.05),(.03,.12)],mat(c),n=8,loc=(-.30+.14*i,1.84,.84)) for i,c in enumerate(("blau","rosa","weiss","yel"))]
    box(None,(-1.62,.30,.13),(.46,.24,.24),mat("red")); limb(None,(-1.80,.30,.32),(-1.44,.30,.32),.014,.014,mat("dark")); [limb(None,(1.50+.05*n,.15,.03),(1.25+.05*n,-.75,.03+.02*n),.024,.024,mat(c)) for n,c in enumerate(("kupfer","grau"))]; eimer(1.55,.42,"blau","badew",.9)
    R=random.Random(5); [box(None,(R.uniform(-1.4,1.4),R.uniform(-1.3,.9),.018),(.05,.03,.01),mat(("w_wickel","papier","yel","w_wickelB")[n%4]),(0,0,R.uniform(0,3))) for n in range(26)]
def sessel(X,y): box(None,(X,y,.28),(.86,.74,.34),mat("rosen"),us=.6); box(None,(X,y+.34,.72),(.86,.18,.90),mat("rosen"),us=.6); [box(None,(X+q*.45,y-.02,.46),(.16,.72,.36),mat("rosen"),us=.6) for q in(-1,1)]; box(None,(X,y+.26,1.10),(.44,.06,.22),mat("weiss"),us=.3)
def kueche():
    X=8; raum(X,"kfliese","bad_boden"); box(None,(X,1.78,.43),(3.6,.58,.86),mat("kueche"),us=.9); box(None,(X,1.76,.88),(3.7,.64,.05),mat("eiche"),us=.8); [box(None,(X-1.5+.6*n,1.475,.45),(.54,.02,.68),mat("w_creme")) or box(None,(X-1.5+.6*n,1.455,.74),(.16,.02,.02),mat("steel")) for n in range(6)]
    box(None,(X,1.70,.895),(.74,.46,.03),mat("w_spuele")); box(None,(X,1.69,.915),(.60,.34,.01),mat("grauD")); fenster(X,2.03,1.78,.84,.78); box(None,(X-1.25,1.88,1.85),(1.0,.34,.62),mat("w_creme")); box(None,(X+1.28,1.88,1.85),(.95,.34,.62),mat("w_creme")); [box(None,(X+x,1.70,1.85),(.43,.02,.54),mat("weiss")) for x in(-1.49,-1.01,1.05,1.51)]
    limb(None,(X,1.94,.90),(X,1.94,1.16),.022,.022,mat("steel")); limb(None,(X,1.94,1.16),(X,1.72,1.20),.020,.018,mat("steel")); limb(None,(X,1.72,1.20),(X,1.70,1.13),.018,.020,mat("steel")); [box(None,(X+q*.20,1.93,1.00),(.10,.06,.05),mat(c)) or limb(None,(X+q*.20,1.93,.90),(X+q*.20,1.93,.98),.02,.02,mat("steel")) for q,c in((-1,"blau"),(1,"red"))]
    box(None,(X-.44,1.56,.93),(.13,.09,.05),mat("yel"),(0,0,.3)); box(None,(X-.44,1.56,.965),(.13,.09,.02),mat("gruen"),(0,0,.3)); lathe(None,[(.05,0),(.055,.16),(.02,.19),(.02,.22)],mat("w_laubH"),n=9,loc=(X-.30,1.92,.905)); bild(X+.34,2.03,1.27,.30,.13,"x_heimat",.04,.2)
    box(None,(X-1.2,1.72,.97),(.5,.36,.12),mat("dark")); lathe(None,[(.11,0),(.12,.15),(.10,.17)],mat("red"),n=12,loc=(X-1.32,1.70,1.03)); tasse(X+.62,1.60,.905); lathe(None,[(.10,0),(.11,.16),(.03,.20)],mat("weiss"),n=10,loc=(X+.95,1.75,.905)); [lathe(None,[(.045,0),(.045,.14),(.03,.15)],mat(c),n=8,loc=(X+1.2+.13*i,1.80,.905)) for i,c in enumerate(("yel","red","tuerkis"))]; flasche(X+.45,1.84,.905); bild(X+.62,2.03,1.62,.18,.24,"kal2000",.05,.2); [limb(None,(X-.62-.1*i,1.98,1.52),(X-.62-.1*i,1.98,1.28),.010,.022,mat("steel"),n=5) for i in range(3)]
    box(None,(X+.95,.95,.13),(.46,.24,.24),mat("red")); eimer(X-.85,1.15,"blau","badew",.9); pflanze(X+1.72,1.15,0,1.0,8); box(None,(X,.1,.006),(1.6,1.1,.01),mat("x_teppich")); katze(X-1.35,1.10,0,.5,"grau")
def oben():
    X=14; raum(X,"w_tapete2","diele"); box(None,(X+.95,2.03,1.50),(1.10,.03,1.20),mat("d_haus1",1,.55)); [box(None,(X+.95+q*.57,2.0,1.5),(.07,.06,1.30),mat("weiss")) for q in(-1,0,1)]; [box(None,(X+.95,2.0,1.5+q*.62),(1.2,.06,.07),mat("weiss")) for q in(-1,1)]; box(None,(X+.95,1.94,.86),(1.3,.20,.04),mat("weiss")); pflanze(X+1.35,1.92,.88,.34,2); [umzugkiste(X+x,y,rz,"x_umzug",.9) if 0 else box(None,(X+x,y,zz),(.5,.42,.40),mat("x_umzug"),(0,0,rz)) for x,y,zz,rz in((-1.55,1.65,.20,.1),(-1.50,1.66,.61,-.1),(1.62,.9,.20,.3))]; bild(X-.55,2.03,1.72,.40,.50,"w_liste",.05,.25); limb(None,(X,.4,2.7),(X,.4,2.35),.008,.008,mat("dark"),n=4); lathe(None,[(.02,-.14),(.05,-.09),(.02,-.02)],mat("lampe",1,2),n=8,loc=(X,.4,2.35)); [box(None,(X-1.0+.5*n,-.4+.25*(n%3),.008),(.30,.22,.006),mat("papier"),(0,0,n)) for n in range(5)]
def klavier(p,rz=0,sc=1):
    e=ding(None,p,rz,sc); box(e,(0,0,.62),(1.46,.50,1.16),mat("w_klav")); box(e,(0,-.32,.68),(1.40,.22,.06),mat("w_klav")); box(e,(0,-.33,.72),(1.28,.17,.02),mat("w_elf")); [box(e,(-.60+.046*n,-.30,.737),(.022,.11,.02),mat("w_schw")) for n in range(27) if n%7 not in(2,6)]; [box(e,(q*.66,-.34,.36),(.09,.10,.62),mat("w_klav")) for q in(-1,1)]; box(e,(0,-.262,.98),(.60,.02,.28),mat("papier"),(-.12,0,0)); [lathe(e,[(.05,-.03),(.05,.03)],mat("dark"),n=8,loc=(q*.62,-.1,.05),rot=(0,pi/2,0)) for q in(-1,1)]; [lathe(e,[(.03,0),(.014,.03),(.014,.12),(.03,.14)],mat("messing"),n=8,loc=(q*.55,0,1.20)) for q in(-1,1)]; return e
def buehne():
    X=28; box(None,(X,.9,.25),(4.6,2.8,.5),mat("w_buehne"),us=1); box(None,(X,2.1,1.9),(4.6,.1,2.9),mat("w_kulisse",1,.15)); [box(None,(X+q*(1.42+.16*n),.55+.06*(n%2),1.75),(.15,.12,2.6),mat("w_vorh")) for q in(-1,1) for n in range(5)]; [box(None,(X-2+.25*n,.50,2.84+.03*(n%2)),(.24,.14,.42),mat("w_vorh")) for n in range(17)]; box(None,(X,.36,2.74),(1.30,.03,.28),mat("w_s_schule",1,.3)); box(None,(X,-2.0,-.05),(6,5,.1),mat("diele"),us=1.4)
    for x in(-.95,1.0): box(None,(X+x,1.75,1.15),(.16,.05,1.3),mat("w_rinde")); lathe(None,[(.10,-.45),(.40,-.25),(.46,.05),(.28,.38),(.05,.48)],mat("w_laubH"),1,.15,n=10,loc=(X+x,1.72,2.0))
    for n in range(5): lathe(None,[(.07,0),(.09,.10),(.11,.14)],mat("messing"),n=8,loc=(X-1.5+.75*n,-.42,.52)); lathe(None,[(.10,0),(.02,.02)],mat("lampe",1,1.6),n=8,loc=(X-1.5+.75*n,-.42,.66))
    bild(X-1.18,.44,1.55,.36,.22,"w_s_plan",.05,.2); R=random.Random(3); [box(None,(X+R.uniform(-1.3,1.3),R.uniform(-.3,1.6),.512),(.07,.05,.006),mat(("w_laub","w_laubH","yel")[n%3]),(0,0,R.uniform(0,3))) for n in range(30)]
def saal():   # Zuschauer im Schultheater, Blick von der Buehne
    X=28; box(None,(X,-4.6,1.4),(6,.1,2.9),mat("holz"),us=1.2); bild_=box(None,(X-1.0,-4.53,1.75),(.7,.03,.34),mat("x_heimat"),(0,0,pi)); box(None,(X+1.1,-4.53,1.55),(.8,.03,1.9),mat("kellertuer"))
def treppenhaus():
    X=36; raum(X,"w_tapete2","diele",2.6,1.25,4.2); [box(None,(X,-.1+.30*n,.09+.18*n),(1.9,.32,.18),mat("holz"),us=.8) for n in range(9)]; [limb(None,(X+.98,-.1+.30*n,.18+.18*n),(X+.98,-.1+.30*n,1.0+.18*n),.018,.018,mat("weiss"),n=5) for n in range(9)]; limb(None,(X+.98,-.25,.95),(X+.98,2.4,2.55),.035,.035,mat("holzD")); bild(X-.55,2.53,2.45,.5,.24,"x_heimat",0,.1); bild(X+.2,2.53,2.75,.36,.42,"x_opa",.1,.15)
def fotowand():
    X=42; raum(X,"w_tapete","diele"); box(None,(X,1.5,1.45),(3.0,.05,2.5),mat("w_fotohg",1,.1)); box(None,(X,1.44,.10),(3.0,.05,.2),mat("rosen")); [pflanze(X+q*1.28,1.15,0,1.2,int(4+q)) for q in(-1,1)]; box(None,(X,.1,.006),(2.6,2.0,.01),mat("x_teppich")); lathe(None,[(.08,0),(.10,.9),(.20,1.0)],mat("weiss"),n=10,loc=(X+1.02,.95,0)); [lathe(None,[(.02,-.04),(.07,0),(.03,.05)],mat(("w_erdb","yel","w_wickel")[n%3]),n=7,loc=(X+1.02+.13*cos(n),.95+.1*sin(n),1.10+.04*(n%3))) for n in range(9)]
wohnzimmer(); kueche(); oben(); buehne(); saal(); treppenhaus(); fotowand(); welt(.46)
for X in(0,8,14,42): al((X-1.0,-2.2,2.5),70,1.3,(1,.93,.82),(X,.6,1.0)); al((X+1.3,-1.4,2.5),30,1.0,(.88,.92,1),(X,.7,1.0)); al((X,1.3,2.6),14,.9,(1,.86,.66),(X,1.2,.9))
al((26.8,-2.2,3.2),80,1.0,(1,.94,.82),(28,.6,1.4)); al((29.3,-2.0,3.2),50,.9,(.9,.92,1),(28,.6,1.4)); al((28,-.6,2.9),40,1.2,(1,.86,.66),(28,-2.3,1.0)); al((35.4,-1.8,3.0),70,1.0,(1,.93,.82),(36,1.0,1.3)); al((36.5,1.2,4.0),20,.9,(1,.9,.7),(36,1.2,1.2))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def zigi(m): h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15,0,.15); lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)   # wird nie angezuendet
UP=lambda q,x=.34,zz=.80:((q*.38,-.12,.44),(q*x,-.24,zz),{"dir":(-q*.1,0,1)})
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    SLX.clear(); TX.clear()
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); V=k.get("v",0); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5)
    j=lambda w,g_=.030:g_*min(1,e*1.15) if wh==w else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; wk=0
    def fig(n,w,loc,rz,arms=HANG,**kw): kw.setdefault("jaw",j(w)); kw.setdefault("blink",bl(len(n))); kw.setdefault("hrot",(.02,.05*tk,.05*sin(t*1.9+len(n)))); return figur(n,loc,rz,arms,**kw)
    willi=lambda *a_,**k_:fig("willi","W",*a_,**k_); can=lambda *a_,**k_:fig("can","C",*a_,**k_); schmitz=lambda *a_,**k_:fig("frau_schmitz","O",*a_,**k_); marlies=lambda *a_,**k_:fig("marlies","M",*a_,**k_)
    def dragan(*a_,**k_): k_.setdefault("blink",max(bl(6),.35)); return fig("dragan","D",*a_,**k_)
    def wickler(m,n=9): [lathe(m[2],[(.030,-.045),(.030,.045)],mat(("w_wickel","w_wickelB")[q%2]),n=8,loc=(.118*cos(-.1+q/(n-1)*3.34),.02,.055+.10*sin(-.1+q/(n-1)*3.34)),rot=(pi/2,0,0)) for q in range(n)]
    def brett(x,y): e_=ding(None,(x,y,0)); box(e_,(0,0,.86),(1.05,.34,.05),mat("x_sitz" if 0 else "blau")); limb(e_,(-.35,0,0),(.30,0,.84),.016,.016,mat("steel")); limb(e_,(.35,0,0),(-.30,0,.84),.016,.016,mat("steel")); box(e_,(-.12,-.02,.90),(.46,.38,.02),mat("lila"),us=.4); box(e_,(-.12,-.185,.70),(.44,.02,.38),mat("lila"),us=.4); return e_
    def eisen(par,loc): e_=empty(par,loc); box(e_,(0,0,0),(.12,.24,.05),mat("steel")); box(e_,(0,.02,.05),(.09,.18,.06),mat("red")); limb(e_,(0,-.05,.12),(0,.09,.12),.016,.016,mat("dark")); return e_
    def dampf(x,y,z_,m="weiss",n=7,sz=.05): [lathe(None,[(sz*.2*(.5+f),-sz*(.5+f)),(sz*.9*(.5+f),-sz*.5*(.5+f)),(sz*(.5+f),0),(sz*.8*(.5+f),sz*.6*(.5+f)),(sz*.2*(.5+f),sz*(.5+f))],mat(m,1,.25),n=8,loc=(x+.07*sin(q*2+t*3),y,z_+.55*f)) for q in range(n) for f in[(q/n+t*.7)%1]]
    def torte(x,y,z_,an=1,par=None):
        e_=empty(par,(x,y,z_)); lathe(e_,[(.34,0),(.34,.02)],mat("steel"),n=18); lathe(e_,[(.29,.02),(.30,.20),(.28,.22)],mat("w_creme"),n=18); lathe(e_,[(.20,.22),(.21,.35),(.19,.37)],mat("w_wickel"),n=16); [lathe(e_,[(.01,-.02),(.032,0),(.01,.03)],mat("w_erdb"),n=6,loc=(.27*cos(q*.45),.27*sin(q*.45),.235)) for q in range(14) if abs(sin(q*.45)+1)>.12]; box(e_,(0,-.300,.305),(.19,.02,.12),mat("w_s_torte",1,.3))
        for q in range(34):
            r_=(.25,.17,.10)[q%3]; f=q*2.4; z2=.37 if r_<.2 else .22; x2,y2=r_*cos(f),r_*sin(f); limb(e_,(x2,y2,z2),(x2,y2,z2+.10),.008,.008,mat(("weiss","w_wickelB","yel")[q%3]),n=5)
            if an: h=.05*an*(1+.25*sin(t*14+q)); lathe(e_,[(.002,0),(.012*min(an,1.6),h*.35),(.002,h)],mat("w_flamme",1,4),n=5,loc=(x2+.004*sin(t*11+q),y2,z2+.10))
        return e_
    def tropfen(x,y,z0,z1,T=.62): f=(t/T)%1; lathe(None,[(.002,.030),(.013,0),(.016,-.014),(.006,-.026)],mat("badew",1,.5),n=8,loc=(x,y,z0-.012*min(1,f*3) if f<.35 else z0-(z0-z1)*((f-.35)/.65)**2)); 
    def chaosrunde():   # Frau Schmitz laesst sich verwoehnen
        TX["willi"]="w_schuerze"; sessel(.18,.55); m=schmitz((.18,.52,-.12),0,[((-.34,-.16,.28),(-.34,-.36,.26),{}),((.34,-.16,.30),(.22,-.36,.44),{"dir":(-.2,-.2,1)})],sitz=1,blink=.75 if wh!="O" else 0); wickler(m); tasse(.42,.14,1.06) if 0 else None; box(None,(.18,-.12,.30),(.44,.30,.10),mat("lila")); [box(None,(.18+q*.14,-.16,.15),(.04,.04,.3),mat("holzD")) for q in(-1,1)]; return m
    if s=="chaos":
        chaosrunde(); w_=.10*sin(t*6); brett(-.66,-.30); m=willi((-.68,.14,0),.10,[HANG[0],((.36,-.20,.24),(.16+w_,-.42,.16),{"dir":(0,-.6,-.4)})],blink=.4); eisen(m[1],(.16+w_,-.42,.11)); dampf(-.47,-.30,1.02)
        k_=.03*sin(t*9); dragan((.80,-.12,-.42),-pi/2-.25,[((-.28,-.20,.34),(-.10,-.36,.34+k_),{"dir":(.3,-.6,0)}),((.28,-.20,.34),(.10,-.36,.34-k_),{"dir":(-.3,-.6,0)})],sitz=1,hrot=(.05,0,.75)); can((.34,1.10,0),-.10,[((-.28,-.18,.36),(-.28,-.38,.44+.04*sin(t*8)),{"dir":(-.2,-.5,.4)}),((.26,-.18,.34),(-.02,-.40,.46),{"dir":(-.5,-.5,.3)})],hrot=(.22,0,-.1)); katze(.52,-.95,0,.5+.2*sin(t),"grau")
        cam((.0,-3.85+.25*p,1.62),(.0,.4,.98),50)
    if s=="canw":
        m=chaosrunde(); can((.22,1.02,0),-.02,[((-.30,-.18,.34),(-.17,-.40,.42),{"dir":(.2,-.5,.4)}),((.30,-.18,.34),(.17,-.40,.44),{"dir":(-.2,-.5,.4)})],blink=0,hrot=(.0,.10*sin(t*2.5),.16)); cam((.25,-1.45+.1*p,1.62),(.18,.7,1.34),46)
    if s=="buegel":
        TX["willi"]="w_schuerze"; brett(-.85,.0); m=willi((-.88,.46,0),.12,[HANG[0],((.36,-.20,.24),(.20,-.42,.16),{"dir":(0,-.6,-.4)})],hrot=(.06,.04*tk,.16)); eisen(m[1],(.20,-.42,.11)); box(None,(-.62,.02,.915),(.26,.22,.012),mat("w_brand")); dampf(-.52,.14,1.06,"rauchd",7,.065); dampf(-.40,.2,1.10,"staub",5,.055); cam((-.50,-1.62+.1*p,1.50),(-.80,.5,1.28),46)
    if s=="hahn":
        X=8; tropfen(X,1.70,1.12,.93); lathe(None,[(.05+.05*((t/.62)%1),0),(.055+.05*((t/.62)%1),.006)],mat("welleB",1,.3),n=14,loc=(X,1.69,.922)); cam((X+.16-.08*p,.72+.10*p,1.32),(X,1.80,1.06),42)
    if s in("kueche","schmitzk"): tropfen(8,1.70,1.12,.93)
    if s=="kueche":
        m=willi((7.75,.95,0),.10,[HANG[0],((.38,-.14,.34),(.34,-.34,.56),{"dir":(.1,-.2,1)})]); limb(m[1],(.34,-.36,.48),(.36,-.38,.84),.018,.022,mat("red")); box(m[1],(.37,-.40,.90),(.12,.04,.10),mat("steel")); dragan((7.20,1.30,0),.3); can((8.52,1.30,0),-.30); cam((7.90,-1.75+.15*p,1.55),(7.88,1.1,1.22),48)
    if s=="schmitzk": schmitz((8.02,.72,0),-.04,[((-.30,-.16,.24),(-.10,-.32,.26),{"dir":(.5,-.3,.3)}),((.30,-.16,.24),(.10,-.32,.26),{"dir":(-.5,-.3,.3)})],hrot=(-.04,.05*tk,.10*sin(t*1.6))); cam((8.0,-.95+.14*p,1.30),(8.02,.7,1.20),42)
    if s in("birne","oben","katze"):   # Dragan haelt die Birne fest, die anderen drehen ihn
        dr=t*3.2 if s=="birne" else (.45 if s=="oben" else 0); box(None,(0,.45,.37),(.90,.70,.05),mat("eiche"),us=.8); [limb(None,(q*.36,.45+w_*.26,0),(q*.36,.45+w_*.26,.36),.03,.03,mat("holzD")) for q in(-1,1) for w_ in(-1,1)]; kat=s=="katze"; d_=dragan((0,.45,.40),dr,[UP(-1,.05,.92) if not kat else HANG[0],UP(1,.05,.92) if not kat else HANG[1]],hrot=(-.25 if not kat else .0,0,0),blink=.35 if not kat else .6)
        limb(None,(0,.28 if 0 else .45,2.72),(0,.45,2.52),.01,.01,mat("dark"),n=4); 
        if not kat: lathe(d_[1],[(.02,-.07),(.055,0),(.03,.06)],mat("lampe",1,3.5),n=9,loc=(0,-.24,1.02))
        else: vor=set(bpy.data.objects); katze(0,0,0,.1,"grau"); ke_=empty(None,(0,.40,2.13+.01*sin(t*8))); ke_.scale=(1.5,)*3; [setattr(o,"parent",ke_) for o in bpy.data.objects if o not in vor and o is not ke_ and o.parent is None]
        if s=="birne": willi((-.66,.30,0),.9+.2*sin(t*6),[((-.34,-.2,.34),(-.1,-.42,.30),{"dir":(.3,-.6,0)}),((.34,-.2,.34),(.1,-.42,.30),{"dir":(-.3,-.6,0)})]); can((.66,.30,0),-.9+.2*sin(t*6),[((-.30,-.2,.34),(-.1,-.42,.34),{"dir":(.3,-.6,0)}),((.30,-.2,.34),(.1,-.42,.34),{"dir":(-.3,-.6,0)})]); cam((.05,-3.25,1.45),(.0,.45,1.38),48)
        if s=="oben": willi((-.90,.75,0),.6,hrot=(-.15,0,.1)); schmitz((.56,.02,0),-.25,[HANG[0],((.34,-.14,.34),(.30,-.28,.66),{"dir":(.0,-.1,1),"point":1})],hrot=(-.10,.05*tk,-.05)); cam((.16,-2.75+.1*p,1.60),(.16,.4,1.48),50)
        if kat: willi((-.62,.95,0),.2,blink=0,hrot=(-.35,0,.3)); can((.60,.95,0),-.2,blink=0,hrot=(-.35,0,-.3)); cam((0,-2.45+.1*p,1.70),(0,.45,1.74),48)
    if s=="treppe":
        h=.25*p; kl=klavier((36+.02*sin(t*14),.95+h,.92+h*.6),0,.92); kl.rotation_euler=(.34,.05*sin(t*9),0); willi((35.55,-.55+h,.0+h*.3),pi,[UP(-1,.3,.66),UP(1,.3,.66)]); dragan((36.42,-.45+h,.0+h*.3),pi,[UP(-1,.3,.66),UP(1,.3,.66)]); can((36.0,2.15+h*.5,1.45),0,[((-.3,-.2,.3),(-.3,-.42,.3),{}),((.3,-.2,.3),(.3,-.42,.3),{})],blink=0,jaw=.03,hrot=(.1,.15*sin(t*12),0)); cam((35.85,-3.0,1.75),(36,1.0,1.35),50); wk=.02
    if s in("klavier","fenster","draganl"):
        X=14; z_=.5*max(0,1-u/.10) if s=="klavier" else 0; klavier((X-.25 if s=="klavier" else X-.45,1.30,z_),.0)
        if s=="klavier": dz=.06*sin(t*16); willi((X-.98,.62,0),.45,lean=.20,jaw=.02+.012*sin(t*16),blink=.8,hrot=(.12+dz*.5,0,.0)); dragan((X+.54,.62,0),-.40,lean=.20,jaw=.015+.01*sin(t*14),hrot=(.1+dz*.5,0,0)); can((X-.25,1.72,.06),0,lean=.25,jaw=.025,blink=.9,hrot=(.10+dz*.4,0,-.25)); wk=.05*max(0,1-u*3); cam((X-.22,-3.3,1.60),(X-.22,.9,1.0),51)
        if s=="fenster": schmitz((X+.72,1.05,0),.35,[((-.30,-.14,.28),(-.22,-.34,.44),{"dir":(.1,-.1,1)}),HANG[1]],hrot=(.0,.05*tk,-.15 if p>.4 else .9)); willi((X+.06,.70,0),.55,blink=0,hrot=(0,0,.25)); cam((X+.52,-1.35+.1*p,1.45),(X+.52,1.0,1.26),47)
        if s=="draganl": dragan((X-.12,.42,0),.06,hrot=(.05,0,.05),blink=.5); willi((X-.85,.9,0),.3,blink=1,hrot=(.35,0,0)); can((X+.55,.95,0),-.2,blink=0,jaw=.02); cam((X-.05,-1.25+.12*p,1.52),(X-.10,.5,1.38),44)
    if s=="rauche": m=willi((-.15,.20,0),.05,[HANG[0],((.38,-.14,.34),(.22,-.34,.56),{"dir":(-.2,-.2,1)})],blink=.4); zigi(m); box(m[1],(.19,-.36,.66),(.04,.025,.09),mat("red")); box(m[1],(.19,-.36,.715),(.04,.025,.02),mat("steel")); p>.45 and lathe(m[1],[(.003,0),(.013,.02),(.002,.06)],mat("w_flamme",1,4),n=6,loc=(.19,-.36,.73)); dragan((.95,1.0,0),-.3); cam((.02,-1.65+.15*p,1.52),(-.08,.3,1.36),44)
    if s in("torte","kerzen"):
        ke=s=="kerzen"; box(None,(.15,-.10,.72),(1.5,.70,.05),mat("eiche"),us=.8); box(None,(.15,-.10,.75),(1.2,.72,.008),mat("weiss")); [limb(None,(.15+q*.64,-.10+w_*.25,0),(.15+q*.64,-.10+w_*.25,.7),.03,.03,mat("holzD")) for q in(-1,1) for w_ in(-1,1)]
        if not ke: schmitz((.18,.50,0),.0,[((-.32,-.18,.26),(-.34,-.40,.20),{"dir":(0,-.4,.6)}),((.32,-.18,.26),(.34,-.40,.20),{"dir":(0,-.4,.6)})],hrot=(.0,.05*tk,.10)); torte(.14,-.12,.76,0); m=willi((-.56,.72,0),.35,blink=0,hrot=(.12,0,.25)); zigi(m); cam((-.06,-2.35+.15*p,1.60),(-.06,.3,1.10),49)
        else: torte(.06,-.12,.76,1.5); m=willi((-.42,.55,0),.30,[HANG[0],((.38,-.16,.32),(.28,-.38,.44),{"dir":(-.1,-.2,1)})],blink=0 if u<.7 else .5,hrot=(.10,.06*sin(t*12)*(u<.7),.2)); zigi(m); box(m[1],(.26,-.40,.53),(.04,.025,.09),mat("red")); (int(t*8)%3==0) and [box(m[1],(.26+.03*q,-.41,.60),(.008,.008,.02),mat("funkeG",1,3),(0,q*.5,0)) for q in(-1,0,1)]; schmitz((.50,.66,0),-.25,blink=.8,jaw=.012,hrot=(.0,0,.12*sin(t*6))); cam((.03,-2.35+.15*p,1.62),(.03,.3,1.10),49)
    if s=="baum":
        X=28; TX["can"]="w_baum"; SLX["can"]="w_rindeA"; m=can((X,.75,.5),.0,[((-.42,-.06,.52),(-.62,-.10,.80),{"dir":(-.3,0,1)}),((.42,-.06,.52),(.62,-.10,.80),{"dir":(.3,0,1)})],blink=0,hrot=(0,.05*sin(t*3),0)); [lathe(m[2],[(.03,-.08),(.10,0),(.04,.09)],mat(("w_laub","w_laubH")[q%2]),n=8,loc=(.20*cos(f),.07,.10+.17*sin(f))) for q in range(11) for f in[-.5+q*.413]]; [lathe(m[1],[(.03,-.08),(.11,0),(.04,.08)],mat(("w_laub","w_laubH")[q%2]),n=8,loc=(w_*(.60+.07*(q%2)),-.06,.80+.06*q)) for w_ in(-1,1) for q in range(3)]; [lathe(m[2],[(.01,-.03),(.032,0),(.012,.03)],mat("red"),n=7,loc=(x,-.03,z2)) for x,z2 in((-.17,.20),(.15,.24))]
        [(lathe(None,[(.05,-.13),(.11,-.05),(.12,.04),(.07,.13),(.01,.15)],mat(c_),n=10,loc=(X+x,-1.35,1.02+.02*sin(t*4+n))),lathe(None,[(.18,.3),(.20,.6),(.13,.82),(.05,.88)],mat(d_),n=10,loc=(X+x,-1.35,.0))) for n,(x,c_,d_) in enumerate(((-.44,"holzD","red"),(.42,"yel","navy"),(-.02,"dark","gruen")))]; cam((X,-2.9+.25*p,1.55),(X,.7,1.62),46)
    if s=="publikum":
        X=28; [box(None,(X-1.2+.6*n,-2.35,.55),(.5,.06,.5),mat("holzD")) for n in range(5)]; m=willi((X-.12,-2.55,-.32),pi,[HANG[0],((.34,-.16,.34),(.14,-.24,.62),{"dir":(-.3,-.1,1)})],sitz=0,blink=.75,hrot=(.0,.05*tk,.05)); box(m[1],(.11,-.27,.72),(.11,.03,.11),mat("weiss")); lathe(m[2],[(.002,.02),(.010,0),(.004,-.014)],mat("badew",1,.5),n=6,loc=(.045,-.135,-.01-.05*((t*.9)%1))); schmitz((X+.44,-2.75,-.05),pi-.10,blink=.6,jaw=.012); dragan((X-.66,-2.85,-.25),pi+.15,blink=.8,hrot=(.25,0,0)); cam((X-.06,.05-.12*p,1.50),(X-.08,-2.6,1.12),46)
    if s in("foto","blitz","schrei"):
        X=42; [TX.__setitem__(n,f"w_strick{q}") or SLX.__setitem__(n,f"w_arm{q}") for q,n in((1,"willi"),(2,"dragan"),(3,"can"))]; bz=s=="blitz"; auf=s=="schrei"; g_=dict(jaw=.012) if not auf else {}
        m=willi((X+.0 if auf else X-.40,.62,0),.08,blink=0 if auf else .1,hrot=(-.05,.04*tk,-.35 if auf and u<.25 else .02),**({} if auf else dict(jaw=.006))); dragan((X+.50,.85,0),-.12,blink=.35 if not auf else 0,**({} if auf else dict(jaw=.006))); can((X+.02 if not auf else X-.50,1.18 if not auf else .95,.16),.05,blink=0,jaw=.014)
        if not auf: schmitz((X+.10,.28,0),-.02,hrot=(-.05,.05*tk,.03),**({} if wh=="O" else dict(jaw=.012)))
        cam((X+.03,-2.75+.14*p,1.52),(X+.03,.6,1.18),48) if not auf else cam((X+.02,-1.25+.14*p,1.60),(X+.0,.6,1.44),45)
        if bz: u<.22 and box(None,(X,-1.2,1.4),(3,.01,3),mat("weiss",1,6*(1-u*3)+.5)) if u<.09 else None; al((X,-1.9,1.6),260*max(0,1-u*3),.5,(1,1,1),(X,.6,1.2))
    if s=="titel":
        X=42; [TX.__setitem__(n,f"w_strick{q}") or SLX.__setitem__(n,f"w_arm{q}") for q,n in((1,"willi"),(2,"dragan"),(3,"can"))]
        m=willi((X-.36,.55,0),.10,jaw=0,blink=.35,hrot=(0,0,.05)); zigi(m); d_=dragan((X+.46,.70,0),-.10,jaw=0,blink=.4,hrot=(0,0,0));
        can((X+.04,1.15,.12),0,jaw=.0,blink=0,hrot=(0,0,-.12)); schmitz((X+.10,.02,0),-.02,blink=0,jaw=.014,hrot=(-.05,0,.03)); cam((X+.04,-2.35,1.55),(X+.04,.6,1.50),50)
    if s=="marlies":
        X=20; m=marlies((X+.12,.30),-.05,[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.34,-.16,.30),(.26,-.42,.44),{"dir":(-.1,-.3,1)})],hrot=(.03,.05*tk,.12)); limb(m[1],(.26,-.45,-.05),(.24,-.45,.98),.016,.016,mat("holz")); box(m[1],(.24,-.45,1.00),(.30,.07,.07),mat("holzD")); box(m[1],(.24,-.45,1.08),(.28,.05,.10),mat("yel")); cam((X+.10,-1.80+.12*p,1.52),(X+.14,.2,1.34),45)
    if s=="ende":
        X=20; w_=.16*sin(t*8); m=schmitz((X-.36,-.95,0),.30,[((-.28,-.20,.34),(-.05+w_*.5,-.36,.38),{"dir":(.2,-.3,.6)}),((.28,-.20,.28),(.08+w_*.5,-.36,.14),{"dir":(-.2,-.3,.4)})],jaw=.02,anger=.8,blink=.2,hrot=(.05,0,.1)); limb(m[1],(-.05+w_*.5,-.38,.52),(.25+w_,-.50,-.76),.016,.016,mat("holz")); box(m[1],(.25+w_,-.50,-.79),(.34,.09,.10),mat("yel")); dampf(X-.15+w_,-1.55,.05,"staub",5,.035)
        marlies((X+.34,.30),-.10,[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.16,.34),(.12,-.34,.52),{"dir":(-.3,-.2,.8)})],blink=.8,jaw=0,hrot=(-.06,0,.1)); tasse(X+.48,-.06,1.28) if 0 else None; cam((X-.02,-3.75+.18*p,1.55),(X-.02,-.1,1.02),48)
    if wk: R=random.Random(i); o=SC.camera; o.location=o.location+Vector((R.uniform(-wk,wk),0,R.uniform(-wk,wk)))
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
