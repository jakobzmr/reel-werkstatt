# szenen_f2.py timing.json ORDNER still t.. | seg i n : "Der Dom ist fertig". Figuren aus folge1, Kulissen: Dom innen (0), Dom aussen (30), Buero (20)
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); buero_q=q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")]; exec(buero_q)
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["domschweizer"]=dict(w=.205,sl="robe",pt="robe",hd="handS",hw=.225,d=.76,sc=1.05); STY["mess"]=dict(w=.17,sl="weiss",pt="red",hd="hautP",d=.76,mask="g_biene",sc=.84)
SX,SY=.62,.95   # Pfeiler mit dem Wasserhahn
def spitzbogen(x0,x1,y,z,r,m):   # Rippe als Spitzbogen aus geraden Stuecken
    w=x1-x0; L=[(x0+w*(1-cos(a)),z+w*sin(a)) for a in [i*pi/3/5 for i in range(6)]]; R_=[(x0+x1-a,b) for a,b in L[::-1]]; P=L+R_[1:]
    for a,b in zip(P,P[1:]): limb(None,(a[0],y,a[1]),(b[0],y,b[1]),r,r,m,n=6)
def innen():
    s=mat("dom_wand"); box(None,(0,4,-.05),(9,16,.1),mat("dom_boden"),us=2.2); box(None,(0,10.6,4),(9,.2,8.4),s,us=2.2); st=mat("steinH"); sd=mat("steinD")
    for x in(-4.2,4.2): box(None,(x,4,4),(.2,14,8.4),s,us=2.2)
    box(None,(0,4,7.3),(9,14,.1),sd)
    for y in(2.9,5.2,7.5,9.8):
        for x in(-1.75,1.75):
            lathe(None,[(.36,0),(.36,.35),(.25,.45),(.25,3.3),(.36,3.5),(.36,3.65)],st,n=8,loc=(x,y,0)); [limb(None,(x+a,y-.2,.4),(x+a,y-.2,3.4),.05,.05,sd,n=6) for a in(-.16,.16)]
        spitzbogen(-1.75,1.75,y,3.6,.13,st)
    for y in range(4): [box(None,(x*1.25*1.0,3.6+y*1.55,.30),(1.25,.10,.55),mat("holzD")) or box(None,(x*1.25,3.45+y*1.55,.36),(1.25,.34,.06),mat("holz")) for x in(-.86,.86)]
    x,y=SX,SY; lathe(None,[(.40,0),(.40,.28),(.30,.38),(.30,3.4),(.42,3.7)],mat("dom_wand"),n=8,loc=(x,y,0)); limb(None,(x,y-.33,.0),(x,y-.33,1.10),.022,.022,mat("kupfer")); [box(None,(x,y-.31,z),(.11,.05,.03),mat("grauD")) for z in(.45,.85)]
    box(None,(x-.06,y-.31,1.86),(.30,.03,.30),mat("s_rauch"))
