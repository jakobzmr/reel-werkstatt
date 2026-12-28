# anim.py timing.json OUT still t.. | seg i n : Reel im Konsolenspiel-Look
import sys,os,json,time
G=os.environ["GAME"]; src=open(G+"/game.py").read().split("# ---------- Kueche")[0].replace("os.path.dirname(os.path.abspath(__file__))",repr(G))
src=src.replace('J=json.load(open(D+name+".json")); im=bpy.data.images.load(D+name+".png",check_existing=True); iw,ih=im.size; px=np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3]','J,iw,ih,px=foto(name)')
src=src.replace('def man(k,loc','def man_alt(k,loc'); exec(src); exec(open(G+"/game.py").read().split("def cam(")[1].join(["def cam(",""]).split("def light()")[0])
_F={}
def foto(n):
    if n not in _F: im=bpy.data.images.load(D+n+".png",check_existing=True); iw,ih=im.size; _F[n]=(json.load(open(D+n+".json")),iw,ih,np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3])
    return _F[n]
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
FRAU=.86  # Frauen grundsaetzlich etwas kleiner als Maenner
STY=dict(krause=dict(w=.255,sl="shirtK",sr=2,pt="pantsK",hd="handK",to="torsoK",hw=.25,d=.74),marek=dict(w=.205,sl="grey",sr=1,pt="denim",hd="handM",to="torsoM",hw=.232,d=.68),azubi=dict(w=.182,sl="sleeveA",sr=1,pt="pantsA",hd="handF",to="torsoA",hw=.215,d=.68,sc=.95),kundin=dict(w=.20,sl="sleeveF",sr=1,pt="skirtF",hd="handF",to="torsoF",hw=.215,d=.72,frau=True))
HANG=[((-.30,-.02,.21),(-.29,-.07,-.03),{}),((.30,-.02,.21),(.29,-.07,-.03),{})]
def man(k,loc,rz,arms=HANG,hrot=(0,0,0),blink=0,jaw=0,lean=0,bob=0,anger=0,helm=True,beule=False):
    s=STY[k]; K=k=="krause"; w=s["w"]; r=empty(None,(loc[0],loc[1],0),rz); r.scale=(FRAU if s.get("frau") else s.get("sc",1),)*3; b=empty(r,(0,0,.86+bob)); b.rotation_euler=(lean,0,0); sl=mat(s["sl"],s["sr"]); pt=mat(s["pt"],1.5); hm=mat(s["hd"])
    prof=[(w*.92,-.06),(w*1.12 if K else w*.98,.08),(w*1.14 if K else w*1.0,.20),(w*1.02,.36),(w*.98,.46),(w*.62,.55),(.085,.585)]; lathe(b,prof,mat(s["to"]),1.05,s["d"],n=12)
    lathe(b,[(.082 if K else .072,.54),(.070 if K else .058,.67)],mat("neck_"+k,1),n=8)
    for q in(-1,1):
        hip=(q*w*.5,0,.86); kn=(q*w*.56,-.03,.46); an=(q*w*.56,0,.09); limb(r,hip,kn,.112 if K else .10,.082,pt); limb(r,(kn[0],kn[1],.49),an,.084,.072,pt); box(r,(an[0],-.055,.05),(.105,.27,.10),mat("boot")); box(r,(an[0],-.055,.012),(.112,.285,.024),mat("dark"))
        sh=(q*w,0,.47); el,ha,op=arms[0 if q<0 else 1]; limb(b,sh,el,.078 if K else .07,.058,sl); limb(b,el,ha,.060,.046,sl if k!="marek" else hm); hd=Vector(op["dir"]) if op.get("dir") else Vector(ha)-Vector(el); hand(b,ha,hd,hm,op.get("point",False),-q)
    h=head(b,k,hw=s["hw"],loc=(0,-.045,.775 if K else .765),rot=hrot,blink=blink,jaw=jaw,anger=anger)
    if k=="azubi":   # echte Locken: kleine Kugeln rund um den Haaransatz
        RR=random.Random(9); tp=h["top"]; wd=h["w"]
        for i in range(95):
            th=RR.uniform(-pi,pi); ph=RR.uniform(.05,1.25); X=wd*1.0*sin(ph)*cos(th); Y=.095+.125*sin(ph)*sin(th); Z=tp*.42+tp*.66*cos(ph)
            if Y<.03 and Z<tp*.72: continue
            q_=RR.uniform(.021,.032); lathe(h,[(q_*.45,-q_*.85),(q_,-q_*.2),(q_*.9,q_*.4),(q_*.35,q_*.92)],mat("locken"),n=7,loc=(X,Y,Z),rot=(RR.uniform(-1,1),RR.uniform(-1,1),0))
    if K and helm:
        t=h["top"]; R=h["w"]*1.13; hl=empty(h,(0,.085,t*.52)); lathe(hl,[(R*1.02,0),(R*1.0,.05),(R*.88,.10),(R*.6,.145),(R*.2,.165)],mat("helm"),1,1.12,n=12); lathe(hl,[(R*1.10,-.008),(R*1.10,.008)],mat("helm"),1,1.18,n=12); box(hl,(0,-R*1.22,-.002),(R*1.3,.09,.014),mat("helm"),(.12,0,0)); box(hl,(0,0,.158),(.045,R*1.35,.022),mat("helm"))
    if beule: lathe(h,[(.03,0),(.026,.018),(.01,.03)],mat("beule"),n=8,loc=(.03,.05,h["top"]-.022))
    return r,b,h
