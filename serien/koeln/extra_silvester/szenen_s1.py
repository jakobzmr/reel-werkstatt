# szenen_s1.py timing.json ORDNER still t.. | seg i n : "Silvester 1999". Buero 1999/2000 bei x=20 (buero() aus folge1), dasselbe Buero im Jahr 1900 bei x=40
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); exec(q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")])
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
for k in("willi","marlies","dragan"): STY[k+"R"]=dict(STY[k])
STY["willi00"]=dict(STY["willi"],sl="frack",pt="zylinder"); STY["dragan00"]=dict(STY["dragan"],sl="leinen",pt="tweed"); STY["marlies00"]=dict(STY["marlies"],sl="bluse",pt="rock00"); STY["frau_schmitz00"]=dict(STY["frau_schmitz"],sl="lila00",pt="rock00")
def girlande(X): [box(None,(X-1.55+i*.24,.62,2.52-.16*abs(sin(pi*i/4.3))),(.13,.008,.16),mat(("konf1","konf3","konf2","konf4")[i%4]),(0,0,0)) for i in range(14)]; [lathe(None,[(.03,-.10),(.10,0),(.09,.07),(.02,.12)],mat(m),n=10,loc=(x,.70,z)) for x,z,m in((X-1.25,2.05,"konf1"),(X-1.42,1.86,"konf3"),(X+1.55,2.10,"konf2"),(X+1.38,2.28,"konf4"))]
def alt():   # Buero im Jahr 1900
    X=40; box(None,(X,0,-.05),(5,6,.1),mat("diele"),us=1.5); box(None,(X,.95,1.3),(5,.1,2.8),mat("tapete00"),us=1.1); [box(None,(X+q*1.9,0,1.3),(.1,6,2.8),mat("tapete00"),us=1.1) for q in(-1,1)]; box(None,(X,0,2.7),(5,6,.1),mat("holzD")); box(None,(X,.88,.45),(4,.04,.9),mat("holzD"),us=.8); box(None,(X,.86,.92),(4,.06,.05),mat("eiche"))
    box(None,(X-.72,.88,1.78),(.62,.04,.72),mat("holzD")); box(None,(X-.72,.855,1.78),(.52,.02,.62),mat("nacht",1,.6)); box(None,(X-.72,.84,1.78),(.03,.02,.62),mat("holzD")); box(None,(X-.72,.84,1.78),(.52,.02,.03),mat("holzD"))
    box(None,(X+.05,.88,2.20),(.90,.03,.46),mat("schild00")); box(None,(X+.80,.88,1.74),(.38,.02,.38),mat("kal1900"))
    limb(None,(X+.40,.90,1.62),(X+.40,.72,1.62),.016,.016,mat("messing")); limb(None,(X+.40,.72,1.60),(X+.40,.72,1.70),.03,.02,mat("messing")); lathe(None,[(.035,0),(.075,.05),(.07,.12),(.04,.17)],mat("gaslicht",1,1.3),n=12,loc=(X+.40,.72,1.70))
    box(None,(X,-.18,.37),(1.6,.62,.74),mat("holzD"),us=.8); box(None,(X,-.2,.765),(1.72,.76,.05),mat("holz"),us=.7); box(None,(X-1.40,.65,.75),(.6,.5,1.5),mat("holzD"),us=.8); lathe(None,[(.12,0),(.14,.12),(.13,.24)],mat("steel"),n=12,loc=(X-1.40,.55,1.5))
    e=empty(None,(X+.46,-.12,.79)); e.scale=(1.15,)*3; b=mat("schwarz"); box(e,(0,0,.05),(.32,.30,.10),b); box(e,(0,.05,.14),(.28,.16,.10),b); limb(e,(-.20,.08,.22),(.20,.08,.22),.028,.028,mat("dark")); box(e,(0,.10,.31),(.22,.006,.20),mat("papier"),(-.15,0,0)); [lathe(e,[(.012,0),(.012,.012)],mat("weiss"),n=7,loc=(-.12+.04*i+.01*r_,-.06-.035*r_,.105-.012*r_)) for r_ in range(3) for i in range(7)]; box(e,(0,-.155,.07),(.18,.01,.03),mat("messing"))
    lathe(None,[(.05,0),(.055,.05),(.02,.08)],mat("schwarz"),n=9,loc=(X-.55,-.30,.79)); limb(None,(X-.55,-.30,.85),(X-.47,-.27,1.08),.004,.016,mat("federn")); box(None,(X-.15,-.36,.797),(.24,.32,.012),mat("leinen"),(0,0,.15))
buero(); girlande(20); alt(); welt(.45)
box(None,(19.32,.852,1.78),(.54,.012,.54),mat("nacht",1,.7)); box(None,(19.32,.844,1.78),(.03,.01,.56),mat("weiss")); box(None,(19.32,.844,1.78),(.56,.01,.03),mat("weiss"))
al((19.2,-2.2,2.4),62,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),28,.8,(.88,.93,1),(20,.1,1.2)); al((39.2,-2.2,2.3),58,1.0,(1,.82,.58),(40,.1,1.2)); al((41.3,-1.2,2.3),26,.7,(1,.76,.46),(40,.2,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m,h_=0): h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045+.01*h_,v.z-.012-.02*h_)); c.rotation_euler=(pi/2+.15-1.1*h_,0,.15); stange(c)   # wird nie angezuendet
def bart(m,s=1.0):   # Kaiserbart, Spitzen nach oben
    h=m[2]; v=h.data.vertices[0].co; b=mat("bart"); e=empty(h,(0,v.y-.016,v.z+.014)); e.scale=(s,)*3
    for q in(-1,1): limb(e,(q*.004,0,.0),(q*.052,.006,-.006),.018,.017,b,n=8); limb(e,(q*.048,.006,-.007),(q*.098,.022,.022),.017,.012,b,n=8); limb(e,(q*.095,.021,.020),(q*.122,.030,.082),.012,.003,b,n=8)