def aussen():
    X=30; a=mat("dom_aussen"); st=mat("steinH"); sd=mat("steinD"); box(None,(X,4,-.05),(24,18,.1),mat("estrich"),us=1.8); box(None,(X,7.5,3.1),(5.2,1.2,6.2),a,us=2.4)
    lathe(None,[(1.5,0),(.02,2.4)],a,1,.45,n=4,loc=(X,7.2,6.0),rot=(0,0,pi/4)) if 0 else None
    for i in range(7): w=2.2*(1-i/7); box(None,(X,7.0,6.2+i*.32),(w,.5,.32),a,us=2.4)
    box(None,(X,6.86,4.6),(1.5,.06,2.7),mat("fen_b",1,.25))
    box(None,(X,6.85,1.25),(1.5,.08,2.5),mat("holzD")); box(None,(X,6.80,1.25),(.05,.1,2.5),mat("dark")); [limb(None,(X+q*.82,6.8,0),(X+q*.82,6.8,2.4),.10,.10,st) for q in(-1,1)]; spitzbogen(X-.82,X+.82,6.8,2.4,.10,st)
    for q in(-1,1):
        T=X+q*2.75; box(None,(T,7.2,3.6),(1.9,1.9,7.2),a,us=2.4)
        for h in(1.2,3.6): box(None,(T,6.22,h+.9),(.62,.05,1.8),mat("fen_b",1,.2))
        [limb(None,(T+k*.95,6.25,0),(T+k*.95,6.25,7.4),.13,.10,st) for k in(-1,1)]; [lathe(None,[(.16,0),(.13,.2),(.01,1.2)],st,n=4,loc=(T+k*.95,6.25,7.4)) for k in(-1,1)]
        lathe(None,[(.98,0),(.90,.3),(.02,5.2)],a,n=8,loc=(T,7.2,7.2)); lathe(None,[(.02,-.1),(.16,.05),(.02,.3)],st,n=6,loc=(T,7.2,12.4)); [lathe(None,[(.10,0),(.01,.35)],st,n=4,loc=(T+cos(k)*(.92-z*.17),7.2-abs(sin(k))*(.92-z*.17),7.5+z)) for z in(.2,1.3,2.4,3.4) for k in(.4,1.57,2.74)]
    for x in(1.9,2.75,3.6): limb(None,(X+x,5.9,0),(X+x,5.9,5.6),.03,.03,mat("steel"),n=6)   # Geruest am rechten Turm
    for z in(1.5,2.9,4.3,5.6): box(None,(X+2.75,5.95,z),(2.1,.45,.05),mat("eiche")); limb(None,(X+1.7,5.75,z+.45),(X+3.8,5.75,z+.45),.022,.022,mat("steel"),n=6)
    box(None,(X-1.02,2.2,.92),(.95,.04,.60),mat("s_bau")); [limb(None,(X-1.02+q*.32,2.24,0),(X-1.02+q*.32,2.24,.7),.03,.03,mat("eiche")) for q in(-1,1)]
innen(); aussen(); buero(); welt(.5); LI=[]
def li(*a): o=al(*a); LI.append((o,o.data.energy,tuple(o.data.color))); return o
li((-.9,-2.3,2.6),58,1.0,(1,.90,.76),(0,.2,1.2)); li((1.3,-1.6,2.6),24,.8,(.80,.88,1),(.2,.3,1.1)); li((0,2.0,3.4),60,1.5,(1,.84,.62),(0,5,0)); li((0,6.2,3.4),90,1.5,(.80,.88,1),(0,8,0))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); li((26,-4,9),1500,3,(1,.95,.86),(30,6,3.4)); li((29,-1.5,3.2),60,1,(1,.96,.9),(30,.6,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes); BG=SC.world.node_tree.nodes["Background"]
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m,fz):   # Zigarette, wird nie angezuendet
    h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15,0,.15); stange(c)
    if fz: l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel"))
