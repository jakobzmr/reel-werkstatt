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
KAP={}   # bewegliche Bauteile
def baum():
    # 0: Rohbau
    box(None,(0,1.6,-.05),(12,11,.1),mat("sand",1),us=1.4)
    for f in("himmel","abend"): KAP[f]=box(None,(0,6.2,2.6),(9.2,.05,9.2),mat(f,1,.55))
    box(None,(0,2.2,.55),(4.6,.2,1.2),mat("ziegel",1),us=.9); box(None,(-1.7,2.2,1.6),(1.2,.2,1.0),mat("ziegel",1),us=.9); box(None,(1.75,2.2,1.4),(1.1,.2,.7),mat("ziegel",1),us=.9)
    for x in(-1.45,1.45): box(None,(x,.05,1.0),(.16,.16,2.0),mat("ply",1))
    lathe(None,[(.75,0),(.55,.22),(.25,.42),(.04,.5)],mat("sand",2),n=11,loc=(1.5,1.4,0))
    # 20: halbfertiges Zimmer
    X=20; box(None,(X,0,-.05),(5,7,.1),mat("floor",1),us=1.6); box(None,(X-1.05,.95,1.35),(1.9,.1,2.8),mat("tapete",1),us=.55); box(None,(X+.95,.95,1.35),(2.1,.1,2.8),mat("wall",1),us=1.2); box(None,(X,0,2.62),(5,7,.1),mat("ceil",1),us=1.)
    for q in(-1,1): box(None,(X+q*1.75,0,1.3),(.1,7,2.8),mat("wall",1),us=1.2)
    for q in(-1,1): limb(None,(X+1.10+q*.17,.62,0),(X+1.10+q*.12,.80,2.1),.022,.022,mat("oak"))
    for z in(.35,.7,1.05,1.4,1.75): box(None,(X+1.10,.62+z*.085,z),(.32,.05,.03),mat("oak"))
    lathe(None,[(.12,0),(.15,.24)],mat("white"),n=12,loc=(X-.95,.35,0)); lathe(None,[(.07,0),(.07,.5)],mat("tapete",2),n=12,loc=(X-.55,.62,0))
    # 40: Wohnzimmer
    X=40; box(None,(X,1.5,-.06),(9,10,.1),mat("sand",1),us=1.4); box(None,(X,6.2,2.6),(9.2,.05,9.2),mat("himmel",1,.55)); box(None,(X,0,-.05),(3.5,4,.12),mat("oak",1),us=1.3)
    w=KAP["wand"]=empty(None,(X,.95,0)); box(w,(0,0,1.35),(3.6,.1,2.8),mat("tapete",1),us=.55); box(w,(-.98,-.07,1.75),(.62,.04,.46),mat("gemaelde")); box(w,(.98,-.07,1.62),(.62,.05,.74),mat("win"))
    for q,n_ in((-1,"li"),(1,"re")): KAP[n_]=e=empty(None,(X+q*1.72,0,0)); box(e,(0,0,1.35),(.1,3.8,2.8),mat("tapete",1),us=.55)
    d=KAP["decke"]=empty(None,(X,0,2.68)); box(d,(0,0,0),(3.6,4,.12),mat("white"))
    s=KAP["sofa"]=empty(None,(X-1.02,.55,0)); box(s,(0,0,.26),(.95,.5,.32),mat("sofa",1)); box(s,(0,.22,.58),(.95,.14,.46),mat("sofa",1)); box(s,(-.46,0,.42),(.12,.52,.36),mat("sofa",1)); box(s,(.46,0,.42),(.12,.52,.36),mat("sofa",1))
    # 60: Truemmer
    X=60; box(None,(X,1.6,-.05),(12,11,.1),mat("sand",1),us=1.4); box(None,(X,6.2,2.6),(9.2,.05,9.2),mat("himmel",1,.55)); R=random.Random(6)
    for i in range(46):
        r=R.uniform(0,1); an=R.uniform(0,6.28); m_=R.choice(["ziegel","tapete","ziegel","white","ply"]); z_=(1-r)*.75; box(None,(X+r*1.75*cos(an),1.55+r*.75*sin(an),z_+.08),(R.uniform(.25,.65),R.uniform(.18,.5),R.uniform(.06,.2)),mat(m_,1),(R.uniform(-.6,.6),R.uniform(-.6,.6),R.uniform(0,3)),us=.8)
    box(None,(X-.75,1.15,.55),(.62,.04,.46),mat("gemaelde"),(-.5,.5,.2)); box(None,(X+.6,1.2,.45),(.9,.14,.40),mat("sofa",1),(.3,.6,.3))
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
baum()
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
    # ---------- Halt mal kurz ----------
    o=k.get("o",0); st=k.get("st",0); ab=k.get("abend",0); KAP["himmel"].hide_render=bool(ab); KAP["abend"].hide_render=not ab
    al((o-1.6,-3.2,3.4 if o in(0,60) else 2.45),(230 if o in(0,60) else 150)*(.55 if ab else 1),1.6,(1,.62,.42) if ab else (1,.94,.85),(o,.3,1.2)); al((o+1.55,-2.4,2.6 if o in(0,60) else 2.3),(95 if o in(0,60) else 80)*(.8 if ab else 1),1.2,(.62,.68,1) if ab else (.85,.93,1),(o,.3,1.2))
    kr_=k.get("krach"); f=max(0,u-kr_) if kr_ is not None else 0; fz=min(1,f*1.6)**2
    for n_,v_ in(("wand",0),("decke",0),("li",0),("re",0)): KAP[n_].rotation_euler=(0,0,0)
    KAP["decke"].location=(40,0,2.68)
    if kr_ is not None:
        KAP["wand"].rotation_euler=(-1.5*fz,0,0); KAP["li"].rotation_euler=(0,-1.5*fz,0); KAP["re"].rotation_euler=(0,1.5*fz,0); KAP["decke"].location=(40,.55*fz,2.68-2.36*fz); KAP["decke"].rotation_euler=(-.07*fz,.05*fz,0)
        if f>0: q+=.035*max(0,1-f*.8)
    def haarig(h,mt,L,bw=1.):   # Bart aus kleinen Zotteln
        RR=random.Random(5); wd=h["w"]; n_=int(26+L*150)
        for i_ in range(n_):
            v_=RR.random(); z_=-.088-L*v_; br=wd*.72*(1-.72*v_)*bw; x_=RR.uniform(-1,1)*br; y_=-.030-.035*(1-(x_/max(br,.01))**2)-.02*v_-max(0,L*v_-.10)*.42+RR.uniform(-.010,.010); r_=RR.uniform(.020,.031); lathe(h,[(r_*.3,-r_*1.9),(r_,-r_*.3),(r_*.9,r_*.6),(r_*.3,r_*1.1)],mat(mt),n=6,loc=(x_,y_,z_),rot=(RR.uniform(-.3,.3),x_*2,0))
    def balken(x,y,z,rz=0,sc=1): box(None,(x,y,z),(3.1*sc,.17,.15),mat("oak",1),(0,rz,0),us=.6)
    def halter(jw,**kw):
        zi=.006*sin(t*19)*(1 if st<5 else 1.6); lo=k.get("los"); w_=ez((u-lo)*4) if lo is not None else 0
        ar=[]
        for q_ in(-1,1):
            e1=Vector((q_*.33,-.05,.77)).lerp(Vector((q_*.33,-.08,.24)),w_); h1=Vector((q_*.265,-.06,1.045+zi)).lerp(Vector((q_*.25,-.27,.18)),w_); ar.append((tuple(e1),tuple(h1),{"dir":(-q_*.1,-.1,1)}))
        m=man("marek",(o,0),k.get("rz",0),ar,bob=.004*n1+zi*.4,hrot=(.03+.05*tk-(.10 if k.get("hoch") else 0),.05*tk,k.get("dreh",0)+.08*n1),jaw=jw,blink=bl); h=m[2]; b=m[1]
        if kr_ is None: balken(o,-.05,2.02+zi)
        elif f<=0: balken(o,-.05,2.02)
        else: balken(o+.2,-.55,max(.1,2.02-4*f*f),.25*fz)
        if o==0 and kr_ is None:
            for i_ in range(5): box(None,(o-1.2+i_*.6,-.02,2.17),(.56,.24,.13),mat("ziegel",1),us=.9)
            for i_ in range(4): box(None,(o-.9+i_*.6,-.02,2.31),(.56,.24,.13),mat("ziegel",1),us=.9)
        if st==1:
            v=empty(b,(.325,-.17,.79)); g_=.014*abs(sin(t*7)); lathe(v,[(.05,-.02),(.105,.0),(.12,.04),(.095,.05),(.06,.02)],mat("nest"),n=11); lathe(v,[(.02,0),(.062,.03),(.068,.065),(.04,.11),(.01,.12)],mat("gold"),n=9,loc=(0,0,.01+g_)); lathe(v,[(.015,0),(.046,.026),(.044,.062),(.010,.085)],mat("gold"),n=9,loc=(0,-.02,.115+g_)); limb(v,(0,-.055,.155+g_),(0,-.10,.148+g_),.014,.003,mat("red"))
            for q_ in(-1,1): box(v,(q_*.022,-.060,.172+g_),(.013,.013,.013),mat("dark"))
        if st==2:   # ueberklebt
            box(b,(0,-.205,.13),(.50,.012,.86),mat("tapete",1),(.02,0,0),us=.55); box(b,(.0,-.235,.565),(.50,.06,.012),mat("tapete",1),(-.6,0,0),us=.55); box(b,(-.36,-.12,.72),(.13,.012,.30),mat("tapete",1),(0,.1,0),us=.55)
        if st==3:
            for i_ in range(58):
                a_=i_*.52; z_=-.50+i_*.0185; r_=.265 if z_>-.05 else .245; c_=["red","gold","blau","gruen"][i_%4]; an_=sin(t*6+i_*1.7)>-.2; lathe(b,[(.006,-.022),(.021,-.004),(.017,.016),(.005,.024)],mat(c_,1,2.2 if an_ else .25),n=7,loc=(r_*sin(a_),-(r_*.86)*cos(a_)-.01,z_))
                b_=(i_+1)*.52; r2=.265 if z_+.0185>-.05 else .245; limb(b,(r_*sin(a_),-r_*.86*cos(a_),z_+.012),(r2*sin(b_),-r2*.86*cos(b_),z_+.0305),.006,.006,mat("gruen"))
            for q_ in(-1,1): lathe(b,[(.01,-.05),(.042,-.02),(.042,.02),(.01,.05)],mat("red" if q_>0 else "gold"),n=10,loc=(q_*.33,-.10,.66)); limb(b,(q_*.33,-.10,.71),(q_*.33,-.06,.76),.004,.004,mat("dark"))
            tz=h["top"]; R_=h["w"]*1.06; hu=empty(h,(0,.085,tz*.55)); lathe(hu,[(R_,0),(R_*1.02,.05)],mat("white"),n=12); lathe(hu,[(R_*.96,.05),(R_*.75,.13),(R_*.4,.20),(.02,.25)],mat("red"),n=12); lathe(hu,[(.01,-.03),(.032,0),(.01,.03)],mat("white"),n=8,loc=(.0,0,.27))
            for x_,c_,s_ in((-.52,"red",.24),(.50,"blau",.20),(.30,"gold",.15)): box(None,(o+x_,-.42,s_/2),(s_,s_,s_),mat(c_)); box(None,(o+x_,-.42,s_/2),(s_*1.02,.05,s_*1.02),mat("white")); box(None,(o+x_,-.42,s_/2),(.05,s_*1.02,s_*1.02),mat("white"))
        if st==4: haarig(h,"bartb",.05)
        if st==5: haarig(h,"bartg",.42)
        if st==4: lathe(None,[(.10,0),(.13,.16)],mat("red"),n=10,loc=(o+.85,-.05,2.10)); [lathe(None,[(.03,-.05),(.06,0),(.02,.07)],mat("gruen"),n=7,loc=(o+.85+.09*cos(i_),-.05+.07*sin(i_),2.32+.03*(i_%3))) for i_ in range(7)]
        return m
    def alt_z(m):
        h=m[2]; haarig(h,"bartz",.16); R_=h["w"]*1.2; hu=empty(h,(0,.085,h["top"]*.62)); lathe(hu,[(R_*1.02,0),(R_,.05),(R_*.88,.10),(R_*.6,.145),(R_*.2,.165)],mat("blau"),1,1.12,n=12); lathe(hu,[(R_*1.1,-.008),(R_*1.1,.008)],mat("blau"),1,1.18,n=12)
    def alt_k(m,x,y,rz):
        haarig(m[2],"bartg",.30); e_=empty(None,(x,y,0),rz)
        for q_ in(-1,1): limb(e_,(q_*.25,-.50,.06),(q_*.25,-.40,.92),.018,.018,mat("steel")); limb(e_,(q_*.25,-.12,.06),(q_*.25,-.38,.80),.018,.018,mat("steel")); limb(e_,(q_*.25,-.42,.92),(q_*.25,-.24,.96),.022,.022,mat("dark")); [lathe(e_,[(.055,-.02),(.055,.02)],mat("dark"),n=10,loc=(q_*.25,y_,.055),rot=(0,pi/2,0)) for y_ in(-.50,-.12)]
        box(e_,(0,-.44,.55),(.46,.16,.20),mat("steel"))
    def K_(x,y,rz,yell=0,**kw):
        al_=k.get("alt"); g_=1 if yell else k.get("gk",4)
        m=kr(x,y,rz,g_ if not al_ or yell else 0,hrot=(.05-.10*e*yell+.05*tk,.04*tk,kw.get("hz",0)+(.12*sin(u*9) if k.get("nein") else 0)),jaw=j("K",.034 if yell else .026),anger=1. if yell else k.get("an",.3),blink=bl*(not yell))
        if al_: alt_k(m,x,y,rz)
    def Z_(x,y,rz,**kw):
        m=az(x,y,rz,k.get("gz",0),hrot=(.04+.05*tk,.05*sin(t*5),kw.get("hz",0)+.06*sin(t*1.9)),jaw=j("Z",.024),blink=1 if (i%19) in(4,5) else 0)
        if k.get("meister"): alt_z(m)
    def staubig(n):
        RR=random.Random(3); g_=min(1,f*1.4)
        for i_ in range(n):
            an=RR.uniform(0,6.28); d_=RR.uniform(.2,1.9)*g_; r_=RR.uniform(.05,.16)*g_*max(.05,1.25-.62*f); lathe(None,[(r_*.4,-r_*.8),(r_,-r_*.2),(r_*.85,r_*.5),(r_*.3,r_*.9)],mat("staub"),n=8,loc=(o+d_*cos(an),.35+d_*.8*sin(an),RR.uniform(.05,1.5)*g_))
    WX={"K":-.72,"Z":.74,"F":.74}
    if s=="weit":
        w_=k.get("wer","M"); lf=k.get("lauf",""); go=2.4*max(0,u-.05)**1.3
        if "M" in w_: halter(j("M"))
        if "K" in w_:
            if "K" in lf: K_(o-.72-go,-.35,-1.3,hz=0)
            else: K_(o-.62,-.42,.55 if not k.get("kv") else .2,hz=.3 if not k.get("kv") else 0)
        if "Z" in w_: Z_(o+k.get("zx",.62),-.42,-.55,hz=-.3)
        if "F" in w_: lady(o+k.get("fx",.62),-.45,-.6,k.get("gf",0),hrot=(-.05+.04*tk,.05,-.25),jaw=j("F",.022),blink=bl)
        if kr_ is not None and f>.15: staubig(70)
        C((o,-4.35+.18*p,1.45),(o,.3,1.36),45)
    elif s=="mg": halter(j("M",.030)); C((o+.16,-1.95+(.14+.25*(k.get("zoom") or 0))*p,1.44),(o+.02,-.1,1.63),50)
    elif s=="mt":
        mm=mk(o,-.30,.05,k.get("g",0),hrot=(.03+.06*tk,.05*tk,(.14*sin(u*7) if k.get("nein") else .10*n1)),jaw=j("M",.030),blink=bl); 
        if st==5: haarig(mm[2],"bartg",.42)
        C((o+.14,-1.80+.14*p,1.30),(o+.03,-.3,1.50),46)
    elif s=="kg": y=1 if k.get("yell") else 0; K_(o-.45,-.55,.12,y,hz=-.1); C((o-.17,-2.0+(.12+.2*y)*p,1.24),(o-.42,-.5,1.48),43)
    elif s=="zg": Z_(o+.62,-.45,-.08,hz=.05); C((o+.46,-1.85+(.10+.22*(k.get("zoom") or 0))*p,1.30),(o+.60,-.4,1.44),43)
    elif s=="fg": lady(o+.62,-.45,-.12,k.get("gf",0),hrot=(.05*tk,.05*sin(t*3),.07*sin(t*2)),jaw=j("F",.024),blink=bl); C((o+.46,-1.75+(.10+.2*(k.get("zoom") or 0))*p,1.22),(o+.60,-.4,1.30),41)
def render(t,path): frame(t); SC.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