def deckel(m,art):   # Kopfbedeckung
    e=empty(m[2],(0,.05,0)); T_=m[2]["top"]
    if art=="zyl": e.location.z=T_-.055; e.rotation_euler=(-.06,0,.0); lathe(e,[(.205,.0),(.210,.010),(.205,.018)],mat("zylinder"),1,1.15,n=20); lathe(e,[(.138,.01),(.132,.13),(.142,.27),(.138,.275)],mat("zylinder"),1,1.12,n=18); lathe(e,[(.1405,.02),(.139,.065)],mat("band"),1,1.12,n=18)
    if art=="party": e.location.z=T_-.045; e.rotation_euler=(0,.14,0); [lathe(e,[(.088*(1-i/6)+.002,i*.045),(.088*(1-(i+1)/6)+.002,(i+1)*.045)],mat(("konf1","konf3","konf2")[i%3]),n=12) for i in range(6)]; lathe(e,[(.008,-.022),(.026,0),(.008,.022)],mat("weiss"),n=8,loc=(0,0,.275))
    if art=="muetze": e.location.z=T_-.055; lathe(e,[(.150,.0),(.172,.03),(.15,.07),(.05,.09)],mat("tweed"),1,1.15,n=14); box(e,(0,-.19,.006),(.20,.11,.016),mat("tweed"),(.2,0,0))
    if art=="dame":
        e.location.z=T_-.05; e.rotation_euler=(-.05,.10,0); lathe(e,[(.30,.0),(.31,.012),(.29,.022)],mat("strohhut"),1,1,n=22); lathe(e,[(.135,.01),(.128,.09),(.09,.12)],mat("strohhut"),1,1.05,n=16); lathe(e,[(.139,.02),(.135,.055)],mat("lila00"),1,1.05,n=16)
        for i in range(7): a=-2.6+i*.36; lathe(e,[(.02,-.02),(.05,0),(.02,.03)],mat(("konf1","federn","rosa")[i%3]),n=8,loc=(.15*cos(a),.155*sin(a),.05))
        for i in range(3): limb(e,(.10,.02,.06),(.20+.07*i,.10,.32-.07*i),.012,.040,mat("federn"),n=8)
    if art=="dutt": e.location.z=T_-.02; lathe(e,[(.05,-.02),(.10,.03),(.085,.08),(.03,.11)],mat("orange"),1,1,n=12); lathe(e,[(.012,-.01),(.012,.012)],mat("messing"),n=8,loc=(.09,-.05,.05))