def wasserspeier(loc,rot,s=1):
    e=empty(None,loc); e.rotation_euler=rot; e.scale=(s,)*3; m=mat("steinD"); h=mat("steinH"); lathe(e,[(.10,0),(.19,.10),(.17,.28),(.11,.42)],m,n=8); lathe(e,[(.05,-.13),(.13,-.06),(.14,.04),(.07,.13)],h,n=8,loc=(0,-.10,.50)); lathe(e,[(.09,0),(.07,.15)],h,n=8,loc=(0,-.18,.46),rot=(pi/2,0,0)); box(e,(0,-.30,.44),(.10,.07,.02),mat("dark"))
    for q in(-1,1): limb(e,(q*.08,-.08,.60),(q*.15,-.02,.76),.035,.008,m,n=6); lathe(e,[(.026,-.01),(.026,.01)],mat("yel"),n=7,loc=(q*.06,-.225,.555),rot=(pi/2,0,0)); limb(e,(q*.14,.02,.30),(q*.42,.10,.58),.05,.02,m,n=6); limb(e,(q*.42,.10,.58),(q*.50,.08,.20),.03,.01,m,n=6); box(e,(q*.30,.09,.38),(.26,.03,.24),m,(0,q*-.5,0)); limb(e,(q*.10,-.08,.08),(q*.15,-.22,.0),.06,.045,m,n=6)
    return e
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; rot=k.get("rot") or (s=="himmel" and not k.get("blau"))
    zi=(lambda f:f*sin(t*31)+f*.6*sin(t*47)) if rot else (lambda f:0)   # Beben
    fl=1.7 if rot and i%17 in(2,4) else 1   # Blitz
    BG.inputs[0].default_value=(1,.30,.20,1) if rot else (.82,.86,1,1); BG.inputs[1].default_value=.42*fl if rot else .5
    for o,en,co in LI: o.data.energy=en*(.95*fl if rot else 1); o.data.color=(1,.34,.20) if rot else co
    f="fen_r" if rot else "fen_b"; [box(None,(x,10.48,3.7),(1.25,.04,4.6 if x==0 else 3.7),mat(f,1,1.5*fl if rot else 1.1)) for x in(-1.35,0,1.35)]
    box(None,(30,24,16),(70,.1,60),mat("him_r" if rot else "him_b",1,1.0*fl))
    if rot:   # Staub und Broeckchen rieseln
        R=random.Random(9)
        for n in range(16): x,y,v0=R.uniform(-1,1),R.uniform(-.2,2.5),R.random(); z=3.2-((t*1.6+v0*3.2)%3.2); box(None,(x,y,z),(.02,.02,.03),mat("steinD"),(t*3+n,n,0))
    STAB=dict(arm=((.36,-.12,.26),(.33,-.32,.34),{"dir":(0,-.2,1)}))
    def schweizer(loc,rz=0,arms=None,stab=1,**kw):
        kw.setdefault("jaw",j("O",.030)); kw.setdefault("blink",bl(2)); kw.setdefault("hrot",(-.04,.03*tk,.04*sin(t*1.6)))
        L=((-.33,-.10,.22),(-.16,-.28,.24),{"dir":(.5,-.2,.4)}); r=figur("domschweizer",loc,rz,arms or [L,STAB["arm"]],**kw); lathe(r[0],[(.30,.02),(.27,.45),(.245,.95)],mat("robe"),1,.85,n=12); lathe(r[0],[(.305,.02),(.302,.07)],mat("gold"),1,.86,n=12)
        h=r[2]; T=h["top"]; w=h["w"]; lathe(h,[(w*.98,0),(w*1.02,.028)],mat("gold"),1,1.12,n=14,loc=(0,.085,T*.60),rot=(-.12,0,0)); lathe(h,[(w*1.0,.026),(w*1.24,.065),(w*1.16,.10),(w*.5,.125)],mat("robe"),1,1.12,n=14,loc=(0,.085,T*.60),rot=(-.12,0,0))   # Barett
        for q in(-1,1): lathe(h,[(.012,-.055),(.026,0),(.018,.05)],mat("weiss"),1,2.2,n=7,loc=(q*w*.90,.085,T*.38))
        if stab and not arms: limb(r[1],(.33,-.36,-.84),(.33,-.36,.92),.017,.017,mat("holzD")); lathe(r[1],[(.01,0),(.045,.05),(.045,.09),(.01,.15)],mat("gold"),n=8,loc=(.33,-.36,.92))
        return r
    ANG=[((-.40,-.12,.34),(-.40,-.28,.62+.03*tk),{"dir":(-.2,-.2,1)}),((.40,-.12,.34),(.40,-.28,.62-.03*tk),{"dir":(.2,-.2,1)})]
    def willi(loc,rz,g=0,**kw):
        z=.03*tk; ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]
        if g==1: ar[1]=((.39,-.18,.36+z),(.31,-.38,.56+z*2),{"point":1,"dir":(.75,-.35,.12)})
        if g==2: ar=[((-.42,-.10,.26),(-.42,-.30,.40+z),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-z),{"dir":(.4,-.5,.7)})]
        kw.setdefault("jaw",j("W")); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,ar,**kw)
    def tap(tr=0,letzt=0,gr=0):   # Hahn am Pfeiler, Tropfen faellt
        h=hahn(None,(SX,SY-.38,1.12),(0,0,-pi/2+zi(.02)),1.0); 
        if tr:
            q=min(1,u/.52); z0=.985
            if u<.52: lathe(None,[(.002,.030),(.010+.006*q,0),(.004,-.014)],mat("nass",1,.5),n=8,loc=(SX,SY-.51,z0-.03*q))
            else:
                z=z0-.03-(u-.52)**2*4.9*1.6
                if z>.05: lathe(None,[(.002,.045),(.016,0),(.006,-.018)],mat("nass",1,.5),n=8,loc=(SX,SY-.51,z))
        lathe(None,[(.10,0),(.13,.22),(.135,.23)],mat("grauD"),n=12,loc=(SX,SY-.51,0)); return h
    def bohrer(b,l,r): d=empty(b,l); d.rotation_euler=r; box(d,(0,.0,0),(.075,.22,.085),mat("rotkiste")); box(d,(0,.07,-.10),(.055,.06,.15),mat("dark")); lathe(d,[(.026,0),(.014,.05)],mat("grauD"),n=8,loc=(0,-.11,0),rot=(pi/2,0,0)); limb(d,(0,-.15,0),(0,-.36,0),.008,.006,mat("steel"),n=6); return d
    X=20; cz=zi(.012)
    if s=="marlies":
        g=k.get("g",0); y=k.get("yell"); arm=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.32,-.12,.24),(.20,-.34,.10),{})]
        if g: arm[1]=((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})
        if g==3: arm[1]=((.30,-.16,.28),(.05,-.30,.36),{"dir":(-.2,-.1,1)})
        m=figur("marlies",(X-.02,.30),.05 if not y else .30,arm,hrot=(.03-.06*(1 if y else 0)+(.10 if g==3 else 0),.04*tk,.06*sin(t*1.9)),jaw=j("M",.034 if y else .024),blink=.8 if g==3 else bl(2),anger=.4,lean=-.06); h=empty(m[1],(-.150,-.11,.80)); h.rotation_euler=(.1,.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.24),R); box(h,(.02,-.01,.115),(.075,.075,.06),R); box(h,(.032,-.03,-.115),(.09,.085,.06),R)
        if g==2: box(m[1],(.19,-.46,.47),(.27,.012,.34),mat("termineD" if any(l[3][:6]=="Nächst" for l in TJ["lines"]) else "rechnungD"),(-.12,0,.05))
        if y: cam((X+.10,-1.75+.10*p,1.40),(X-.02,.2,1.42),36)
        elif g: cam((X+.05,-1.75,1.42),(X+.02,.1,1.33),37)
        else: cam((X+.22,-2.35+.15*p,1.42),(X+.02,.1,1.32),41)
    if s=="dom_tel":
        schweizer((-.10,.10),.10,[((-.36,-.10,.38),(-.215,-.13,.64),{"dir":(.12,0,1)}),((.33,-.10,.22),(.16,-.28,.24),{"dir":(-.5,-.2,.4)})]); B=bpy.data.objects; m1=empty(None,(-.10,.10,.86*1.05),.10); m1.scale=(1.05,)*3; h=empty(m1,(-.165,-.12,.79)); h.rotation_euler=(.1,.16,0); [box(h,q,z,mat("dark")) for q,z in(((0,0,0),(.045,.055,.24)),((.02,-.01,.115),(.075,.075,.06)),((.032,-.03,-.115),(.09,.085,.06)))]; cam((.05,-1.75+.1*p,1.58),(-.06,.1,1.60),41)
    if s=="aussen":
        X=30; figur("willi",(X-.42,.6),pi-.15,HANG); figur("can",(X+.12,.75),pi+.1,HANG); figur("dragan",(X+.60,.6),pi+.2,HANG); cam((X-.1,-4.4+.35*p,1.30),(X,4.0,3.95),62)
    if s=="titel":   # Titelbild: vor dem Dom, Himmel rot
        X=30; willi((X-.02,-.10,0),0,jaw=.034,anger=0,blink=0,g=0) if 0 else figur("willi",(X-.02,-.10),0,KOPF_D,jaw=.034,blink=0,hrot=(0,0,.05)); schweizer((X-.56,.70),.2,ANG,jaw=.036,blink=0,stab=0); figur("can",(X+.60,.55),-.15,HANG,blink=0,jaw=.014,hrot=(0,0,-.1)); figur("dragan",(X+.98,1.25),-.2,HANG,blink=.35); cam((X,-3.0,1.50),(X,.1,1.72),52)
    if s=="himmel":
        X=30; w=zi(.05); cam((X+w,-4.2+.5*p,1.2+w),(X+w*.5,5,5.4),62)
        if rot:
            R=random.Random(3)
            for n in range(9): x=X-4+((n*1.7+t*(1.6+R.random()))%8); z=5+R.uniform(0,5); [box(None,(x+q*.16,5.2,z+.05*sin(t*22+n)),(.32,.03,.07),mat("dark"),(0,q*(-.5*sin(t*22+n)),0)) for q in(-1,1)]
        else: figur("willi",(X-.30,.2),pi-.1,HANG); schweizer((X+.40,.2),pi+.1,ANG)
    if s=="schweizer":
        z=k.get("zeig"); ar=None
        if z: ar=[((-.33,-.10,.22),(-.16,-.28,.24),{"dir":(.5,-.2,.4)}),((.40,-.10,.40),(.60,-.10,.56),{"point":1,"dir":(1,.1,.05)})]
        if k.get("wut"): ar=[((-.33,-.10,.22),(-.30,-.28,.12),{}),((.38,-.16,.38),(.26,-.36,.58+.03*tk),{"dir":(0,-.2,1)})]
        if k.get("panik"): ar=KOPF_D
        w=k.get("panik"); schweizer((-.12+zi(.01),.10),.12 if z else .02,ar,anger=.9 if k.get("wut") else .2,blink=0 if w else bl(2),jaw=j("O",.040 if w or k.get("wut") else .028)); tap(); cam((-.02+cz,(-1.6 if w else -1.95)+.08*p,1.60+cz),(-.08,.1,1.63),41)
    if s=="willi":
        willi((-.12+zi(.012),.10,0),-.02,g=k.get("g",0),anger=k.get("an",.35)); tap(); r=figur("can",(-.62,1.35),.3,HANG,hrot=(.02,0,-.1),blink=bl(5)); cam((-.02+cz,-1.8,1.50+cz),(-.03,.1,1.48),43)
    if s=="stolz":
        w=willi((-.24,.12,0),.25,g=0,anger=0,blink=max(bl(0),.25),hrot=(.03,.03*tk,.25)); figur("can",(.40,.18),-.15,HANG,hrot=(.03,0,-.10),blink=bl(5),jaw=0); limb(w[1],(.25,0,.47),(.42,-.10,.44),.08,.06,mat("gruen")); wasserspeier((-.55,-.55,0),(0,1.35,.5),.8); cam((.06,-2.6+.2*p,1.44),(.06,.1,1.30),43)
    if s=="dragan":
        z=.03*tk; ar=[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})]; L=k.get("lach"); hb=.03*abs(sin(t*17)) if L and wh else 0
        figur("dragan",(-.10+zi(.01),.12),.02,ar,hrot=(-.22 if L else .04,0,.05*sin(t*1.7)),jaw=j("D",.040 if L else .020),blink=1 if L and wh else max(bl(6),.35),bob=hb,lean=-.08 if L else 0); tap(); figur("willi",(-.72,1.5),.2,HANG,blink=bl(0)); cam((-.02+cz,-1.5,1.50+cz),(-.06,.1,1.48),41)
    if s=="starren":   # alle starren auf den Hahn
        willi((-.62,.35,0),.75,hrot=(.08,0,.3),blink=0); figur("dragan",(-.10,1.05),.35,HANG,hrot=(.05,0,.2),blink=0); schweizer((-.20,.05),.9,stab=0,arms=[((-.33,-.10,.22),(-.16,-.28,.24),{"dir":(.5,-.2,.4)}),((.33,-.10,.22),(.16,-.28,.26),{"dir":(-.5,-.2,.4)})],hrot=(.06,0,.25),blink=0) if 0 else figur("can",(.14,.55),.7,HANG,hrot=(.05,0,.3),blink=0); tap(); cam((.05,-2.9+.25*p,1.45),(-.05,.4,1.25),45)
    if s=="hahn":
        tap(k.get("tropf",0),k.get("letzt",0)); cam((SX-.80,-.62+.08*p,1.14),(SX-.02,SY-.45,.86),40)
    if s=="rohr":
        figur("willi",(.10,.42),.55,[((-.36,-.08,.22),(-.31,-.27,.10),{}),((.36,-.14,.30),(.28,-.24,.46),{"dir":(-.1,-.2,1)})],hrot=(.02,.30,.10),jaw=j("W"),blink=1,lean=.03); figur("can",(-.46,.10),-.30,HANG,hrot=(.03,0,.35),blink=bl(5)); schweizer((-.35,1.35),.3); tap(); cam((.02,-2.2+.15*p,1.45),(.08,.4,1.34),44)
    if s=="can":
        ar=[((-.33,-.14,.26),(-.34,-.32,.46+.03*tk),{"dir":(-.3,-.3,1)}),((.33,-.14,.26),(.34,-.32,.46-.03*tk),{"dir":(.3,-.3,1)})]
        if k.get("bohr"): ar=[HANG[0],((.31,-.16,.26),(.14,-.36,.34),{"dir":(-.2,-.5,.6)})]
        if not k.get("bohr") and not k.get("trum"): ar=HANG
        r=figur("can",(-.06+zi(.01),.12),.0,ar,hrot=(-.02,.04*tk,.05),jaw=j("C",.03),blink=bl(5)); tap()
        if k.get("bohr"): bohrer(r[1],(.14,-.43,.45),(.5,0,-.7))
        if k.get("trum"): wasserspeier((-.50,-.10,.0),(0,1.3,.6),.9)
        cam((-.02+cz,-1.5,1.46+cz),(-.04,.1,1.40),42)
    if s=="rauche":
        fz=k.get("feuer",0); ar=[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)}) if fz else ((.37,-.08,.22),(.32,-.27,.10),{})]
        m=figur("willi",(-.10,.10),0,ar,hrot=(.0,.03*tk,.05*sin(t*1.5)),jaw=j("W"),blink=.35); zigi(m,fz); tap(); schweizer((-.58,1.3),.25,blink=0); cam((-.02,-1.6+.1*p,1.50),(-.06,.1,1.50),41)
    if s=="mess":   # Messdiener schwenkt das Weihrauchfass
        w=.75*sin(t*4.2); m=figur("mess",(-.05,.15),0,[((-.28,-.12,.24),(-.06,-.34,.34),{}),((.28,-.14,.30),(.06,-.38,.44),{"dir":(-.2,-.2,1)})],hrot=(0,0,w*.25)); lathe(m[2],[(.128,.0),(.130,.06),(.10,.14),(.03,.17)],mat("blond"),n=12,loc=(0,.025,0)); lathe(m[0],[(.27,.03),(.24,.45),(.20,.95)],mat("red"),1,.85,n=12); lathe(m[1],[(.25,-.32),(.21,.05)],mat("weiss"),1,.86,n=12)
        o=Vector((.05,-.42,.44)); d=Vector((sin(w)*.52,-.03,-cos(w)*.52)); z=o+d; [limb(m[1],o+Vector((q*.01,0,0)),z+Vector((q*.05,0,.08)),.004,.004,mat("gold"),n=5) for q in(-1,0,1)]; lathe(m[1],[(.03,-.09),(.075,-.04),(.080,.0),(.06,.05),(.02,.10)],mat("gold"),n=10,loc=z)
        R=random.Random(2)
        for n in range(42):   # Weihrauch: kleine Schwaden, die aus dem Fass aufsteigen und zerfasern
            f0=R.random(); a0=R.uniform(-1,1); v=(f0+t*.45)%1; g=.75*sin((t-v*1.1)*4.2); q=.012+.045*v*(1-v*.5); lathe(None,[(q*.4,-q*.8),(q,0),(q*.4,q*.8)],mat("rauch",1,.3),1.5,1,n=7,loc=(-.02+.45*sin(g)*(1-v*.4)+a0*(.03+.22*v),-.30+a0*.1*v,.90+v*1.05+.1*a0)); tap(); cam((.0,-2.3,1.34),(-.02,.1,1.20),43)
    if s=="schraub":
        q=.05*sin(t*14) if k.get("dreh") else 0; r=figur("can",(.02,.18),.62 if not k.get("dreh") else .85,[HANG[0],((.33,-.18,.26),(.20,-.42,.28+q),{"dir":(.3,-.6,.2)})],hrot=(.10 if k.get("dreh") else -.03,0,.1 if k.get("dreh") else -.45),jaw=j("C",.03),blink=bl(5)); tap(); g=empty(None,(SX-.08,SY-.42,1.12)); g.rotation_euler=(0,.15+q*6,0); box(g,(-.14,0,0),(.32,.02,.035),mat("grauD")); box(g,(.03,0,0),(.07,.03,.08),mat("grauD")); figur("willi",(-.62,.95),.3,HANG,blink=bl(0)); cam((.10,-1.85,1.40),(.16,.2,1.28),43)
    if s=="ziehen":
        ru=k.get("ruhe"); q=0 if ru else .035*sin(t*19); tap(); figur("dragan",(.10+zi(.01),.02+q),.45 if not ru else .05,[((-.30,-.16,.26),(.02,-.40,.30),{"dir":(.2,-.7,.1)}),((.30,-.16,.26),(.14,-.42,.30),{"dir":(0,-.7,.1)})] if not ru else [((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),((.30,-.10,.22),(.12,-.28,.28),{"dir":(-.5,-.2,.4)})],lean=-.10 if not ru else 0,hrot=(-.04 if not ru else .16,0,-.15 if not ru else 0),jaw=j("D",.024),anger=.8 if not ru else 0,blink=max(bl(6),.3)) if ru else figur("dragan",(.12+zi(.01),.10+q),1.0,[((-.28,-.18,.26),(.02,-.44,.28),{"dir":(.2,-.7,.1)}),((.28,-.18,.26),(.08,-.46,.28),{"dir":(0,-.7,.1)})],lean=-.10,hrot=(-.04,0,-.65),jaw=j("D",.024),anger=.8,blink=max(bl(6),.2))
        if not ru: limb(None,(.42,.30+q*.3,1.13),(SX+.0,SY-.42,1.12),.022,.03,mat("rotkiste"),n=6)
        cam((.12+cz,-1.95,1.45+cz),(.22,.1,1.33),43)
    if s=="lehn":   # Can lehnt sich cool an den Pfeiler
        q=ez(p/.5); tap(); figur("can",(.02+.10*q,.52),.25,[((-.26,-.12,.22),(-.05,-.24,.26),{"dir":(.5,-.1,.2)}),((.26,-.12,.22),(.05,-.26,.22),{"dir":(-.5,-.1,.2)})],hrot=(-.05,.10*q,-.1),blink=bl(5)).__getitem__(0).rotation_euler.__setitem__(1,.13*q); wasserspeier((SX-.02,SY-.42,2.02),(0,.15*q,0),.72); cam((.12+cz,-2.5,1.55+cz),(.22,.4,1.50),48)
    if s=="bohren":
        tap(); r=figur("can",(.06+zi(.02),.30),.62,[HANG[0],((.33,-.18,.32),(.16,-.36,.42),{"dir":(0,-.8,.1)})],hrot=(.02,0,.1),anger=.6,jaw=.012,blink=0); bohrer(r[1],(.14,-.42,.46),(0,0,0)); wasserspeier((SX-.02,SY-.42,2.02),(0,zi(.06),0),.72); cam((.12+cz*2,-2.4,1.55+cz*2),(.22,.4,1.50),48)
    if s=="speier":   # Wasserspeier faellt vom Pfeiler
        q=min(1,u/.42); z=2.02*(1-q*q)+.12*q*q; tap(); wasserspeier((SX-.55*q,SY-.42-.75*q,z),(0,1.3*q,.4*q),.72); figur("can",(-.42,.62),.6,HANG if u<.42 else MUSS_,hrot=(0,0,.2),blink=0,jaw=0 if u<.42 else .02)
        if u>.42:
            R=random.Random(4); v=u-.42
            for n in range(26): an=R.uniform(0,6.28); w=R.uniform(.5,1.5); h=max(.02,.1+R.uniform(1,3)*v-4.9*v*v); box(None,(SX-.55+cos(an)*w*v,SY-1.17+sin(an)*w*v,h),(R.uniform(.03,.10),)*3,mat("steinH"),(n,n*2,v*5))
            for n in range(9): r0=.10+v*.35; lathe(None,[(r0*.4,-r0*.7),(r0,0),(r0*.4,r0*.7)],mat("rauch"),n=7,loc=(SX-.55+cos(n*.7)*v*1.2,SY-.95+sin(n*.7)*v*.6,.10+v*.2))
        cam((.02+cz*(1 if u<.42 else 3),-2.6,1.40+cz*2),(.12,.4,1.12),50)
    if s=="umarm":
        figur("can",(.12,.30),.05,HANG,hrot=(-.05,.12,.05),blink=0,jaw=.008); q=.02*sin(t*9); schweizer((-.20,.16),.55,[((-.36,-.18,.30),(-.02,-.42,.36),{"dir":(.8,-.1,.1)}),((.34,-.16,.34),(.36,-.44,.40),{"dir":(.2,-.8,.1)})],stab=0,hrot=(-.05,.20+q,.15),blink=1,jaw=j("O",.036)); tap(); wasserspeier((-.62,-.30,0),(0,1.35,.5),.7); cam((-.02,-1.75+.15*p,1.50),(-.02,.1,1.47),42)
KOPF_D=[((-.38,-.14,.52),(-.185,-.10,.74),{"dir":(.25,0,1)}),((.38,-.14,.52),(.185,-.10,.74),{"dir":(-.25,0,1)})]; MUSS_=[((-.36,-.14,.34),(-.30,-.30,.56),{"dir":(-.2,-.3,1)}),((.36,-.14,.34),(.30,-.30,.56),{"dir":(.2,-.3,1)})]
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