HID=[]; CB=None
def room():
    box(None,(0,0,-.05),(6,7.4,.1),mat("floor",1),us=1.6); box(None,(0,1.05,1.3),(6,.1,2.8),mat("wall",1),us=1.2); box(None,(-.95,.99,1.17),(2.0,.03,.50),mat("tiles",1),us=1.1); box(None,(1.45,.99,1.17),(1.0,.03,.50),mat("tiles",1),us=1.1); box(None,(1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(-1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(0,0,2.72),(6,7.4,.1),mat("ceil",1),us=1.0)
    for x in(-1.65,-1.1,-.55,1.23,1.70): box(None,(x if x>-.6 or x<-.6 else x,.70,.45),(.54 if x<0 else .46,.56,.80),mat("front"))
    box(None,(-.91,.68,.88),(1.95,.64,.05),mat("oak",1),us=.6); box(None,(1.45,.68,.88),(.98,.64,.05),mat("oak",1),us=.6)
    for x in(1.20,1.68): box(None,(x,.84,1.86),(.46,.30,.62),mat("front"))
    box(None,(-1.05,.985,1.86),(.95,.06,.80),mat("win")); lathe(None,[(.02,0),(.02,.26)],mat("steel"),n=8,loc=(-1.0,.86,.90)); limb(None,(-1.0,.86,1.15),(-1.0,.68,1.17),.02,.018,mat("steel")); box(None,(-1.0,.66,.908),(.46,.40,.012),mat("steel")); lathe(None,[(.05,0),(.055,.10)],mat("red"),n=10,loc=(-.45,.62,.905)); lathe(None,[(.07,0),(.09,.05),(.09,.14),(.05,.18)],mat("steel"),n=10,loc=(1.35,.66,.905))
    box(None,(.5,.70,.45),(.90,.56,.80),mat("front")); box(None,(.5,.68,.88),(.98,.64,.05),mat("oak",1),(0,.035,0),us=.6); box(None,(.5,.99,1.17),(1.0,.03,.50),mat("tiles",1),us=1.1)
    cb=empty(None,(.5,.84,1.86)); cb.rotation_euler=(0,.17,0); f=mat("front")
    for x in(-.44,.44): box(cb,(x,0,0),(.03,.30,.64),f)
    for z in(-.31,0,.31): box(cb,(0,0,z),(.88,.30,.025),f)
    box(cb,(0,.13,0),(.88,.02,.62),mat("ply",1)); box(cb,(.22,-.165,0),(.43,.02,.62),f); box(cb,(.07,-.185,-.17),(.018,.03,.12),mat("dark")); global CB; CB=cb
    for p,z,r in(((.40,-.18,.27),(.34,.012,.06),.75),((-.02,-.18,.24),(.30,.012,.055),-.3),((.38,-.18,-.25),(.32,.012,.06),-.7)): box(cb,p,z,mat("band"),(0,r,0))
    R=random.Random(4)
    for i in range(26):
        q=i/25; x=-.48+q*.96; r=R.uniform(.03,.062); lathe(cb,[(r*.5,-r*.8),(r,-r*.2),(r*.85,r*.5),(r*.3,r*.9)],mat("schaum"),n=7,loc=(x,.02+R.uniform(-.13,.06),.345+R.uniform(-.01,.03)))
    for i in range(9): r=R.uniform(.03,.055); lathe(cb,[(r*.5,-r*.8),(r,-r*.2),(r*.85,r*.5),(r*.3,r*.9)],mat("schaum"),n=7,loc=(.475,R.uniform(-.12,.06),-.30+i*.07))
    limb(None,(.86,.52,.91),(.80,.66,1.40),.016,.016,mat("oak")); box(None,(.797,.67,1.425),(.26,.07,.06),mat("wurst"),(0,.17,0))
    limb(None,(.12,.97,1.36),(.10,.93,1.10),.007,.007,mat("dark")); box(None,(.10,.925,1.06),(.09,.03,.09),mat("white"),(0,.5,0))
    limb(None,(0,-.2,2.7),(.02,-.2,2.46),.006,.006,mat("dark")); lathe(None,[(.02,0),(.05,.05),(.05,.09),(.02,.13)],mat("white",1,6),n=8,loc=(.02,-.2,2.34))
    X=10; box(None,(X,0,-.05),(5,7,.1),mat("floor",1),us=1.6); box(None,(X,.85,1.3),(5,.1,2.8),mat("hallw",1),us=1.2); box(None,(X,0,2.72),(5,7,.1),mat("ceil",1),us=1.); box(None,(X-.55,.78,1.02),(.95,.05,2.04),mat("buero")); box(None,(X-1.06,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.04,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.55,.78,2.08),(1.1,.09,.08),mat("white"))
def buero():
    X=20; box(None,(X,0,-.05),(5,7,.1),mat("floor",1),us=1.6); box(None,(X,.85,1.3),(5,.1,2.8),mat("ply",1),us=1.3); box(None,(X,0,2.62),(5,7,.1),mat("ceil",1),us=1.); box(None,(X-1.9,0,1.3),(.1,7,2.8),mat("ply",1),us=1.3); box(None,(X+1.9,0,1.3),(.1,7,2.8),mat("ply",1),us=1.3)
    for x in(-1.55,-.35,.85): box(None,(X+x,.79,1.3),(.035,.03,2.6),mat("white"))
    box(None,(X-.92,.785,1.98),(.84,.03,.27),mat("bauleitung")); box(None,(X-1.12,.785,1.52),(.46,.02,.46),mat("plan")); box(None,(X+.28,.785,1.72),(.86,.05,.70),mat("win")); box(None,(X-.12,.785,1.0),(.3,.02,.3),mat("plan"))
    box(None,(X+1.35,.78,1.02),(.80,.05,2.04),mat("white")); box(None,(X+1.06,.74,1.02),(.10,.06,.03),mat("steel"))
    box(None,(X,.02,.37),(.56,.56,.74),mat("front")); box(None,(X,.0,.77),(.70,.70,.05),mat("oak",1),us=.6)   # Schreibtisch, vorn geschlossen
    lathe(None,[(.045,0),(.05,.10)],mat("red"),n=10,loc=(X-.27,-.14,.795)); box(None,(X-.08,-.10,.80),(.24,.32,.012),mat("white"),(0,0,.2)); box(None,(X+.21,.14,.83),(.20,.28,.07),mat("wurst"),(0,0,-.1)); lathe(None,[(.07,0),(.07,.02),(.012,.03),(.012,.34)],mat("dark"),n=10,loc=(X-.18,.22,.795)); lathe(None,[(.11,0),(.05,.12)],mat("red"),n=10,loc=(X-.18,.17,1.09))
DB=None; TU=None; SG=None
def dixi():   # Bauklo: Ursprung vorn Mitte unten; Tuer haengt links
    global DB,TU
    DB=empty(None,(0,.55,0)); k=mat("klo",3); wh=mat("white")
    box(DB,(0,.5,.06),(1.12,1.12,.12),mat("dark")); box(DB,(-.52,.5,1.15),(.05,1.0,2.1),k); box(DB,(.52,.5,1.15),(.05,1.0,2.1),k); box(DB,(0,1.0,1.15),(1.04,.05,2.1),k)
    box(DB,(-.47,.0,1.15),(.12,.06,2.1),k); box(DB,(.47,.0,1.15),(.12,.06,2.1),k); box(DB,(0,0,2.12),(1.0,.06,.16),k); box(DB,(0,.5,2.25),(1.2,1.2,.10),wh); box(DB,(0,.5,2.33),(.8,.8,.08),wh); lathe(DB,[(.05,0),(.05,.35)],mat("dark"),n=8,loc=(.40,.85,2.28))
    box(DB,(0,.75,.40),(.9,.45,.55),mat("white")); lathe(DB,[(.17,0),(.19,.03)],mat("dark"),n=12,loc=(0,.70,.68))
def hof():
    box(None,(0,1.6,-.05),(12,11,.1),mat("sand",1),us=1.4); box(None,(0,6.2,2.6),(9.2,.05,9.2),mat("himmel",1,.55))
    for i in range(7): x=-3.3+i*1.1; box(None,(x,3.2,.62),(1.02,.03,.9),mat("band") if i%2 else mat("white"))
    for x,y,z,r in((-1.25,1.5,.08,.2),(-1.2,1.55,.22,-.1),(-1.3,1.45,.36,.3)): box(None,(x,y,z),(.8,.5,.13),mat("ply",1),(0,0,r))
    lathe(None,[(.75,0),(.55,.22),(.25,.42),(.04,.5)],mat("sand",2),n=11,loc=(1.45,1.7,0))
    dixi()
    X=20; k=mat("kloinnen",1)   # Innenansicht
    box(None,(X,.62,1.2),(1.5,.05,2.4),k); box(None,(X-.62,0,1.2),(.05,2.6,2.4),mat("klo",3)); box(None,(X+.62,0,1.2),(.05,2.6,2.4),mat("klo",3)); box(None,(X,0,2.35),(1.5,2.6,.05),mat("white"))
    box(None,(X+.47,.55,1.17),(.05,.10,.16),mat("steel")); limb(None,(X+.36,.48,1.17),(X+.54,.48,1.17),.028,.028,mat("oak"))   # leere Rolle
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
hof()
al((-2.2,-3.6,4.2),330,2.2,(1,.95,.86),(0,.3,1.1)); al((2.6,-3.0,3.0),110,2.0,(.85,.93,1),(0,.3,1.1)); al((20,-1.1,2.2),17,.6,(1,.95,.85),(20,-.1,1.4))
LI=al((.45,-.55,2.05),9,.5,(1,.88,.70),(.5,.75,1.4))
SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.transmission_bounces=0; c.use_adaptive_sampling=False; c.caustics_reflective=False; c.caustics_refractive=False; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.image_settings.file_format="PNG"; SC.render.image_settings.compression=15; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); br=any(q[0]<=t<=q[1] for q in TJ["drill"]); sn=next((q for q in TJ["snore"] if q[0]<=t<=q[1]),None)
    j=lambda who,g=.026:(g*min(1,e*1.15) if wh==who else 0); i=int(t*12+.5); R=random.Random(i*7+3); sh=lambda g:R.uniform(-g,g); n1=sin(t*2.1); tk=sin(t*7.3)*(1 if wh else 0); bl=1 if (i%31) in(4,5) else 0
    q=.012 if br else 0; C=lambda P,Z,f:cam((P[0]+sh(q),P[1],P[2]+sh(q)),(Z[0]+sh(q*.6),Z[1],Z[2]+sh(q*.6)),f)
    LI.hide_render=False; LI.data.energy=4; ks=0
    def kr(x,y,rz,g=0,**kw):
        z=.03*tk; arm=[((-.37,-.08,.22),(-.31,-.28,.10),{}),((.37,-.08,.22),(.31,-.28,.10),{})]
        if g==1: arm[1]=((.39,-.20,.37+z),(.33,-.40,.57+z*2),{"point":1,"dir":(-.05,-.15,1)})
        if g==2: arm=[((-.42,-.10,.26),(-.46,-.30,.36+z),{"dir":(-.4,-.6,.5)}),((.42,-.10,.26),(.46,-.30,.36-z),{"dir":(.4,-.6,.5)})]
        if g==3: arm[0]=((-.40,-.14,.30),(-.19,-.17,.62),{"dir":(.1,0,1)})
        if g==5: arm=[((-.32,-.12,.24),(-.21,-.31,.36),{"dir":(.1,-.2,1)}),((.32,-.12,.24),(.21,-.31,.36),{"dir":(-.1,-.2,1)})]
        if g==4: arm=[((-.42,.0,.22),(-.24,-.18,.10),{"dir":(1,0,0)}),((.42,.0,.22),(.24,-.18,.10),{"dir":(-1,0,0)})]
        if g==5: arm[1]=((.38,-.22,.40),(.30,-.36-.10*ks,.62),{"dir":(-.1,-.5,.9)})
        m=man("krause",(x,y),rz,arm,bob=.006*n1,**kw)
        if g==3: box(m[1],(-.165,-.13,.74),(.035,.09,.17),mat("dark"),(0,.12,0))
        return m
    def lady(x,y,rz,g=0,**kw):
        arm=[((-.24,-.10,.24),(-.05,-.25,.27+.01*n1),{"dir":(.5,0,.8)}),((.24,-.10,.24),(.05,-.25,.27+.01*n1),{"dir":(-.5,0,.8)})]
        if g==3: arm=[((-.32,-.12,.30),(-.165,-.15,.60),{"dir":(.1,0,1)}),((.24,-.10,.24),(.04,-.24,.22),{"dir":(-1,0,.2)})]
        if g==4: arm=[((-.27,-.12,.22),(-.055,-.30,.30+.006*n1),{"dir":(.35,-.2,.9)}),((.27,-.12,.22),(.055,-.30,.27+.012*sin(t*19)),{"dir":(-.35,-.2,.9)})]
        if g==1: arm[1]=((.31,-.17,.34),(.26,-.36,.50+.03*tk),{"point":1,"dir":(-.05,-.15,1)})
        m=man("kundin",(x,y),rz,arm,bob=.005*n1,**kw)
        if g==3: box(m[1],(-.140,-.115,.73),(.03,.08,.16),mat("red"),(0,.12,0))
        if g==4: box(m[1],(-.02,-.335,.35),(.17,.014,.23),mat("white"),(-.75,0,0)); box(m[1],(-.02,-.262,.425),(.17,.022,.02),mat("red"),(-.75,0,0)); limb(m[1],(.055,-.335,.40+.012*sin(t*19)),(.085,-.30,.50+.012*sin(t*19)),.008,.008,mat("dark"))
        if g==5: box(m[1],(0,-.32,.42),(.44,.012,.34),mat("zeitung"),(-.25,0,0))
    def mk(x,y,rz,g=0,**kw):
        z=.03*tk; arm=[((-.29,-.08,.22),(-.22,-.27,.16+z),{"dir":(.3,-.6,.6)}),((.29,-.08,.22),(.22,-.27,.16-z),{"dir":(-.3,-.6,.6)})]
        if g==1: arm[1]=((.36,-.04,.42),(.40,.02,.70+z),{"point":1,"dir":(.25,.35,1)})
        if g==2: arm=[((-.36,-.06,.30),(-.40,-.20,.52+z),{"dir":(-.3,-.3,1)}),((.36,-.06,.30),(.40,-.20,.52-z),{"dir":(.3,-.3,1)})]
        return man("marek",(x,y),rz,arm,bob=.006*n1,**kw)
    def az(x,y,rz,g=0,**kw):
        z=.03*tk; ner=.012*sin(t*8.5)
        arm=[((-.25,-.09,.22),(-.07,-.27,.20+ner),{"dir":(.6,-.2,.6)}),((.25,-.09,.22),(.07,-.27,.20-ner),{"dir":(-.6,-.2,.6)})]   # nervoes: knetet die Haende
        if g==1: arm[1]=((.33,-.06,.40),(.24,-.20,.72+z),{"dir":(-.3,-.1,1)})   # meldet sich
        if g==2: arm=[((-.33,-.08,.26),(-.36,-.26,.40+z),{"dir":(-.4,-.4,.7)}),((.33,-.08,.26),(.36,-.26,.40-z),{"dir":(.4,-.4,.7)})]   # Schulterzucken
        if g==3: arm=[((-.27,-.12,.20),(-.20,-.36,.16),{"dir":(.2,-1,0)}),((.27,-.12,.20),(.20,-.36,.16),{"dir":(-.2,-1,0)})]
        m_=man("azubi",(x,y),rz,arm,bob=.008*sin(t*4),**kw)
        if g==3:
            box(m_[1],(0,-.37,.27),(.40,.30,.26),mat("karton")); box(m_[1],(0,-.525,.33),(.20,.006,.11),mat("luft"))
        return m_
    # ---------- Hof mit Klo ----------
    of=1.75 if k.get("offen") else 0; DB.location=(0,.55,0); DB.rotation_euler=(0,0,0)
    if k.get("wackel"): DB.rotation_euler=(.02*sin(u*23),.045*sin(u*17),0); q+=.006
    if k.get("kipp"): DB.rotation_euler=(0,.05+.11*abs(sin(u*5)),0)
    if k.get("kran"):
        h_=1.0*ez(u*.9); DB.location=(.10*sin(u*4)*h_,.55,h_); DB.rotation_euler=(0,.10*sin(u*4+.6)*h_,0); limb(DB,(0,.5,2.3),(0,.5,7),.025,.025,mat("dark")); limb(DB,(-.5,.5,2.3),(0,.5,3.0),.018,.018,mat("dark")); limb(DB,(.5,.5,2.3),(0,.5,3.0),.018,.018,mat("dark"))
    tu=empty(DB,(-.41,-.02,1.09)); tu.rotation_euler=(0,0,-of); box(tu,(.41,0,0),(.82,.05,1.94),mat("klotuer")); box(tu,(.66,-.03,.0),(.24,.02,.085),mat("frei" if k.get("offen") or k.get("frei") else "besetzt")); box(tu,(.74,-.05,-.12),(.05,.06,.12),mat("steel"))
    def stink(x,y,n=16):
        for i_ in range(n):
            f_=(t*.45+i_/n)%1; r_=.016+.042*f_; lathe(None,[(r_*.5,-r_*.8),(r_,-r_*.2),(r_*.85,r_*.5),(r_*.3,r_*.9)],mat("stink"),n=7,loc=(x+.42*sin(i_*2.4)+.08*sin(t*3+i_),y+.12*cos(i_*1.7),.75+1.35*f_))
    if s=="hof":
        w_=k.get("wer","KZ"); zu=k.get("zu",1)
        if "K" in w_: kr(-.52,-.42,.55 if zu else .15,k.get("gk",4),hrot=(.03+.05*tk-(.18 if k.get("kran") else 0),0,.35 if zu else .1),jaw=j("K"),blink=bl,anger=k.get("an",.5))
        if "Z" in w_: az(.56+.012*sin(t*15),-.40,-.45 if zu else -.1,k.get("gz",0),hrot=(.04-(.2 if k.get("kran") else 0),.05*sin(t*7),-.3 if zu else 0),jaw=j("Z",.024),blink=bl)
        if "M" in w_: mk(.02,.12,0,k.get("gm",0),hrot=(.03,0,0),jaw=j("M"),blink=bl); stink(.0,.45)
        C((0,-4.15+.15*p,1.42),(0,.3,1.30+(.25*ez(u*.9) if k.get("kran") else 0)),43)
    elif s=="tuer": C((.10,-1.15+.18*p,1.42),(.14,.55,1.27),40)
    elif s=="spalt":   # Blatt wird unter der Tuer durchgeschoben
        v_=ez((u-.35)*1.6); box(None,(.05,-.12+.62*v_,.135),(.46,.36,.006),mat("schleif" if k.get("blatt")=="s" else "bplan")); hy=-.12+.62*v_-.20
        limb(None,(.62,-.75,.75),(.16,hy-.05,.19),.055,.045,mat("sleeveA")); hand(empty(None,(0,0,0)),(.15,hy,.17),Vector((-.1,1,-.1)),mat("handF"),False,1); C((-.10,-1.15+.1*p,1.25),(.04,.15,.16),42)
    elif s=="eimer":
        lathe(None,[(.15,0),(.20,.34),(.215,.35)],mat("dark"),n=14,loc=(.15,-.6,0)); lathe(None,[(.012,0),(.185,.005)],mat("sand",2),n=14,loc=(.15,-.6,.24))
        box(None,(.12,-.62,.40),(.30,.012,.24),mat("bplan"),(-.35,.35,.2)); box(None,(.21,-.55,.36),(.20,.012,.18),mat("bplan"),(-.2,-.6,-.5)); C((.10,-1.75+.18*p,.98),(.15,-.6,.27),36)
    elif s=="kh":
        y=1 if k.get("yell") else 0; kr(-.45,-.45,.12,1 if y else k.get("g",4),hrot=(.05-.10*e*y+.05*tk+(.12*sin(u*7) if k.get("nick") else 0),.04*tk,(.38*sin(min(u,1.6)*3.9) if k.get("look") and wh!="K" else 0)+(.12*sin(u*9) if k.get("nein") else 0)-.1),jaw=j("K",.034 if y else .026),anger=1. if y else k.get("an",.3),blink=bl*(not y)); C((-.17,-1.9+(.12+.2*y)*p,1.22),(-.42,-.4,1.50),42)
    elif s=="zh":
        x_=.022*sin(t*13)*(0 if k.get("ruhig") else 1); az(.62+x_,-.45,-.08+x_*2,k.get("g",0),hrot=(.05*tk+.05,.07*sin(t*5.2),.05+.09*sin(t*1.9)),jaw=j("Z",.024),blink=1 if (i%19) in(4,5) else 0); C((.46,-1.82+(.10+.22*(k.get("zoom") or 0))*p,1.30),(.60,-.4,1.44),43)
    elif s=="innen":
        B=20; w2=.05*sin(u*17) if k.get("wackel") else 0; q+=.012 if k.get("wackel") else 0
        mk(B-.03,-.05,.04+w2,k.get("g",0),hrot=(.03+.06*tk-(.14 if k.get("druck") else 0),.05*tk+w2,(.14*sin(u*7) if k.get("nein") else .10*n1)),jaw=j("M",.030),blink=1 if k.get("druck") and wh!="M" else bl); C((B+.10,-1.42+.12*p,1.30),(B+.02,0,1.45),47)
    elif s=="mh":
        mk(.12,-.30,.05,k.get("g",0),hrot=(.03+.06*tk,.05*tk,(.14*sin(u*7) if k.get("nein") else .10*n1)),jaw=j("M",.030),blink=bl); 
        if k.get("offen"): stink(.1,.35)
        C((.26,-1.75+(.14+.2*(k.get("zoom") or 0))*p,1.30),(.16,-.3,1.50),46)
def render(t,path): frame(t); SC.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