def pferd(x,y,z,rz=0,t=0,kau=0,nick=0,dreh=0,maul=None):   # Firmenwagen von 1900, schaut bei rz=0 zur Kamera
    e=empty(None,(x,y,z),rz); f=mat("pferd"); d=mat("pferdD"); mh=mat("maehne"); b=empty(e,(0,.25,1.02)); b.rotation_euler=(pi/2,0,0); lathe(b,[(.14,-.72),(.27,-.60),(.31,-.20),(.29,.20),(.24,.42),(.10,.56)],f,.92,1,n=14)
    box(e,(0,.25,1.30),(.50,.62,.03),mat("decke_pf")); [box(e,(q*.285,.25,1.12),(.02,.60,.34),mat("decke_pf")) for q in(-1,1)]
    for q in(-1,1):
        for yy in(-.16,.72): limb(e,(q*.15,yy,.92),(q*.16,yy-.02,.48),.095,.055,f); limb(e,(q*.16,yy-.02,.50),(q*.16,yy,.08),.052,.045,d); lathe(e,[(.075,0),(.055,.09)],mat("dark"),n=8,loc=(q*.16,yy,0))
    limb(e,(0,-.20,1.12),(0,-.50,1.66),.20,.13,f,n=12); [box(e,(0,-.10-.055*i,1.42+.085*i),(.05,.13,.12),mh,(.5,0,0)) for i in range(5)]; lathe(e,[(.215,-.02),(.215,.03)],mat("band"),n=14,loc=(0,-.27,1.25),rot=(.5,0,0)); lathe(e,[(.02,-.05),(.05,-.02),(.05,.02),(.02,.03)],mat("messing"),n=9,loc=(0,-.50,1.17))
    h=empty(e,(0,-.52,1.74)); h.rotation_euler=(nick,0,dreh); s=empty(h,(0,0,0)); s.rotation_euler=(2.25,0,0); lathe(s,[(.08,-.14),(.135,-.05),(.130,.08),(.095,.24),(.088,.36),(.075,.42),(.03,.445)],f,.90,1,n=14)
    box(h,(0,-.215,-.045),(.055,.26,.02),mat("blesse"),(.90,0,0)); [lathe(h,[(.010,-.01),(.020,0),(.010,.01)],mat("nuester"),n=8,loc=(q*.045,-.385,-.215),rot=(pi/2,0,0)) for q in(-1,1)]
    k=.02+.035*abs(sin(t*8)) if kau else .008; u=empty(h,(.018*sin(t*8)*kau,-.20,-.245-k)); lathe(u,[(.03,-.14),(.062,-.08),(.066,.06),(.04,.12)],d,1,.6,n=10,rot=(2.1,0,0))
    if kau or maul: box(h,(0,-.335,-.275),(.09,.03,.022),mat("teeth"),(.4,0,0))
    if maul: z_=empty(h,(.02,-.36,-.29)); z_.rotation_euler=(.1*sin(t*8),.14*sin(t*8),0); box(z_,(0,0,-.12),(.26,.008,.28),mat(maul))
    for q in(-1,1):
        lathe(h,[(.006,-.03),(.036,-.012),(.036,.012),(.006,.03)],mat("weiss"),n=10,loc=(q*.108,-.115,.035),rot=(0,pi/2,0)); lathe(h,[(.004,-.03),(.022,-.014),(.022,.014),(.004,.03)],mat("dark"),n=9,loc=(q*.118,-.130,.032),rot=(0,pi/2,0)); limb(h,(q*.07,.03,.10),(q*.10,.02,.25),.042,.010,f); box(h,(q*.12,-.11,.075),(.03,.09,.016),d,(0,q*.3,0))
    [box(h,(.015*(i%3-1),-.02-.035*i,.125-.015*i),(.07,.05,.07),mh,(.5,0,.3*(i%3-1))) for i in range(5)]
