# szenen_f5.py timing.json ORDNER still t.. | seg i n : "Die Badewanne". Ein aufgeschnittenes Haus bei x=0 (Stockwerke 0 Keller, 1 Praxis, 2 Schlafzimmer, 3 Frau Schmitz, 4 Bad), Buero bei x=20
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); exec(q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")])
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["krause"]=dict(w=.225,sl="haut_krause",pt="haut_krause",hd="haut_krause",hw=.24,d=.80,dick=1); STY["helga"]=dict(w=.20,sl="haut_helga",pt="tuerkis",hd="haut_helga",hw=.215,d=.74,frau=1); STY["lindlar"]=dict(w=.21,sl="kittel",pt="cord",hd="handW",hw=.23,d=.76)
STY["nachbar"]=dict(w=.215,sl="haut_nachbar",pt="navy",hd="haut_nachbar",hw=.23,d=.76); STY["nachbarB"]=dict(w=.23,sl="bmantel",pt="navy",hd="haut_nachbar",hw=.23,d=.80)
SH=2.5; Z=lambda e:SH*e; HB,HV,HH=.86,-.32,.84   # Stockwerkshoehe, Loch: halbe Breite, vorn, hinten
BO=["kellerboden","fl_boden","teppich","diele","bad_boden"]; WA=["ziegelrot","praxisw","rosen","tapete","bad_wand"]
def haus():
    for e in range(5):
        z=Z(e); w=mat(WA[e]); box(None,(0,2.1,z+1.15),(4.2,.12,2.3),w,us=1.2); [box(None,(q*2.05,.45,z+1.15),(.12,3.3,2.3),w,us=1.2) for q in(-1,1)]
        for m,o,h in(((mat(BO[e]),z-.02,.04),(mat("beton2"),z-.12,.16))):
            if e==0: box(None,(0,.45,o),(4.2,3.4,h),m,us=1.3); continue
            [box(None,(q*(HB+2.1)/2,.45,o),(2.1-HB,3.4,h),m,us=1.3) for q in(-1,1)]; box(None,(0,(HV-1.25)/2,o),(2*HB,1.25+HV,h),m,us=1.3); box(None,(0,(HH+2.1)/2,o),(2*HB,2.1-HH,h),m,us=1.3)
        [box(None,(q*2.12,-1.20,z+1.15),(.16,.10,2.5),mat("ziegelrot"),us=1.2) for q in(-1,1)]
    z=Z(5); box(None,(0,.45,z-.10),(4.5,3.6,.18),mat("ziegelrot"),us=1.2); [box(None,(q*1.16,.45,z+.62),(2.75,3.6,.12),mat("steinH"),(0,q*.52,0),us=.8) for q in(-1,1)]; box(None,(0,2.0,z+.55),(2.4,.1,1.0),mat("putz"),us=1.2)
    # 0 Keller: Saeulenstumpf, Rohre, Schutt
    [box(None,(1.12,1.15,.10+i*.13),(.36-.03*i,.36-.02*i,.13),mat("ziegelrot"),(0,0,i*.05),us=.6) for i in range(4)]; box(None,(1.12,1.15,2.16),(.34,.34,.28),mat("ziegelrot"),us=.6); R=random.Random(3); [box(None,(1.0+R.uniform(-.6,.4),.85+R.uniform(-.35,.4),.05),(.20,.10,.08),mat("ziegelrot"),(R.uniform(-.4,.4),0,R.uniform(0,3)),us=.5) for i in range(12)]
    [rohr(None,(-2,1.95,h),(2,1.95,h),.045,m) for h,m in((2.02,"kupfer"),(1.86,"grau"))]; box(None,(-1.55,1.80,.55),(.7,.35,1.1),mat("beigeD")); [box(None,(-1.55,1.62,h),(.6,.02,.03),mat("dark")) for h in(.3,.6,.9)]; al((0,1.6,2.2),14,.8,(1,.9,.7),(0,.4,.9))
    # 1 Praxis
    z=Z(1); box(None,(-.95,2.02,z+1.55),(.46,.03,.70),mat("sehtafel")); box(None,(.95,2.02,z+1.92),(.80,.03,.22),mat("s_praxis")); box(None,(1.45,1.70,z+.75),(.7,.5,1.5),mat("kittel")); [box(None,(1.45,1.44,z+h),(.62,.02,.02),mat("steel")) for h in(.5,1.0)]; box(None,(-1.35,1.55,z+.50),(1.1,.6,.12),mat("schwarz")); [limb(None,(x,1.55,z),(x,1.55,z+.45),.03,.03,mat("steel")) for x in(-1.75,-.95)]
    # 2 Schlafzimmer: Bett an der Rueckwand
    z=Z(2); box(None,(.45,2.0,z+.70),(2.0,.08,1.2),mat("holzD")); box(None,(.45,1.48,z+.24),(1.9,1.10,.44),mat("holzD")); box(None,(.45,1.48,z+.50),(1.84,1.08,.14),mat("weiss")); [box(None,(.45+q*.48,1.92,z+.82),(.74,.14,.42),mat("kissen"),(-.2,0,0)) for q in(-1,1)]; box(None,(-1.45,1.85,z+.28),(.5,.4,.56),mat("holzD")); limb(None,(-1.45,1.85,z+.56),(-1.45,1.85,z+.82),.03,.02,mat("messing")); lathe(None,[(.17,0),(.10,.22)],mat("rosa",1,.6),n=10,loc=(-1.45,1.85,z+.80))
    # 3 Frau Schmitz: Schrank, Bild
    z=Z(3); box(None,(-1.45,1.75,z+.85),(1.0,.45,1.7),mat("eiche"),us=1.0); [box(None,(-1.45+q*.24,1.52,z+1.15),(.40,.02,.8),mat("fenster",1,.2)) for q in(-1,1)]; box(None,(.35,2.02,z+1.65),(.85,.04,.55),mat("holzD")); box(None,(.35,1.99,z+1.65),(.75,.02,.45),mat("wiese")); box(None,(1.45,2.02,z+1.5),(.7,.04,.9),mat("fenster",1,.35))
    # 4 Bad
    z=Z(4); box(None,(-1.3,2.02,z+1.5),(.6,.03,.7),mat("him_b",1,.4)); lathe(None,[(.10,0),(.11,.3),(.24,.7),(.26,.8)],mat("wanneW"),n=12,loc=(-1.3,1.75,z)); rohr(None,(.0,1.98,z),(.0,1.98,z+1.0),.03,"kupfer")
haus(); buero(); welt(.50)
for e,(p1,c1) in enumerate(((52,(1,.90,.74)),(58,(.94,.98,1)),(52,(1,.84,.74)),(56,(1,.93,.80)),(50,(.92,.97,1)))): al((-1.1,-2.4,Z(e)+2.0),p1,1.0,c1,(0,.6,Z(e)+.9)); al((1.5,-1.0,Z(e)+2.1),18,.7,(1,.95,.86),(-.1,1.0,Z(e)+.9))
al((0,.2,Z(2)-.7),16,.5,(1,.93,.84),(.1,.5,Z(2)+2)); al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); al((3,-14,9),700,4,(1,.96,.9),(0,0,6))
DICHT=os.environ.get("DICHT","1")=="1"
if DICHT: exec(open(HIER+"/dicht_f5.py").read())
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m,h_=0): h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045+.01*h_,v.z-.012-.02*h_)); c.rotation_euler=(pi/2+.15-1.1*h_,0,.15); stange(c)   # wird nie angezuendet
def ohne_beine(r):
    for o in list(bpy.data.objects):
        if o.parent==r[0] and o!=r[1]: bpy.data.objects.remove(o,do_unlink=True)
