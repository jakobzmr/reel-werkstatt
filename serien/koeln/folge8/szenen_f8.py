# szenen_f8.py timing.json ORDNER still t.. | seg i n : "Der Schluessel steckt". Strasse x=0 (Transit heil), Strassenfest x=30 (Transit zerlegt), Telefonzelle x=15, Innenraum x=60, Buero x=20 (nur die Kulisse der Einstellung ist sichtbar)
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F7=open(HIER+"/../folge7/szenen_f7.py").read(); exec(F7[:F7.index("wohnzimmer(); kueche();")]); exec(open(HIER+"/../auto/transit.py").read())
STY["lindlar"]=dict(w=.21,sl="kittel",pt="cord",hd="handW",hw=.23,d=.76); STY["jupp"]=dict(w=.235,sl="platz",pt="platzH",hd="haut_jupp",hw=.245,d=.80,dick=1); STY["krause"]=dict(w=.225,sl="haut_krause",pt="haut_krause",hd="haut_krause",hw=.24,d=.80,dick=1)
BUERONAMEN=set(o.name for o in bpy.data.objects); HIM=[]; ABD=[]; KOPFZU=[((-.40,-.06,.56),(-.17,-.04,.80),{'dir':(.5,0,.5)}),((.40,-.06,.56),(.17,-.04,.80),{'dir':(-.5,0,.5)})]
def gasse(X,hl=4,y0=0,voll=1,sd=3):
    box(None,(X,-2.3+y0,-.05),(15,10,.1),mat("d_asphalt"),us=2.2); box(None,(X,3.3+y0,.02),(15,1.5,.16),mat("d_gehweg"),us=1.3); box(None,(X,2.52+y0,.03),(15,.12,.18),mat("d_beton"),us=1)
    for i in range(hl): x=X+(i-(hl-1)/2)*3.62; n=(i+sd)%4+1; box(None,(x,5.0+y0,2.9),(3.6,2.0,5.9),mat(f"d_haus{n}")); box(None,(x,5.0+y0,5.95),(3.66,2.2,.14),mat("ziegelrot"))
    HIM.append(box(None,(X,26+y0,9),(44,.1,36),mat("d_himmel",1,.85))); ABD.append(box(None,(X,25.8+y0,9),(44,.1,36),mat("s_abend",1,.95))); U["streu"](X,-1.8+y0,.3,3.4,20,["blatt","stein","zettel"],sd)
    if voll: U["laterne"](X+2.45,2.85+y0,pi); U["muelltonne"](X-2.6,3.2+y0,"yel",.1,.3); U["muelltonne"](X-2.0,3.2+y0,"blau",-.1); U["huetchen"](X-1.75,-.9+y0)