def sekt(m,h): e=empty(m[1],(h[0]-.005,h[1]-.055,h[2]+.06)); lathe(e,[(.030,-.10),(.006,-.095),(.006,0),(.026,.03),(.032,.14)],mat("glas",1,.3),n=9); lathe(e,[(.022,.028),(.0335,.12)],mat("sekt",1,.5),n=9)
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5); g=k.get("g",0); wk=0
    j=lambda w,g_=.028:g_*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0
    PRO=((.36,-.12,.44),(.24,-.32,.62+.02*sin(t*4)),{"dir":(-.1,-.1,1)})
    def rechner(bild,rauch=0,x=20):   # Bildschirm vor dem alten Rechner, dazu Qualm
        box(None,(x+.50,-.214,.99),(.29,.008,.22),mat(bild,1,1.0))
        for n in range(rauch): v=(n/max(1,rauch)+t*.55)%1; r_=.03+.075*v; lathe(None,[(r_*.5,-r_*.85),(r_*.87,-r_*.5),(r_,0),(r_*.87,r_*.5),(r_*.5,r_*.85)],mat("rauchd"),n=10,loc=(x+.50+.12*sin(n*2+t*2)*v,.02-.05*v,1.16+.75*v))
    def funken(x,y,z,v,n=26,sd=1,sp=2.2,far=("funkeG","funkeW","konf1")):
        R=random.Random(sd)
        for m_ in range(n): f=R.uniform(0,2*pi); w=R.uniform(.4,1)*sp; h=z+R.uniform(-.2,1.6)*v*sp*.6-2.6*v*v; box(None,(x+w*cos(f)*v,y-abs(sin(f))*w*v*.6,h),(.02,.02,.05),mat(far[m_%len(far)],1,1.2),(n+m_,m_*2,t*9))
    def konf(X,n=26): R=random.Random(5); [box(None,(X+R.uniform(-1,1),R.uniform(-.9,.6),2.6-((R.random()*2.4+t*.7)%2.4)),(.028,.006,.028),mat(f"konf{m_%4+1}"),(t*4+m_,t*3+m_*2,m_)) for m_ in range(n)]
    def kal(n): box(None,(20.72,.864,1.74),(.44,.012,.44),mat(n))
    def willi(X,loc,rz=0,art="",**kw): kw.setdefault("jaw",j("W",.034)); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.05*sin(t*2.1))); return figur("willi"+art,(X+loc[0],loc[1]),rz,kw.pop("arms",[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]),**kw)
    def dragan(X,loc,rz=0,art="",**kw): kw.setdefault("jaw",j("D",.022)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); return figur("dragan"+art,(X+loc[0],loc[1]),rz,kw.pop("arms",HANG),**kw)
    def marlies(X,loc,rz=0,art="",**kw): kw.setdefault("jaw",j("M",.028)); kw.setdefault("blink",bl(2)); kw.setdefault("hrot",(.03,.04*tk,.05*sin(t*1.9))); return figur("marlies"+art,(X+loc[0],loc[1]),rz,kw.pop("arms",[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.12,.24),(.20,-.34,.10),{})]),**kw)
    def schmitz(X,loc,rz=0,**kw):
        z_=.03*tk; m=figur("frau_schmitz00",(X+loc[0],loc[1]),rz,[((-.33,-.12,.24),(-.16,-.32,.16),{"dir":(.5,-.2,.1)}),((.36,-.12,.34),(.32,-.32,.52+z_),{"point":1,"dir":(-.05,-.5,.8)})],jaw=j("O",.030),blink=bl(1),hrot=(.02,.05*tk,.05*sin(t*2)),**kw); deckel(m,"dame"); return m
    PA=[HANG[0],PRO]
    # ---------- 31.12.1999 ----------
    if s=="alarm": rechner("mon99r" if int(u*8)%2 else "mon99",9); kal("kal99"); funken(20.5,-.2,1.05,(u*1.6)%.6,16,int(u*1.6/.6)+2,1.2); m=marlies(20,(.02,.34),.0,jaw=.03,blink=0,arms=[((-.36,-.10,.44),(-.17,-.16,.66),{"dir":(.1,0,1)}),((.36,-.10,.44),(.17,-.16,.66),{"dir":(-.1,0,1)})],hrot=(-.03,0,.35)); deckel(m,"party"); cam((20.24,-1.75+.25*p,1.36),(20.24,0,1.20),46); wk=.012
    if s=="marlies": rechner("mon99r" if int(t*4)%2 else "mon99",7); kal("kal99"); m=marlies(20,(-.02,.32),.05,anger=.3,blink=0 if u<1 else bl(2),arms=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.34,-.10,.28),(.42,-.28,.22+.03*tk),{"point":1,"dir":(.6,-.3,-.2)})]); deckel(m,"party"); cam((20.26,-2.15+.15*p,1.42),(20.25,.1,1.28),45)
    if s=="willi": kal("kal99"); m=willi(19.45,(0,.28),.10,arms=PA,blink=.25 if u>.8 else 0); deckel(m,"party"); sekt(m,PRO[1]); konf(19.6,14); cam((19.56,-1.80+.1*p,1.60),(19.55,.1,1.56),46)
    if s=="zaehl":
        n=2 if u<.85 else 1 if u<1.7 else 0; rechner("mon99r" if int(t*6)%2 else "mon99",9); kal("kal99"); m=dragan(20,(-.42,.40),.1,arms=[HANG[0],((.36,-.14,.42),(.30,-.30,.70),{"dir":(0,-.1,1)})],blink=.2); deckel(m,"party"); m=willi(20,(.12,.52),0,arms=PA); deckel(m,"party"); sekt(m,PRO[1]); m=marlies(20,(.62,.34),-.2,blink=1,arms=[((-.36,-.10,.44),(-.17,-.10,.66),{"dir":(.1,0,1)}),((.36,-.10,.44),(.17,-.10,.66),{"dir":(-.1,0,1)})]); deckel(m,"party"); cam((20.05,-2.45+.35*p,1.46),(20.06,.2,1.36),47); wk=.004+.02*p
    if s=="knall": rechner("mon00",12); kal("kal99"); funken(20.5,-.25,1.1,u,60,3,3.4); [setattr(m_[0],"rotation_euler",(0,(-.35)*ez(u*2),0)) for m_ in(dragan(20,(-.42,.40),.1,blink=0,jaw=.03),)]; m=willi(20,(.12,.52),0,blink=0,jaw=.04,arms=[((-.44,-.10,.40),(-.60,-.20,.60),{"dir":(-.5,0,1)}),((.44,-.10,.40),(.60,-.20,.60),{"dir":(.5,0,1)})]); deckel(m,"party"); marlies(20,(.62,.34),-.2,blink=1,jaw=.03); cam((20.05,-2.1+.3*p,1.46),(20.06,.2,1.36),47); wk=.06
    # ---------- 1900 ----------
    X=40
    if s=="weit":
        m=willi(X,(-.02,.44),0,"00",blink=0,hrot=(0,0,.5*sin(u*5))); deckel(m,"zyl"); bart(m); m=dragan(X,(-.62,.46),.15,"00",blink=0,hrot=(0,0,-.4*sin(u*5))); deckel(m,"muetze"); m=marlies(X,(.60,.40),-.1,"00",blink=0,hrot=(0,0,.3*sin(u*5))); deckel(m,"dutt"); cam((X,-2.75+.25*p,1.50),(X,.2,1.36),48)
    if s=="tippen": z_=.03*sin(t*22); m=marlies(X,(.40,.42),0,"00",arms=[((-.30,-.16,.22),(-.12,-.40,.08+z_),{"dir":(.1,-1,-.2)}),((.30,-.16,.22),(.12,-.40,.08-z_),{"dir":(-.1,-1,-.2)})],blink=.25 if u>1 else bl(2)); deckel(m,"dutt"); cam((X+.30,-1.95+.12*p,1.44),(X+.38,.1,1.22),43)
    if s=="pferd": pferd(X+.33,.52,0,-.22,t,1 if u>1.2 else 0,.05*sin(t*3),.15*sin(t*1.3)-.1); m=dragan(X,(-.50,.12),.10,"00",arms=[HANG[0],((.36,-.04,.30),(.52,-.16,.46),{"dir":(.7,-.1,.4)})]); deckel(m,"muetze"); cam((X-.08,-2.45+.12*p,1.62),(X-.08,.1,1.50),48)
    if s=="wiehern": pferd(X+.0,.45,0,0,t,1,-.18+.10*sin(t*14),.12*sin(t*9)); cam((X+.12,-1.95,1.70),(X+.0,0,1.62),42); wk=.008
    if s=="schmitz": schmitz(X-.10,(0,.10),.05); cam((X-.04,-1.95+.1*p,1.46),(X-.07,.1,1.38),44)
    if s=="willi00": m=willi(X-.05,(0,.12),0,"00",blink=.3 if u>1 else 0,arms=[HANG[0],((.38,-.10,.26),(.42,-.32,.34+.04*tk),{"dir":(.5,-.4,.4)})]); deckel(m,"zyl"); bart(m); cam((X-.03,-1.75+.08*p,1.62),(X-.05,.1,1.58),46)
    if s=="rauche": m=willi(X+.02,(0,.25),0,"00",arms=[HANG[0],((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)})],blink=.35,hrot=(0,0,0)); deckel(m,"zyl"); bart(m); zigi(m); l=empty(m[1],(.10,-.36,.72)); limb(l,(0,0,-.06),(0,0,.04),.004,.004,mat("holz")); lathe(l,[(.004,-.008),(.008,0),(.004,.010)],mat("band"),n=6,loc=(0,0,.046)); cam((X+.12,-1.62+.1*p,1.62),(X+.14,.1,1.58),46)
    if s=="gas": m=dragan(X+.72,(0,.28),-.12,"00",arms=[((-.34,-.02,.44),(-.36,.06,.66),{"point":1,"dir":(.0,.4,.9)}),HANG[1]]); deckel(m,"muetze"); m=willi(X-.12,(0,.25),0,"00",blink=.35,hrot=(0,0,0),arms=[HANG[0],((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)})]); deckel(m,"zyl"); bart(m); zigi(m); cam((X+.26,-2.25+.15*p,1.60),(X+.28,.1,1.52),48)
    if s=="bumm": m=willi(X+.10,(0,.35),0,"00",blink=1,jaw=.03,arms=[((-.44,-.10,.40),(-.62,-.20,.56),{"dir":(-.6,0,1)}),((.44,-.10,.40),(.62,-.20,.56),{"dir":(.6,0,1)})]); bart(m); funken(X+.3,.3,1.5,u,70,9,4.0,("funkeG","konf1","orange")); cam((X+.05,-2.1+.2*p,1.55),(X+.08,.1,1.45),48); wk=.07; Z_=[lathe(None,[((.10+.28*u)*a_,(.10+.28*u)*b_) for a_,b_ in((.4,-.9),(.85,-.5),(1,0),(.85,.5),(.4,.9))],mat("funkeG" if n%2 else "orange",1,.8),n=10,loc=(X+.4+(.3+u)*cos(n*1.1),.3,1.6+(.25+u)*sin(n*1.1))) for n in range(9)]
    # ---------- 1.1.2000 ----------
    if s=="nix": rechner("mon2000",3); kal("kal2000"); m=willi(20,(-.10,.30),0,"R",blink=0 if u<.7 else .25); bart(m,1.1); zigi(m,1); m=dragan(20,(-.72,.52),.2,"R",blink=0); m=marlies(20,(.48,.42),-.12,"R",blink=0,hrot=(0,0,.5)); deckel(m,"dutt"); cam((19.96,-2.0+.12*p,1.52),(19.95,.1,1.45),46)
    if s=="schmitz2": rechner("mon2000"); kal("kal2000"); schmitz(20-.12,(0,.10),.05,anger=.4); m=willi(20,(.52,.58),-.25,"R",blink=0); bart(m,1.1); cam((19.98,-1.95+.1*p,1.46),(19.98,.1,1.38),46)
    if s=="prosit":
        rechner("mon2000"); kal("kal2000"); konf(20,46); hop=lambda n:.05*abs(sin(t*6+n)); HO=((.36,-.12,.60),(.30,-.30,.90),{"dir":(0,-.1,1)})
        for q_ in range(3): v=(t*.9+q_*.33)%1; [box(None,(19.32+.24*v*cos(n*.7)*(.6+.4*(n%2)),.838,1.80+.22*v*sin(n*.7)*(.6+.4*(n%2))+.05*(q_-1)),(.016,.004,.016),mat(("funkeG","funkeR","funkeB")[q_],1,1.5)) for n in range(9)]
        pferd(20.28,.38,0,-.05,t,1,.06*sin(t*6),.1*sin(t*3),maul="kal99")
        HL=((-.34,-.12,.60),(-.24,-.30,.88),{"dir":(0,-.1,1)}); m=willi(20,(-.20,.12),.02,"R",arms=[HL,HANG[1]],blink=bl(0),bob=hop(0),jaw=max(j("W",.034),.02)); bart(m,1.1); sekt(m,HL[1]); m=dragan(20,(-.72,.40),.12,"R",bob=hop(1),blink=0,jaw=.02); m=marlies(20,(.70,.12),-.15,"R",arms=[HANG[0],HO],bob=hop(2),jaw=.02); sekt(m,HO[1]); cam((20,-2.75+.2*p,1.62),(20.0,.1,1.54),54)
    if s=="titel": rechner("mon00",10); m=willi(X,(-.16,-.05),.05,"00",blink=0,jaw=.03,arms=[HANG[0],((.38,-.10,.26),(.42,-.32,.34),{"dir":(.5,-.4,.4)})]); deckel(m,"zyl"); bart(m); pferd(X+.48,.45,0,-.2,.2,1,0,-.1); cam((X+.04,-2.2,1.62),(X+.04,.1,1.74),52)
    if wk: R=random.Random(i); o=SC.camera; o.location=o.location+Vector((R.uniform(-wk,wk),0,R.uniform(-wk,wk)))
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