def haube(m):
    e=empty(m[2],(0,.045,.035)); e.rotation_euler=(-.20,0,0); lathe(e,[(.134,.030),(.142,.045),(.134,.058),(.150,.095),(.140,.150),(.095,.195),(.02,.212)],mat("haube"),1,1.12,n=14); R=random.Random(2)
    for i in range(16): a=R.uniform(0,2*pi); h=R.uniform(.08,.16); r_=.151 if h<.12 else .138; lathe(e,[(.004,-.012),(.014,0),(.004,.012)],mat("weiss"),n=6,loc=(r_*cos(a),r_*1.12*sin(a),h))
def ente(par,loc,rz=0): e=empty(par,loc,rz); g=mat("ente"); lathe(e,[(.03,-.03),(.065,0),(.055,.035),(.02,.05)],g,1,1.35,n=9); lathe(e,[(.02,-.03),(.042,0),(.02,.035)],g,n=8,loc=(0,-.045,.075)); box(e,(0,-.095,.07),(.03,.03,.014),mat("orange")); [box(e,(q*.018,-.082,.086),(.010,.008,.012),mat("dark")) for q in(-1,1)]
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); V=k.get("v",0); a=k.get("t0",a); b=k.get("t1",b); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5); g=k.get("g",0)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; ET=k.get("e",0); wk=0
    if DICHT: leben(t,s)
    def zu(n):   # noch heile Decken: Boden von Stockwerk 1..n
        for q in range(1,n+1): box(None,(0,(HV+HH)/2,Z(q)-.02),(2*HB,HH-HV,.04),mat(BO[q]),us=1.3); box(None,(0,(HV+HH)/2,Z(q)-.12),(2*HB,HH-HV,.16),mat("beton2"),us=1.3)
    def kante(q):   # ausgefranster Rand am Loch in Boden q
        R=random.Random(q); 
        for n in range(16): sd=R.randrange(4); f=R.uniform(-1,1); x,y=((f*HB,HV),(f*HB,HH),(-HB,(HV+HH)/2+f*.5),(HB,(HV+HH)/2+f*.5))[sd]; box(None,(x,y,Z(q)-.08),(R.uniform(.10,.24),R.uniform(.10,.22),.13),mat(("beton2","holz","ziegelrot")[n%3]),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,3)),us=.7)
    def wanne(z,x=0,kipp=0,jaw=0,hr=None,arm=None,voll=1,kr=1,y=.26,blink=None):
        w=empty(None,(x,y,z)); w.rotation_euler=(0,kipp,0); lathe(w,[(.27,.06),(.35,.12),(.40,.34),(.425,.52),(.465,.545),(.465,.58),(.43,.59)],mat("wanneW"),1.48,1,n=20); [lathe(w,[(.05,0),(.035,.05),(.06,.12)],mat("messing"),n=7,loc=(qx*.36,qy*.18,0)) for qx in(-1,1) for qy in(-1,1)]
        R=random.Random(7)
        for n in range(int(26*voll)): f=R.uniform(0,2*pi); d_=R.uniform(.35,.95); r_=R.uniform(.06,.115); lathe(w,[(r_*.5,-r_*.7),(r_,0),(r_*.75,r_*.55),(r_*.2,r_*.8)],mat("schaum",1,.12),n=8,loc=(.60*d_*cos(f),.37*d_*sin(f),.60+.012*sin(t*5+n)))
        ente(w,(.42,-.24,.70),.5+.2*sin(t*4)); [limb(w,(.40+q*.10,.12,.55),(.48+q*.11,.10,.80),.045,.035,mat("haut_krause")) for q in(-1,1)]; [box(w,(.49+q*.11,.07,.84),(.075,.07,.17),mat("haut_krause"),(.1,0,q*.1)) for q in(-1,1)]; [lathe(w,[(.006,-.018),(.016,0),(.006,.018)],mat("haut_krause"),n=6,loc=(.49+q*.11+(c_-2)*.018+q*.012,.04,.925-.004*abs(c_-2))) for q in(-1,1) for c_ in range(5)]
        if not kr: return w,None
        ar=arm or [((-.36,-.14,.20),(-.33,-.36,.32),{"dir":(.1,-.5,-.3)}),((.38,-.12,.34),(.35,-.30,.62+.02*sin(t*5)),{"dir":(0,-.1,1)})]
        m=figur("krause",(-.16,.04,-.56),0,ar,jaw=jaw,blink=bl(3) if blink is None else blink,hrot=hr or (0,.03*tk,.04*sin(t*2))); ohne_beine(m); m[0].parent=w; haube(m)
        if not arm: h=ar[1][1]; limb(m[1],(h[0],h[1]-.04,h[2]-.10),(h[0],h[1]-.04,h[2]+.24),.013,.013,mat("holz")); box(m[1],(h[0],h[1]-.06,h[2]+.29),(.075,.07,.13),mat("ente"))
        R=random.Random(9); [lathe(m[1],[(.02,-.03),(.05,0),(.02,.035)],mat("schaum",1,.12),n=7,loc=(R.uniform(-.2,.2),-.17+R.uniform(-.02,.02),.30+R.uniform(0,.10))) for n in range(7)]
        return w,m
    def krach(z,v,sd=1,x=0,r=1.0):   # Staub und Splitter, v = Zeit seit dem Aufprall
        if v<0: return
        R=random.Random(sd)
        for n in range(22):   # Brocken fliegen
            f=R.uniform(0,2*pi); sp=R.uniform(.6,2.0)*r; h=z+.3+R.uniform(1,3.2)*v-4.5*v*v
            if h>z+.02: box(None,(x+sp*cos(f)*v,.2+.8*sp*sin(f)*v,h),(R.uniform(.05,.14),R.uniform(.04,.09),R.uniform(.03,.06)),mat(("holz","beton2","ziegelrot","schaum")[n%4]),(n+v*9,n*2+v*7,n))
        if v<1.0:
            for n in range(10): f=n*.63+sd; rr=.35+1.1*v; q_=.20*(1-v)*(.7+.5*R.random()); lathe(None,[(q_*.4,-q_*.8),(q_,0),(q_*.4,q_*.8)],mat("staub"),n=7,loc=(x+rr*cos(f),.2+.6*rr*sin(f),z+.12+.35*v))
    def riesel(z,n=14,sd=4,w=.7):   # Putz rieselt von der Decke
        R=random.Random(sd)
        for m_ in range(n): v=(R.random()+t*1.1)%1; box(None,(R.uniform(-w,w),R.uniform(-.2,.7),z+2.2-2.2*v*v),(.03,.03,.04),mat("staub"),(m_,t*5,0))
    def tropf(n,x0,y0,z0,vx,vy,vz,m="badew",sd=6,gr=.018,bo=0,sp=1.5):
        R=random.Random(sd)
        for m_ in range(n):
            v=(R.random()+t*sp)%1; h=z0+R.uniform(.25,1)*vz*v-3.0*v*v
            if h>bo: box(None,(x0+R.uniform(-1,1)*vx*v,y0+R.uniform(vy,vy*.2)*v,h),(gr,gr,gr*2),mat("schaum" if m_%3==0 else m,1,.25),(m_,m_*2,0))
    def tisch(z,kaputt=0):
        h=.74 if not kaputt else .46
        box(None,(.10,.20,z+h),(1.7,.95,.05),mat("eiche"),(0,0 if not kaputt else .03,0),us=.9); box(None,(.10,.20,z+h+.028),(1.3,.97,.008),mat("weiss")); [limb(None,(.10+qx*(.7+.18*kaputt),.20+qy*.35,z),(.10+qx*.7,.20+qy*.35,z+h),.035,.04,mat("holzD")) for qx in(-1,1) for qy in(-1,1)]
        lathe(None,[(.06,0),(.12,.03),(.13,.05)],mat("weiss"),n=14,loc=(.72,-.10,z+h+.03)); lathe(None,[(.115,.045),(.115,.048)],mat("suppe",1,.2),n=14,loc=(.72,-.10,z+h+.032))
    def schmitz(z,**kw):
        z_=.02*sin(t*3); m=figur("frau_schmitz",(.86,.42,z),-.28,kw.pop("arms",[HANG[0],((.33,-.14,.34),(.16,-.36,.46+z_),{"dir":(-.3,-.3,.8)})]),jaw=j("O",.030),blink=kw.pop("blink",bl(1)),hrot=kw.pop("hrot",(.02,.04*tk,-.30)),**kw)
        limb(m[1],(.15,-.40,.44+z_),(.06,-.44,.60+z_),.009,.009,mat("steel")); lathe(m[1],[(.012,-.03),(.026,0),(.012,.03)],mat("steel"),n=7,loc=(.05,-.445,.63+z_)); return m
    def bett(z,B=0,**kw):   # Helga und der Nachbar unter der Decke
        h_=((-.30,-.16,.30),(-.12,-.26,.40),{"dir":(.3,-.1,.8)}),((.30,-.16,.30),(.12,-.26,.40),{"dir":(-.3,-.1,.8)})
        m=figur("helga",(.06,1.60,z+.02),.05,list(h_),jaw=j("H",.032),blink=bl(5) if wh!="H" else 0,hrot=kw.get("hh",(.0,.05*tk,.05))); ohne_beine(m)
        n=figur("nachbarB" if B else "nachbar",(.88,1.64,z-.24),-.05,[((-.32,-.12,.26),(-.16,-.28,.26),{"dir":(.3,-.1,.8)}),((.32,-.12,.26),(.16,-.28,.26),{"dir":(-.3,-.1,.8)})],blink=0,hrot=kw.get("hn",(0,0,.15*sin(t*1.5)))); ohne_beine(n)
        x_,o_=(.45,.98 if not B else .80); box(None,(x_,1.24,z+.70),(1.80,.50,.26),mat("bettw"),(.12,0,0),us=.8); box(None,(.06,1.28,z+.90),(.58,.09,.22),mat("bettw"),(-.10,0,.05),us=.8)
        if not B: box(None,(.88,1.27,z+.98+.02*sin(t*9)),(.72,.10,.42),mat("bettw"),(-.1,0,-.05),us=.8)
        return m,n
    def arzt(z,loc=(.74,.02),rz=-.35,**kw):
        m=figur("lindlar",(loc[0],loc[1],z),rz,[((-.34,-.16,.26),(-.14,-.36,.30),{"dir":(.4,-.4,.4)}),((.34,-.16,.30),(.10,-.38,.42+.015*sin(t*11)),{"dir":(-.4,-.3,-.2)})],jaw=j("L",.028),blink=kw.pop("blink",.45),hrot=kw.pop("hrot",(.16,.03*tk,-.05)),**kw)
        box(m[1],(-.02,-.42,.36),(.26,.02,.34),mat("holz"),(-.5,0,0)); box(m[1],(-.02,-.435,.37),(.22,.012,.29),mat("papier"),(-.5,0,0)); limb(m[1],(.09,-.42,.40),(.05,-.45,.50),.007,.007,mat("blau")); return m
    def willi(loc,rz=0,**kw): kw.setdefault("jaw",j("W",.034)); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,kw.pop("arms",[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]),**kw)
    def dragan(loc,rz=0,**kw): kw.setdefault("jaw",j("D",.022)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); return figur("dragan",loc,rz,kw.pop("arms",HANG),**kw)
    def can(loc,rz=0,ham=0,**kw):
        kw.setdefault("jaw",j("C",.03)); kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(-.02,.04*tk,.05)); m=figur("can",loc,rz,[((-.32,-.16,.26),(-.10,-.32,.22),{"dir":(.5,-.2,.3)}),((.32,-.16,.32),(.12,-.32,.40),{"dir":(-.5,-.2,.3)})] if ham else kw.pop("arms",HANG),**{a_:b_ for a_,b_ in kw.items() if a_!="arms"})
        if ham: limb(m[1],(-.22,-.36,.02),(.26,-.36,.62),.019,.019,mat("holz")); h=empty(m[1],(.27,-.36,.64)); h.rotation_euler=(0,.67,0); box(h,(0,0,0),(.28,.13,.13),mat("steel"))
        return m
    def schaumig(m,n=9,sd=3): R=random.Random(sd); [lathe(m[2],[(.02,-.02),(.05,.01),(.02,.045)],mat("schaum",1,.15),n=7,loc=(.10*cos(q*.7),.03+.05*sin(q*1.9),.115+.03*sin(q*2.3))) for q in range(n)]
    def nass():   # Willi, Dragan und Can triefen neben der Wanne
        m=willi((-.92,.66,0),.30,blink=.5,jaw=j("W",.034)); schaumig(m); zigi(m,1); m=dragan((.72,1.12,0),-.2); schaumig(m,7,4); m=can((1.22,.60,0),-.35); schaumig(m,8,5); tropf(26,0,.5,1.5,1.3,-.5,.5,bo=.03); lathe(None,[(1.3,.004),(1.35+.03*sin(t*3),.012)],mat("badew",1,.15),1.1,.8,n=20,loc=(0,.35,0))
    HOCH=[((-.38,-.10,.46),(-.30,-.20,.80),{"dir":(.1,0,1)}),((.38,-.10,.46),(.30,-.20,.80),{"dir":(-.1,0,1)})]
    fall=lambda h0,v:max(0,h0-4.9*v*v*1.5)   # Hoehe ueber dem Ziel nach v Sekunden
    # ---------- Wanne kommt durch die Decke ----------
    if s=="krach":
        z=Z(ET); zu(ET); [kante(q) for q in range(ET+1,5)]; T0=.30; v=u-T0; top={3:.46,2:0,1:0,0:0}[ET]; h=max(0,1.9*(1-(u/T0)**2)) if v<0 else .05*abs(sin(v*16))*max(0,1-v*2.5); wk=.05*max(0,1-v*3) if v>=0 else 0
        w,m=wanne(z+top+h,jaw=.03 if v<.3 else 0,arm=HOCH if v<.35 else None,blink=0,kipp=.05*sin(u*20)*max(0,1-u)); krach(z+top,v,ET+1); krach(z+2.2,u-.02,ET+9,r=.5)
        tropf(26 if v>0 else 6,0,.0,z+top+.6,1.0,-.9,2.2,bo=z,sp=1.2)
        if ET==3: tisch(z,1 if v>-.07 else 0); schmitz(z,blink=0,hrot=(-.05 if v>0 else .15,0,-.1)); cam((.20,-3.15,z+1.35),(.20,.3,z+1.08),51)
        if ET==2: bett(z,k.get("B",0),hh=(-.05,0,0),hn=(-.05,0,0)); cam((.12,-2.7,z+1.45),(.14,.6,z+1.00),50)
        if ET==1: arzt(z); cam((.14,-3.0,z+1.35),(.16,.3,z+1.05),50)
    if s=="weg":   # Boden gibt nach, Wanne sackt weg
        z=Z(ET); [kante(q) for q in range(ET,5)]; zu(ET-1); top={3:.46,2:0,1:0}[ET]; h=-4.2*max(0,u-.10)**2*2.4; wanne(z+top+h,jaw=.03,arm=HOCH,blink=0,kipp=.12*min(1,u*3)); krach(z,u-.02,ET+4); wk=.03
        if ET==3: schmitz(z,blink=0,hrot=(.30*min(1,u*4),0,-.2)); cam((.20,-3.15,z+1.35),(.20,.3,z+1.02),51)
        if ET==2: bett(z,k.get("B",0),hh=(.2*min(1,u*3),0,0),hn=(.2*min(1,u*3),0,0)); cam((.12,-2.7,z+1.45),(.14,.6,z+.95),50)
        if ET==1: arzt(z); cam((.14,-3.0,z+1.35),(.16,.3,z+1.0),50)
    if s=="haus":   # Puppenhaus: von ET+1 nach ET, Kamera faellt mit
        zu(ET); [kante(q) for q in range(ET+1,5)]; q=min(1,p*1.05); zz=Z(ET+1)-.1-(SH-.7)*q*q; wanne(zz,jaw=.03,arm=HOCH,blink=0,kipp=.15*sin(u*9)); krach(Z(ET+1)-.2,u,ET+20,r=.6); tropf(16,0,.2,zz+.6,.5,-.3,3.2,bo=-1)
        if ET>=3 or 1: schmitz(Z(3),blink=0,hrot=(.3,0,-.1))
        if ET<=2: bett(Z(2),k.get("B",0))
        if ET<=1: arzt(Z(1))
        if ET==0: willi((.0,-.5,0),0); dragan((-1.0,.6,0),.3); can((.95,.35,0),-.3,ham=1)
        cam((1.9,-9.0,zz+1.3),(.55,.4,zz+.35),44)
    # ---------- 3: Frau Schmitz ----------
    if s in("krause","schmitz","helga","paar","arzt","arztk"):
        z=Z(ET); zu(ET); [kante(q) for q in range(ET+1,5)]; riesel(z,8,ET)
    if s=="schmitz": tisch(z,1); wanne(z+.46); schmitz(z,blink=0 if g else bl(1)); tropf(8,.45,-.1,z+1.0,.25,-.3,.4,bo=z+.5); cam((.62,-1.80+.08*p,z+1.42),(.70,.4,z+1.24),44)
    if s=="krause":
        top={3:.46,2:0,1:0,0:0}[ET]; hr=k.get("hr"); q=ez(u/.3); w,m=wanne(z+top,jaw=j("K",.034),hr=(0,.04*tk,hr*q+.03*sin(t*2)) if hr else None,blink=0 if k.get("auf") else None)
        if ET==3: tisch(z,1); schmitz(z); cam((-.02,-1.85+.10*p,z+1.58),(-.02,.3,z+1.40),45)
        if ET==2: bett(z,k.get("B",0)); cam((.04,-1.95+.10*p,z+1.28),(.06,.3,z+.98),46)
        if ET==1: arzt(z,(.95,.25)); cam((-.02,-1.85+.1*p,z+1.16),(-.02,.3,z+.93),45); V and cam((1.28,-1.30,z+1.98),(-.10,.55,z+.72),54)
        if ET==0: nass(); cam((-.05,-1.95+.1*p,1.20),(-.05,.3,.95),46); V and cam((-.1,-2.75+.1*p,1.5),(.0,.4,1.02),54)
    if s=="helga": bett(z,k.get("B",0),hh=(.0,.05*tk,.12)); cam((.16,-.35+.08*p,z+1.50),(.20,1.6,z+1.26),46)
    if s=="helga" and V: wanne(z,x=-.52,y=-.05,hr=(0,0,pi*.93)); cam((.05,-1.75+.1*p,z+1.62),(.16,1.3,z+1.02),50)
    if s=="paar": bett(z,k.get("B",0),hh=(0,0,-.5*ez(u*3)),hn=(.38*ez(u*3-.6),0,.0)); cam((.62,-.45,z+1.42),(.66,1.6,z+1.14),44)
    if s=="arzt": wanne(z,y=.55,x=-.30); arzt(z,(.42,-.15),-.10,blink=0 if g else .45,hrot=(.16 if not g else 0,.03*tk,.0)); cam((.22,-2.0+.1*p,z+1.50),(.24,.2,z+1.34),44)
    if s=="titel":   # Standbild fuer das Titelbild
        z=Z(3); zu(3); kante(4); wanne(z+.50,jaw=.034,arm=HOCH,blink=0,kipp=-.05); krach(z+.46,.30,4); tisch(z,1); schmitz(z,blink=0,hrot=(-.05,0,-.1)); cam((.16,-2.75,z+1.45),(.16,.3,z+1.30),50)
    # ---------- Keller ----------
    def team(w=1,o=0,nw=0):   # o: alle schauen nach oben
        hr=lambda x:(-.42*o,0,x)
        if w: willi((-.05,-.10,0),0,hrot=hr(0) if o else (.02,.05*tk,.05),blink=0 if o else bl(0))
        dragan((-.78,.62,0),.25,**({"hrot":hr(.1),"blink":0} if o else {})); can((.80,.55,0),-.25,ham=1,**({"hrot":hr(-.1),"blink":0} if o else {}))
    if s in("canh","willi","alle","rauche","platsch","dragan","dreizwei"): zu(ET if ET else 1); riesel(0,10+16*k.get("rie",0),2,.9)
    if s=="canh": can((-.02,.05,0),0,ham=1,blink=0 if g else bl(5)); willi((-.72,.75,0),.35,hrot=(0,0,.3),blink=0); cam((.0,-1.65+.08*p,1.46),(.03,.1,1.34),45); V and cam((.72-.05*p,-.62+.1*p,1.02),(1.06,1.1,.42),48)
    if s=="willi": willi((-.05,.05,0),0,blink=0,hrot=(-.05,.05*tk,-.12)); can((.72,.70,0),-.35,ham=1); cam((.02,-1.65+.35*p,1.52),(-.02,.1,1.49),43)
    if s=="alle": wk=.02; team(o=ez(u/.35)); cam((.02,-3.0+.3*p,1.35),(.02,.3,1.30),50)
    if s=="rauche": m=willi((-.02,.10,0),0,arms=[HANG[0],((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)})],blink=.35,hrot=(0,0,0)); zigi(m); l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel")); dragan((-.72,.85,0),.25,hrot=(-.35,0,.1),blink=0); can((.66,.90,0),-.25,blink=0,hrot=(-.35,0,-.1)); cam((-.02,-1.6+.1*p,1.52),(-.02,.1,1.48),43)
    if s=="dragan": dragan((-.05,.10,0),0,arms=[HANG[0],((.38,-.10,.40),(.32,-.24,.74),{"point":1,"dir":(-.05,-.1,1)})] if g==1 else HANG); m=willi((.70,.45,0),-.3,blink=.4,hrot=(0,0,-.1)); zigi(m); cam((.05,-1.6+.08*p,1.50),(.05,.1,1.46),44)
    if s=="dreizwei":   # Dragan zaehlt an den Fingern, Willi steht genau darunter
        n=3-min(2,int(p*3)); m=dragan((-.36,.10,0),.15,hrot=(-.25,0,.1),arms=[HANG[0],((.36,-.14,.40),(.26,-.32,.66),{"dir":(0,-.1,1)})]); m=willi((.34,.30,0),-.1,blink=.35,hrot=(0,0,0),arms=[HANG[0],((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)})]); zigi(m); cam((.0,-2.45+.15*p,1.52),(.0,.2,1.42),46); V==1 and cam((.50,-.95,2.12),(.22,.25,1.42),52); V==2 and cam((-.05,-1.75,.62),(.05,.3,1.62),56)
    if s=="platsch":   # Landung hinter Willi, die Welle kommt
        T0=.22; v=u-T0; h=max(0,2.3*(1-(u/T0)**2)) if v<0 else 0; [kante(q) for q in range(1,5)]; wk=.06*max(0,1-max(0,v)*2.5); wanne(h,y=.75,jaw=.03,arm=HOCH,blink=0); krach(0,v,3); f=ez(v/.35)
        m=willi((-.02,-.25,0),0,blink=1 if v>.12 else 0,hrot=(-.05+.25*f,0,0),jaw=.02,arms=[((-.44,-.10,.36),(-.62,-.22,.50),{"dir":(-.6,-.3,.6)}),((.44,-.10,.36),(.62,-.22,.50),{"dir":(.6,-.3,.6)})]); 
        if v<.18: zigi(m)
        dragan((-.95,.65,0),.25,blink=0); can((.98,.60,0),-.25,blink=0)
        if v>0:
            for n in range(27): x_=-1.35+n*.104; hh=(1.75*sin(pi*min(1,v/.75))+.12*sin(n*2.1+t*14))*(1-.10*abs(x_)); y_=.35-1.0*f; hh>.1 and limb(None,(x_,y_+.12,0),(x_+.03*sin(n),y_-.18*f,hh),.12,.10,mat("welleB" if n%3 else "badew",1,.10),n=7); hh>.1 and [lathe(None,[(.03,-.06),(.11-.02*c_,0),(.04,.07)],mat("schaum",1,.15),n=7,loc=(x_+.04*sin(n*3+c_),y_-.20*f-.10*c_,hh+.05-.05*c_*c_)) for c_ in range(3)]
            tropf(40,0,-.1,1.2,1.3,-1.0,2.6,bo=.02,sp=1.1,gr=.03)
        cam((.0,-2.7,1.40),(.0,.2,1.22),50)
    if s in("nasswilli","draganl","unten"): [kante(q) for q in range(1,5)]
    if s=="nasswilli": m=willi((-.02,.0,0),0,blink=.5 if u<.7 else 0,hrot=(.03,0,0),jaw=j("W",.034)); schaumig(m,11); zigi(m,1); tropf(30,0,-.1,1.75,.35,-.25,.3,bo=.2,sp=1.1); wanne(0,y=1.05,x=.35); cam((-.02,-1.55+.1*p,1.54),(-.02,.1,1.50),42)
    if s=="draganl": wanne(0,x=-.42,y=.55,voll=.5); lathe(None,[(.06,0),(.06,.02)],mat("dark"),n=9,loc=(-.10,.14,.33),rot=(pi/2,0,.25)); m=dragan((.46,.10,0),-.25,arms=[((-.36,-.18,.22),(-.42,-.38,.06),{"point":1,"dir":(-.5,-.3,-.7)}),HANG[1]]); schaumig(m,7,4); [limb(None,a_,b_,r_+.004*sin(t*20),r_*1.1,mat("badew",1,.2),n=7) for a_,b_,r_ in(((-.10,.12,.33),(-.07,-.10,.27),.030),((-.07,-.10,.27),(-.05,-.22,.02),.034))]; lathe(None,[(.50,.004),(.52+.02*sin(t*4),.012)],mat("badew",1,.15),1.3,.7,n=18,loc=(-.05,-.15,0)); tropf(18,-.05,-.18,.08,.5,-.5,1.2,bo=.02); cam((.10,-2.65,1.30),(.10,.2,.95),50)
    if s=="unten": wanne(0); nass(); cam((.05,-2.75+.1*p,1.45),(.05,.4,1.02),52)
    if s=="loch":   # von ganz unten durch alle Loecher nach oben
        [kante(q) for q in range(1,3)]; zu(0); m=figur("helga",(0,0,0),0,[((-.38,-.10,.30),(-.44,-.30,.20),{"dir":(-.5,-.6,0)}),((.38,-.10,.30),(.44,-.30,.20),{"dir":(.5,-.6,0)})],jaw=j("H",.034),blink=0,hrot=(-.05,.04*tk,0)); m[0].rotation_euler=(pi/2,0,0); m[0].location=(-.28,1.62,Z(2)+.30); n=figur("nachbar",(0,0,0),0,HANG,blink=0,hrot=(-.05,0,.1)); n[0].rotation_euler=(pi/2,0,0); n[0].location=(.36,1.66,Z(2)+.42)
        cam((0,.36,1.35),(0,.36,5),36); SC.camera.rotation_euler=(pi,0,0)
    # ---------- Buero ----------
    if s in("marlies","krauseb"):
        X=20; arm=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})]; kl=s=="krauseb"
        m=figur("marlies",(X+.24,.30),-.05 if not kl else .2,arm,hrot=(.03,.04*tk,.06*sin(t*1.9)+.18),jaw=j("M",.028),blink=max(bl(2),.3 if g==1 else 0),anger=.35,lean=-.06); box(m[1],(.17-.10*(V>0),-.46,.47+.13*(V>0)),(.33,.012,.37),mat("rechnungW"),(-.12,0,.05))
        n=figur("krause",(X-.42,.42),.25 if not kl else .05,[((-.34,-.10,.20),(-.20,-.26,.02),{"dir":(.5,-.2,0)}),((.34,-.12,.22),(.10,-.30,.16),{"dir":(-.5,-.2,.1)})],jaw=j("K",.030),blink=bl(3),hrot=(.05,.03*tk,-.25 if not kl else -.1)); haube(n); lathe(n[1],[(.275,-.30),(.27,.0),(.262,.10)],mat("weiss"),1.02,.86,n=14); ente(n[1],(.02,-.36,.24),.0); tropf(16,X-.42,.30,1.5,.25,-.2,.2,bo=.8,sp=1.1)
        if kl: cam((X-.36,-1.55,1.50),(X-.38,.3,1.42),42)
        elif V: cam((X+.14,-1.25+.08*p,1.98),(X+.33,-.1,1.30),36)
        else: cam((X+.0,-2.65+.12*p,1.46),(X+.0,.2,1.32),46)
    if s=="ende":   # ganzes Haus, vier Loecher, unten die Wanne
        [kante(q) for q in range(1,5)]; wanne(0); m=willi((-1.2,.3,0),.2,hrot=(-.3,0,0)); dragan((1.0,1.2,0)); can((1.35,.3,0),-.2,ham=0,hrot=(-.3,0,0)); arzt(Z(1)); bett(Z(2),k.get('B',0)); schmitz(Z(3)); f=ez(u/1.1); cam((1.2*(1-f)+1.6*f,-6-15.5*f,1.8+4.4*f),(0,.4,1.2+5.1*f),44)
    if wk: R=random.Random(i); o=SC.camera; o.location=o.location+Vector((R.uniform(-wk,wk),0,R.uniform(-wk,wk)))
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