def fass(x,y): lathe(None,[(.22,0),(.26,.12),(.28,.30),(.26,.48),(.22,.60)],mat("holz"),n=12,loc=(x,y,.02)); [lathe(None,[(.272,0),(.278,.03)],mat("dark"),n=12,loc=(x,y,z_)) for z_ in(.14,.46)]; hahn(None,(x,y-.30,.16),(0,0,-pi/2),.8)
def glas(par,p,s=1,v=1): lathe(par,[(.026*s,0),(.028*s,.13*s)],mat("s_koelsch",1,.25),n=8,loc=p); lathe(par,[(.029*s,.13*s),(.029*s,.165*s)],mat("s_schaum"),n=8,loc=p)
def kranz(par,loc,n=7): e_=empty(par,loc); lathe(e_,[(.17,0),(.17,.02)],mat("steel"),n=14); [glas(e_,(.115*cos(q*2*pi/n),.115*sin(q*2*pi/n),.02)) for q in range(n)]; limb(e_,(0,0,0),(0,0,.26),.01,.01,mat("steel"),n=5); lathe(e_,[(.04,.25),(.05,.27),(.03,.30)],mat("steel"),n=8); return e_
def girlande(x0,x1,y,z,sd=0): P=[(x0+(x1-x0)*i/12,y,z-.45*sin(pi*i/12)) for i in range(13)]; [limb(None,P[i],P[i+1],.008,.008,mat("dark"),n=4) for i in range(12)]; [lathe(None,[(.13,0),(.0,-.26)],mat(f"s_gir{(i+sd)%4+1}"),1,.12,n=4,loc=P[i],rot=(0,0,0)) for i in range(1,12)]
# --- Strasse mit heilem Wagen
gasse(0); AUTO,AK=transit(.15,1.45,.18); AP=AUTO.location.copy(); [U["nachbarin"](x,3.86,z_) for x,z_ in((-1.05,3.62),(1.0,3.62))]; pflanze(-3.0,2.9,.1,1.0,4)
# --- Strassenfest, Wagen zerlegt, Beifahrerseite vorn
X=30; gasse(X,sd=5,voll=0); U["laterne"](X-2.75,2.85,0); FEST,FK,TUER=transit(X+.15,1.45,pi+.06,zer=1,tuer=1,last=0); [girlande(X-3.6,X+3.6,y,z_,n) for n,(y,z_) in enumerate(((3.6,3.60),(2.7,3.45),(.6,3.55)))]; box(None,(X-.2,3.95,3.05),(2.3,.03,.43),mat("s_fest",1,.3)); [U["nachbarin"](X+x,3.86,2.45) for x in(-2.3,2.5)]
for i,x in enumerate((-1.75,-1.05)): lathe(None,[(.16,-.11),(.33,-.10),(.33,.10),(.16,.11)],mat("a_reifen"),n=16,loc=(X+x,-.80+.15*i,.11+.0*i)); lathe(None,[(.20,-.115),(.20,.115)],mat("a_felge"),n=10,loc=(X+x,-.80+.15*i,.11))
lathe(None,[(.16,-.11),(.33,-.10),(.33,.10),(.16,.11)],mat("a_reifen"),n=16,loc=(X-1.72,-.78,.33)); lathe(None,[(.20,-.115),(.20,.115)],mat("a_felge"),n=10,loc=(X-1.72,-.78,.33)); box(None,(X-1.02,-.92,.42),(.52,.03,.25),mat("s_teile",1,.15),(-.25,0,.05)); limb(None,(X-1.02,-.90,0),(X-1.02,-.90,.4),.015,.015,mat("holz"))
[box(None,(X-.55+.24*(i%3),-1.05+.20*(i//3),.04),(.10+.03*(i%2),.08,.07),mat(("steel","kupfer","red","dark","yel","blau")[i%6]),(0,0,i)) for i in range(9)]; box(None,(X+2.35,.25,.62),(.08,1.3,1.2),mat("a_weiss"),(0,.25,.2)); fass(X+1.95,-.55); box(None,(X+1.95,-.55,.64),(.34,.34,.03),mat("holzD")); [glas(None,(X+1.88+.14*(i%2),-.62+.14*(i//2),.655)) for i in range(4)]; kasten(X+2.3,-1.0,0,.3)
# --- Telefonzelle
X=15; gasse(X,3,sd=6,voll=0); 
def zelle(X,y):
    for a in(-1,1):
        for b in(-1,1): box(None,(X+a*.50,y+b*.48,1.15),(.07,.07,2.3),mat("s_magenta"))
    box(None,(X,y,2.36),(1.14,1.10,.14),mat("s_magenta")); box(None,(X,y-.56,2.36),(.96,.02,.13),mat("s_tel",1,.5)); box(None,(X,y,.05),(1.1,1.06,.08),mat("grau")); [box(None,(X+a*.50,y,z_),(.05,.9,.05),mat("s_magenta")) for a in(-1,1) for z_ in(.45,1.15,1.85)]
    box(None,(X+.26,y+.38,1.38),(.34,.16,.50),mat("grauD")); box(None,(X+.30,y+.295,1.46),(.18,.02,.08),mat("him_b",1,.8)); [box(None,(X+.24+.055*(i%3),y+.295,1.36-.05*(i//3)),(.04,.02,.036),mat("weiss")) for i in range(12)]; box(None,(X-.28,y+.38,1.05),(.34,.2,.06),mat("yel")); box(None,(X-.28,y+.38,1.12),(.30,.18,.06),mat("yel"))
zelle(X,.9); U["muelltonne"](X-1.35,3.1,"yel",.1); U["huetchen"](X+1.3,.2); vor=set(bpy.data.objects); transit(X+2.9,2.0,.0,.9); pflanze(X-1.1,1.2,0,.9,7)
# --- Innenraum: Blick vom Sitz durch die Frontscheibe nach draussen
X=60; gasse(X,3,y0=1.2,sd=4,voll=0); k_=mat("s_kunst"); d_=mat("s_teer"); U["laterne"](X+1.5,3.6,pi)
box(None,(X,-.10,.40),(3.0,.50,1.32),k_); box(None,(X,-.36,1.02),(3.0,.10,.16),d_); box(None,(X,.10,1.08),(3.0,.14,.05),d_); [limb(None,(X+q*1.05,.02,1.05),(X+q*.90,-.10,2.15),.05,.05,k_) for q in(-1,1)]; box(None,(X,-.12,2.20),(2.6,.40,.14),k_); box(None,(X+.0,-.22,2.06),(.34,.04,.11),d_); box(None,(X,-.243,2.06),(.30,.008,.08),mat("a_glasH",1,.4))
lathe(None,[(.235,-.018),(.262,0),(.235,.018),(.215,0),(.235,-.018)],d_,n=22,loc=(X-.48,-.62,1.00),rot=(1.20,0,0),cap=False); [limb(None,(X-.48,-.60,1.0),(X-.48+.23*cos(a),-.62-.05*sin(a),1.0+.22*sin(a)),.022,.022,d_) for a in(0.1,3.04,4.71)]; lathe(None,[(.07,-.02),(.06,.03)],k_,n=12,loc=(X-.48,-.62,1.0),rot=(1.2,0,0)); limb(None,(X-.48,-.55,.98),(X-.42,-.20,.82),.06,.07,d_)
box(None,(X+.15,-.37,.90),(.34,.02,.14),mat("dark")); box(None,(X+.15,-.385,.90),(.28,.01,.05),mat("him_b",1,.7)); [lathe(None,[(.022,-.02),(.018,.02)],mat("steel"),n=8,loc=(X+.15+q*.13,-.39,.845),rot=(pi/2,0,0)) for q in(-1,1)]; [box(None,(X+.50+.16*i,-.375,.90),(.12,.01,.06),mat("dark")) for i in range(3)]
KP=empty(None,(X+.46,-.34,1.135),-.25); box(KP,(0,0,0),(.20,.13,.055),mat("weiss")); box(KP,(0,-.068,0),(.20,.006,.055),mat("s_kipp",1,.2)); KP.rotation_euler=(.55,0,-.2); box(KP,(0,0,.030),(.19,.125,.004),mat("s_kipp",1,.35)); [lathe(KP,[(.011,-.045),(.011,.045)],mat("orange" if 0 else "weiss"),n=6,loc=(-.05+.03*i,.09,.0),rot=(pi/2,0,0)) for i in range(3)]; box(KP,(.15,-.02,.0),(.035,.09,.03),mat("red")); box(KP,(.15,.035,.0),(.035,.025,.03),mat("steel"))
ZS=empty(None,(X-.17,-.37,.99)); lathe(ZS,[(.038,-.02),(.034,.03)],mat("steel"),n=12,rot=(pi/2,0,0)); box(ZS,(0,-.055,0),(.012,.06,.032),mat("messing"))   # Zuendschloss
broetchen(None,(X+.80,-.30,1.10),s=.8)
welt(.62); L=[al(*q) for q in(((-3,-5,6),420,2.5,(1,.95,.86),(0,.5,1)),((4,-4,5),200,2.5,(.9,.94,1),(0,1,1)),((27,-5,6),420,2.5,(1,.95,.86),(30,.5,1)),((34,-4,5),200,2.5,(.9,.94,1),(30,1,1)),((13,-5,5),330,2.2,(1,.95,.86),(15,.9,1.2)),((58.6,-1.2,3.6),110,1.2,(1,.95,.86),(60,.6,1.4)),((61.2,-1.9,2.2),26,1.0,(.9,.94,1),(60,-.3,1.1)),((60,2.0,5),260,2.5,(1,.96,.9),(60,5.5,2)))]; LE=[(o.data.energy,tuple(o.data.color)) for o in L]; WE=SC.world.node_tree.nodes["Background"]
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
# Raeume, die sich im Weg stehen (Buero x=20 neben Gasse x=15): je Einstellung nur die eigene Kulisse zeigen
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
bpy.context.view_layer.update(); ORT={o.name:(o.matrix_world.translation.x,o.matrix_world.translation.y) for o in bpy.data.objects if o.type=="MESH"}; GROB=[o for o in bpy.data.objects if o.type=="MESH"]
i=F7.index("ez=lambda"); exec(F7[i:F7.index("def frame(t):")])
ARM=[((-.36,-.16,.24),(.08,-.34,.32),{"dir":(.8,-.1,.1)}),((.36,-.16,.24),(-.08,-.36,.36),{"dir":(-.8,-.1,.1)})]
GR=dict(a=0,b=30,c=15,d=60,e=20); SHOT=dict(innen="d",innenw="d",key="d",kippen="d",ende="d",totale="a",zange="a",alarm="a",kommen="a",lindlar="a",koebes="a",rauche="a",dragan="a",abend="a",zu="a",dragane="a",titel="d",zelle="c",hoerer="c",marlies="e",fest="b",bier="b",motor="b",oma="b",auf="b",omak="b",still="b")
def zeigen(g,_l=[None]):
    if _l[0]==g: return
    _l[0]=g; X=GR[g]
    for o in GROB: o.hide_render=(o.name in BUERONAMEN)!=(g=="e") or (g!="e" and abs(ORT[o.name][0]-X)>(7.6 if g!="c" else 7.4) and ORT[o.name][1]<20)
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5); zeigen(SHOT[s])
    ab=s in("abend","zu","dragane","ende") or (s=="key" and t>TJ["dur"]/2); [setattr(o,"hide_render",ab) for o in HIM]; [setattr(o,"hide_render",not ab) for o in ABD]; WE.inputs[1].default_value=.42 if ab else .62; WE.inputs[0].default_value=(1,.72,.62,1) if ab else (.82,.86,1,1)
    for o,(en,co) in zip(L,LE): o.data.energy=en*(.55 if ab else 1); o.data.color=(1,.60,.34) if ab else co
    AUTO.location=AP; AUTO.rotation_euler[2]=.18; TUER.rotation_euler[2]=0
    j=lambda w,g_=.030:g_*min(1,e*1.15) if wh==w else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0; wk=0
    def fig(n,w,loc,rz,arms=HANG,**kw): kw.setdefault("jaw",j(w)); kw.setdefault("blink",bl(len(n))); kw.setdefault("hrot",(.02,.05*tk,.05*sin(t*1.9+len(n)))); return figur(n,loc,rz,arms,**kw)
    willi=lambda *a_,**k_:fig("willi","W",*a_,**k_); can=lambda *a_,**k_:fig("can","C",*a_,**k_); schmitz=lambda *a_,**k_:fig("frau_schmitz","O",*a_,**k_); marlies=lambda *a_,**k_:fig("marlies","M",*a_,**k_); koebes=lambda *a_,**k_:fig("koebes","K",*a_,**k_); lindlar=lambda *a_,**k_:fig("lindlar","L",*a_,**k_)
    def dragan(*a_,**k_): k_.setdefault("blink",max(bl(6),.35)); return fig("dragan","D",*a_,**k_)
    def zange(par,loc,rot=(0,0,0),s_=1): e_=empty(par,loc); e_.rotation_euler=rot; e_.scale=(s_,)*3; limb(e_,(0,0,-.10),(0,0,.42),.026,.030,mat("red")); box(e_,(.03,0,.47),(.16,.05,.06),mat("steel")); box(e_,(.05,0,.58),(.18,.05,.06),mat("steel")); limb(e_,(-.03,0,.42),(-.03,0,.60),.018,.018,mat("steel")); return e_
    def schluessel():   # Schluesselbund baumelt im Schloss
        r_=empty(ZS,(0,-.085,-.02)); r_.rotation_euler=(.10*sin(t*9),.28*sin(t*6.5),0); lathe(r_,[(.022,-.004),(.028,0),(.022,.004),(.018,0),(.022,-.004)],mat("steel"),n=12,loc=(0,0,-.02),rot=(pi/2,0,0),cap=False); box(r_,(0,0,-.10),(.075,.014,.095),mat("a_logo",1,.3)); [box(r_,(q*.035,.01*q,-.11),(.018,.006,.12),mat(c_),(0,q*.35,0)) for q,c_ in((-1,"messing"),(1,"steel"))]
    def duft(): r_=empty(None,(60.30,-.26,2.06)); r_.rotation_euler=(0,.22*sin(t*3.1),.1); limb(r_,(0,0,.06),(0,0,-.10),.004,.004,mat("weiss"),n=4); box(r_,(0,0,-.20),(.15,.01,.15),mat("s_duft",1,.3))
    PL=lambda h,x=.20:[((-.36,-.10,.42),(-x,-.24,h),{"dir":(0,.1,1)}),((.36,-.10,.42),(x,-.24,h),{"dir":(0,.1,1)})]
    def platt(m,g=1): m[2].scale=(1.13,.72,1.0) if g else (1,1,1)
    def scheibe(nah=None):   # drei Gesichter an der Frontscheibe
        m1=willi((60.0,.40,.0),0,PL(.66+.02*sin(t*5)),hrot=(.0,.06*tk,.10*sin(t*2)),**({} if nah!="tot" else dict(jaw=.006,blink=0))); m2=can((59.50,.50,.12),.08,PL(.72,.17),hrot=(0,-.14,.06*sin(t*3)),**({} if nah!="tot" else dict(jaw=.02,blink=0))); m3=dragan((60.50,.50,.05),-.08,PL(.70,.17),hrot=(0,.12,-.05*sin(t*2.3)),**({} if nah!="tot" else dict(blink=0))); [platt(m) for m in(m1,m2,m3)]; schluessel(); duft(); return m1
    if s in("innen","ende"): scheibe("tot" if s=="ende" else None); cam((60.0,-2.95+.14*p,1.66),(60.0,.4,1.36),44)
    if s=="innenw": scheibe(); cam((60.0,-1.62+.10*p,1.62),(60.0,.4,1.56),42)
    if s=="key": scheibe(); cam((59.94+.04*p,-1.25+.10*p,1.10),(59.84,-.38,.95),38)
    if s=="kippen": scheibe(); cam((60.48+.03*p,-1.25+.12*p,1.50),(60.48,-.30,1.17),38)
    # --- Strasse
    team=lambda **kw:(dragan((-.25,-.62,0),.10,**kw),can((.62,-.58,0),-.25,**kw))
    if s=="totale": willi((-.95,-.85,0),.30,[((-.36,-.06,.34),(-.18,-.30,.14),{"dir":(.4,-.3,0)}),((.36,-.06,.34),(.18,-.30,.14),{"dir":(-.4,-.3,0)})],hrot=(.02,0,-.25)); team(hrot=(0,.0,.3)); cam((-.10,-6.9+.4*p,1.95),(.0,.6,1.35),44)
    if s=="zange": m=willi((-.82,-.95,0),.10,[HANG[0],((.40,-.02,.52),(.40,-.16,.84),{"dir":(.1,0,1)})],hrot=(-.03,.05*tk,.06)); zange(m[1],(.40,-.18,.90),(0,.25,0)); dragan((-.05,-.35,0),.0); can((.55,-.45,0),-.2); cam((-.52,-3.35+.15*p,1.62),(-.50,-.5,1.40),44)
    if s=="alarm":
        AUTO.location=(AP[0]+.03*sin(t*61),AP[1]+.02*sin(t*47),AP[2]+.02*abs(sin(t*53))); on=int(u*5.5)%2==0; hit=ez(u/.18)
        if on: [lathe(AUTO,[(.02,-.02),(.16,0),(.02,.02)],mat("orange",1,6),n=10,loc=(-2.36,q*.88,.87),rot=(0,pi/2,0)) for q in(-1,1)]; [lathe(AUTO,[(.02,-.02),(.20,0),(.02,.02)],mat("lampe",1,6),n=10,loc=(-2.40,q*.66,.87),rot=(0,pi/2,0)) for q in(-1,1)]
        m=willi((-1.0,-.62,0),.9,[HANG[0],((.40,-.14,.46),(.30,-.38,.62-.30*hit),{"dir":(0,-.6,.4)})],blink=0,jaw=.03 if u>.2 else .0,hrot=(-.05,0,-.75)); zange(m[1],(.30,-.40,.66-.30*hit),(1.0,0,0)); dragan((.0,-.75,0),.0,blink=.9); can((.72,-.70,0),-.2,KOPFZU,blink=.9,jaw=.02); cam((-.05,-6.0+.3*p,1.75),(-.05,.8,1.72),46); wk=.025
    if s=="kommen": q=ez(p*1.3); dragan((-.28,-.30,0),.25,hrot=(0,0,.5)); willi((-.92,-.55,0),.5,hrot=(0,0,.5)); koebes((1.35-.95*q,-.95,.03*abs(sin(t*9))*(q<1)),-.35,ARM,hrot=(0,0,-.1)); lindlar((2.05-1.05*q,-.62,.03*abs(cos(t*9))*(q<1)),-.45,ARM,blink=.45); cam((.05,-5.6,1.75),(.0,.3,1.30),44)
    if s=="lindlar": lindlar((.55,-.95,0),-.05,[ARM[0],((.36,-.14,.34),(.24,-.34,.62),{"dir":(.0,-.1,1),"point":1})],blink=max(.35,bl(3)),hrot=(-.06,.05*tk,-.10)); koebes((1.22,-.75,0),-.2,ARM,hrot=(0,0,-.35)); cam((.68,-2.95+.15*p,1.60),(.72,-.8,1.42),42)
    if s=="koebes": koebes((1.02,-.95,0),-.10,ARM,anger=.3,hrot=(-.02,.05*tk,-.05)); lindlar((.36,-.75,0),.05,ARM,blink=.1,hrot=(0,0,.45)); cam((.88,-2.90+.15*p,1.60),(.86,-.8,1.42),42)
    if s=="rauche": wi_=.03*sin(t*13); m=willi((-.72,-1.0,0),.05,[((-.36,-.12,.28),(-.17,-.27,.34+wi_),{"dir":(.5,-.1,-.4)}),((.36,-.12,.28),(.17,-.27,.20-wi_),{"dir":(-.5,-.1,-.4)})],blink=.35,hrot=(.03,.05*tk,.05)); dragan((.10,-.55,0),-.05); cam((-.55,-2.75+.12*p,1.60),(-.52,-.8,1.42),42)
    if s=="dragan": dragan((-.20,-1.0,0),.0,hrot=(.03,.03*tk,-.05),blink=.5); willi((-.95,-.60,0),.15,blink=0,jaw=.012,hrot=(.05,0,-.45)); can((.50,-.60,0),-.1,hrot=(.1,0,.2)); cam((-.28,-2.95+.14*p,1.60),(-.28,-.8,1.40),43)
    if s=="zelle": X=15; m=willi((X-.05,.75,.09),.12,[HANG[0],((.38,-.10,.44),(.19,-.12,.72),{"dir":(-.15,0,1)})],hrot=(0,0,.05)); limb(m[1],(.19,-.13,.70),(.16,-.15,.90),.03,.03,mat("dark")); can((X+1.05,.55,0),-.2,hrot=(0,0,.45)); cam((X+.12,-3.6+.3*p,1.55),(X+.10,.9,1.35),45)
    if s=="hoerer": X=15; m=willi((X-.05,.75,.09),.10,[HANG[0],((.36,-.10,.26),(.30,-.28,.10+.0*p),{"dir":(0,-.3,-.6)})],blink=.55,jaw=.004,hrot=(.10+.06*ez(p*2),0,.0)); limb(m[1],(.30,-.33,.02),(.30,-.33,.22),.03,.03,mat("dark")); can((X+.78,.45,0),-.15,blink=0,hrot=(0,0,.4)); cam((X+.05,-1.9+.1*p,1.62),(X+.06,.7,1.46),42)
    if s=="marlies":
        X=20; m=marlies((X+.10,.30),-.05,[((-.33,-.12,.24),(-.16,-.36,.12),{"dir":(.2,-.5,-.2)}),((.34,-.08,.44),(.17,-.10,.70),{"dir":(-.15,0,1)})],hrot=(.05,.05*tk,.05)); limb(m[1],(.17,-.11,.66),(.15,-.12,.88),.028,.028,mat("red")); box(m[1],(-.10,-.46,.06),(.44,.30,.03),mat("weiss"),(.35,0,0)); box(m[1],(-.10,-.47,.085),(.40,.26,.01),mat("papier"),(.35,0,0)); cam((X+.10,-1.80+.12*p,1.52),(X+.12,.2,1.32),45)
    # --- Strassenfest
    X=30; stoss=lambda q,h=.50:((q*.36,-.14,.32),(q*.26,-.36,h),{"dir":(0,-.2,1)})
    def gaeste(st=0):   # Nachbarschaft feiert
        h=lambda n:0 if st else .04*abs(sin(t*6+n)); kw=dict(blink=0,jaw=.0) if st else {}
        m=lindlar((X+1.35,-.10,h(1)),-.35,[HANG[0],stoss(1)],**kw); glas(m[1],(.26,-.38,.50),1.2); m=fig("jupp","J",(X-2.25,-.15,h(2)),.35,[HANG[0],stoss(1,.60)],**kw); glas(m[1],(.26,-.38,.60),1.2)
    def schrauber(st=0):
        mt=empty(None,(X+.62,-.55,0)); box(mt,(0,0,.25),(.50,.40,.50),mat("holz")); box(mt,(0,0,.64),(.42,.34,.28),mat("grauD")); [lathe(mt,[(.05,0),(.05,.12)],mat("steel"),n=8,loc=(-.13+.13*i,0,.78)) for i in range(3)]; limb(mt,(-.2,-.19,.60),(.2,-.19,.70),.03,.03,mat("kupfer")); lathe(mt,[(.09,-.02),(.09,.02)],mat("dark"),n=12,loc=(.1,-.19,.62),rot=(pi/2,0,0)); return mt
    if s in("fest","oma","auf","still"):
        st=s in("auf","still"); q=.05*sin(t*10)*(not st); o_=s!="fest"
        if not o_: gaeste(st)
        mt=schrauber(); mt.location=(X+(.62 if not o_ else -.30),-.55+.0*o_,0); d_=dragan((X+(.10 if not o_ else -.78),-.50,0),.55,[((-.34,-.14,.28),(-.05,-.36,.26+q),{"dir":(.6,-.4,-.2)}),((.34,-.14,.28),(.16,-.40,.16-q),{"dir":(-.2,-.5,-.2)})],hrot=(.05,0,.25) if not st else (0,0,.15),**(dict(blink=0) if st else {})); zange(d_[1],(.02,-.40,.24+q),(.4,1.2,0),.6)
    if s=="fest":
        m=koebes((X-.72,-.95,.04*abs(sin(t*6))),.20,[HANG[0],((.38,-.10,.40),(.34,-.30,.66),{"dir":(0,-.2,1)})],blink=.3,jaw=.012); kranz(m[1],(.34,-.33,.72)); willi((X-1.38,-.30,0),.25,[((-.36,-.16,.30),(-.10,-.34,.10),{"dir":(.5,-.3,0)}),((.36,-.16,.30),(.10,-.34,.10),{"dir":(-.5,-.3,0)})],hrot=(.10,0,.3)); can((X+1.95,.25,.05*abs(sin(t*7))),-.3,[stoss(-1,.92),stoss(1,.92)],jaw=.02); cam((X-.05,-7.0+.6*p,2.05),(X-.05,.4,1.50),45)
    if s=="bier": m=koebes((X-.15,-1.05,0),.05,[HANG[0],((.38,-.12,.34),(.30,-.40,.48),{"dir":(0,-.3,.8)})],blink=.2,hrot=(.0,.05*tk,.10)); kranz(m[1],(.30,-.46,.50)); gaeste(); cam((X+.06,-3.4+.15*p,1.58),(X+.06,-.8,1.38),42)
    if s=="motor": mt=schrauber(); mt.location=(X+.35,-1.25,0); d_=dragan((X-.10,-.75,0),.18,[((-.34,-.16,.26),(-.02,-.40,.28+.03*sin(t*12)),{"dir":(.5,-.4,0)}),((.34,-.16,.26),(.28,-.40,.16),{"dir":(0,-.5,-.1)})],hrot=(.05,.04*tk,.10),blink=.5); zange(d_[1],(.10,-.44,.28+.03*sin(t*12)),(.2,1.3,0),.6); gaeste(); cam((X+.05,-3.15+.15*p,1.60),(X+.05,-.7,1.28),42)
    def oma(x,y,rz,arms,**kw): m=schmitz((x,y,0),rz,arms,**kw); limb(m[1],(-.30,-.18,-.62),(-.29,-.12,.16),.035,.012,mat("s_schirm")); limb(m[1],(-.29,-.12,.16),(-.29,-.10,.24),.014,.014,mat("holz")); box(m[1],(.36,-.06,-.12),(.10,.26,.20),mat("schwarz")) if kw.get("tasche",0) else None; return m
    HS=((-.30,-.06,.20),(-.29,-.14,.14),{"dir":(0,-.5,-.3)})
    if s=="oma": q=ez(p*1.1); koebes((X-.28,.02,0),.2,ARM,hrot=(0,0,.3)); oma(X+1.60-.55*q,-1.0+.45*q,-.9,[HS,HANG[1]],bob=.03*abs(sin(t*10)),hrot=(0,0,-.1)); cam((X+.28,-5.2,1.70),(X+.28,.3,1.20),43)
    if s in("auf","omak","still"): TUER.rotation_euler[2]=1.25*(ez((u-.38)/.35) if s=="auf" else 1)
    if s=="auf": koebes((X-.05,.10,0),.3,ARM,blink=0,hrot=(0,0,.5)); oma(X+1.02,-.42,-2.5,[HS,((.34,-.18,.34),(.22,-.42,.30),{"dir":(0,-.8,0)})]); cam((X+.42,-4.6+.2*p,1.70),(X+.42,.4,1.20),42)
    if s=="omak": oma(X+.55,-1.10,-.02,[HS,((.32,-.14,.26),(.34,-.34,.36),{"dir":(.3,-.3,.5)})],hrot=(-.02,.05*tk,.05)); gaeste(1); cam((X+.62,-2.95+.12*p,1.38),(X+.62,-.9,1.24),42)
    if s=="still": g_=u<1.0; koebes((X+.36,.05,0),.1,ARM,blink=0,jaw=.02,hrot=(0,0,.35)); m=willi((X+.12,-1.15,0),.15,blink=0 if g_ else .6,jaw=.028 if g_ else .004,hrot=(.0 if g_ else .22,0,.35)); oma(X+1.05,-.80,-.25,[HS,HANG[1]],blink=bl(3),jaw=0,hrot=(0,0,.1)); cam((X+.30,-5.2+.25*p,1.68),(X+.30,.2,1.22),42)
    # --- Abend
    if s=="abend": willi((-.98,-.95,0),.25,[((-.36,-.14,.28),(-.22,-.18,.12),{"dir":(.5,0,0)}),((.36,-.14,.28),(.22,-.18,.12),{"dir":(-.5,0,0)})],blink=.5,hrot=(0,0,.05)); dragan((-.22,-.85,0),.1,blink=.55); can((.62,-.55,0),-.2,[((-.3,-.18,.3),(-.14,-.36,.30),{"dir":(.5,-.3,0)}),((.3,-.18,.3),(.14,-.36,.30),{"dir":(-.5,-.3,0)})],blink=.3); cam((-.05,-6.3+.3*p,1.85),(-.05,.5,1.35),44)
    if s=="zu":
        q=ez((u-.05)/.38); td=empty(AK,(-1.06,-.972,0),-1.1*(1-q)); box(td,(.33,0,.84),(.64,.035,.70),mat("a_weiss")); [box(td,(x_,0,1.52),(.045,.035,.66),mat("a_weiss")) for x_ in(.03,.63)]; box(td,(.33,0,1.84),(.64,.035,.045),mat("a_weiss")); box(td,(.33,0,1.51),(.56,.016,.60),mat("a_glas",1,.12)); box(td,(.52,-.024,1.06),(.15,.03,.035),mat("a_plast")); box(AK,(-.74,-.952,1.14),(.62,.012,1.38),mat("dark"))
        can((.22,-.40,0),.55,[((-.34,-.14,.36),(-.30,-.38,.40),{"dir":(0,-.8,0)}),((.30,-.10,.20),(.20,-.2,.10),{"dir":(0,-.3,-.6)})],blink=.4,jaw=.012,hrot=(0,0,-.3)); willi((-1.20,-.70,0),.5,blink=.5 if u<.5 else 0,hrot=(0,0,.35)); cam((-.42,-4.7+.15*p,1.68),(-.42,.3,1.22),43); wk=.03*max(0,1-abs(u-.48)*8)
    if s=="dragane": dragan((-.30,-1.0,0),.0,blink=0,hrot=(.0,.03*tk,-.25 if p<.45 else .0)); willi((-1.0,-.65,0),.12,blink=0,jaw=.004,hrot=(0,0,-.3)); can((.38,-.65,0),-.1,blink=0,jaw=.012,hrot=(0,0,.3)); cam((-.32,-2.95+.2*p,1.60),(-.32,-.8,1.40),42)
    if s=="titel": scheibe("tot"); cam((60.0,-2.75,1.72),(60.0,.4,1.47),45)
    if wk: R=random.Random(i); o=SC.camera; o.location=o.location+Vector((R.uniform(-wk,wk),0,R.uniform(-wk,wk)))
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
