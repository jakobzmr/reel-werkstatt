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
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
room(); buero()
for X in(0,): al((X-1.2,-2.2,2.5),66,1.0,(1,.93,.82),(X,.2,1.1)); al((X+1.5,-1.4,2.45),34,.8,(.85,.92,1),(X,.2,1.1))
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
    if s in("pfusch","werk","schild","trio","kr","mk","lady","blatt","zeitung","az","drei","karton","rechnung"):
        ff=k.get("fall"); f=max(0,u-ff) if ff is not None else 0; wob=.05*sin(t*5)+(sh(.05) if ff is not None and 0<=ff-u<.35 else 0)
        if k.get("ab"): f=9
        z0=1.63; dz=min(4.9*f*f,.66); dn=dz>=.66; h_=empty(None,(.115,.655-.10*min(1,f*3),z0-dz)); h_.rotation_euler=(-1.35*min(1,f*2.6),.17+.30+wob*(f==0),-.55*(f==0)); box(h_,(.20,-.01,.29),(.42,.02,.60),mat("front")); box(h_,(.36,-.03,.10),(.018,.03,.12),mat("dark"))
        if s=="schild" or ff is not None or k.get("ab"): box(CB,(.235,-.180,.06),(.32,.012,.16),mat("schild"),(0,-.10,0))
        if dn and f<.6: q+=.03*max(0,1-(f-.36)*4)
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
    if s in("pfusch","blatt","zeitung"): C((.46,-1.10+.22*ez(p),1.52),(.50,.7,1.74),46)
    elif s=="schild": z_=ez(u*2.2); C((.70,-.62+.50*z_,1.76),(.735,.7,1.87),44)
    elif s=="werk":
        kr(-.20,-.05,1.25,1 if k.get("zeig") else 4,hrot=(-.16+.05*tk,0,.30+.06*sin(t*3)),jaw=j("K"),blink=bl,anger=.8); lady(1.10,-.10,-.9,0,hrot=(0,0,-.1),jaw=j("F",.022),blink=bl); C((.46,-3.42+.15*p,1.36),(.46,.2,1.40),53)
    elif s=="trio":
        kr(-.13,-.30,.18,4,hrot=(.03,0,-.45*ez(u*1.6-1.0)+(.45*ez(u*1.6-2.0) if u>1.2 else 0)),jaw=0,blink=1 if 9<=int(u*12)<=10 else 0,anger=.0); mk(.50,.02,0,0,hrot=(.05,0,.55*ez(u*1.6-.9)),blink=1 if 14<=int(u*12)<=15 else 0); lady(1.05,-.30,-.18,{1:4,2:5}.get(k.get("h"),0),hrot=(0,0,-.05),blink=0); C((.43,-3.50+.30*p,1.40),(.43,0,1.36),51)
    elif s=="kr":
        y=1 if k.get("yell") else 0; lk=k.get("look"); kr(-.45,-.35,.12,1 if y else 4,hrot=(.05-.10*e*y+.05*tk-(.13 if k.get("auf") else 0)+(.12*sin(u*7) if k.get("nick") else 0),.04*tk,(.38*sin(min(u,1.6)*3.9) if lk and wh!="K" else 0)+(.12*sin(u*9) if k.get("nein") else 0)-.1),jaw=j("K",.034 if y else .026),anger=1.0 if y else k.get("an",.3),blink=bl*(not y)); C((-.17,-1.8+(.12+.2*y)*p,1.22),(-.42,-.3,1.50),42)
    elif s=="mk": mk(.18,-.35,.10,k.get("g",0),hrot=(.03+.06*tk-(.10 if k.get("g")==1 else 0),.05*tk,(.14*sin(u*7) if k.get("nein") else .10*n1)),jaw=j("M",.030),blink=bl); C((.36,-1.75+.14*p,1.30),(.24,-.3,1.50),44)
    elif s=="lady": lady(1.15,-.35,-.15,1 if k.get("zeig") else {1:4,2:5}.get(k.get("h"),0),hrot=(.04*tk+(.09 if k.get("h") and wh!="F" else 0),.06,.06*n1),jaw=j("F",.022),blink=bl); C((.95,-1.60+(.08+.25*(k.get("zoom") or 0))*p,1.24),(1.12,-.3,1.31),40)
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
    if s in("drei","karton","rechnung"):
        w_=k.get("wer","KMZ"); lf=k.get("lauf",""); go=2.6*max(0,u-.12)**1.4
        def pos(c_,x): return x+(go if c_ in lf else 0)
        hop=lambda c_:.05*abs(sin(u*13)) if c_ in lf else 0
        if "K" in w_: kr(pos("K",-.16),-.30,.16+(1.2 if "K" in lf else 0),k.get("gk",4),hrot=(.03+.05*tk-hop("K"),0,.15 if "Z" in w_ else .1),jaw=j("K"),blink=bl,anger=k.get("an",.2))
        if "M" in w_: mk(pos("M",.42),.10,(1.2 if "M" in lf else .05),0,hrot=(.03-hop("M"),0,.25 if "Z" in w_ else -.35),jaw=j("M"),blink=bl)
        if "Z" in w_: az(pos("Z",.98),-.32,(1.4 if "Z" in lf else -.2),k.get("gz",0),hrot=(.04-hop("Z"),.04*sin(t*3),-.25 if "Z" not in lf else 0),jaw=j("Z",.024),blink=bl)
        if s=="karton":
            o_=(.10,-.75,1.02); ct=mat("karton")
            for p_,z_ in(((0,0,0),(.42,.42,.015)),((-.21,0,.15),(.015,.42,.30)),((.21,0,.15),(.015,.42,.30)),((0,-.21,.15),(.42,.015,.30)),((0,.21,.15),(.42,.015,.30))): box(None,tuple(a_+b_ for a_,b_ in zip(o_,p_)),z_,ct)
            for sx in(-1,1): box(None,(o_[0]+sx*.29,o_[1],o_[2]+.33),(.18,.42,.012),ct,(0,-sx*.45,0))
            box(None,(o_[0],o_[1]+.06,o_[2]+.014),(.24,.16,.006),mat("luft")); al((o_[0],o_[1]-.5,2.3),14,.5,(1,.95,.85),o_).name="tmp"
            C((o_[0],o_[1]-.62+.10*p,2.02-.10*p),(o_[0],o_[1]+.02,1.08),46)
        else: C((.42,-3.55+.12*p,1.40),(.42,0,1.36),50)
    elif s=="az": az(1.12,-.35,-.08,k.get("g",0),hrot=(.05*tk+(.10*sin(u*8) if k.get("nick") else 0),.05*sin(t*2.6),.05+.09*sin(t*1.9)),jaw=j("Z",.024),blink=1 if (i%19) in(4,5) else 0); C((.96,-1.72+(.10+.22*(k.get("zoom") or 0))*p,1.30),(1.10,-.3,1.44),43)
    B=20; bl2=lambda *z:1 if int(u*12) in z else 0
    if s in("bw","unter","bogen"):
        dr=k.get("rums") is not None and 0<=u-k["rums"]<.3; q+=.02 if dr else 0
        kr(B-.60,-.02,.95,k.get("g",4),hrot=((.34 if s=="unter" else .02)+.05*tk,0,.18+.05*sin(t*3)),jaw=j("K"),blink=bl,anger=k.get("an",.3))
        if s!="unter": mk(B+.60,-.02,-.85,k.get("gm",0),hrot=(.03+.05*tk,0,-.18),jaw=j("M"),blink=bl)
        else:
            z=.16*ez((u-k.get("arm",9))*3.5)
            if z>.01: limb(None,(B+.17,.42,.60),(B+.17,.42,.90+z),.05,.045,mat("handM")); hand(empty(None,(0,0,0)),(B+.17,.42,.91+z),Vector((0,0,1)),mat("handM"),False,1); limb(None,(B+.13,.36,1.00+z),(B+.25,.36,1.20+z),.012,.012,mat("red"))
        C((B,-3.35+.12*p,1.40),(B-.02,.2,1.20),43)
    elif s=="bk":
        y=1 if k.get("yell") else 0; kr(B-.75,-.30,.12,k.get("g",1 if y else 4),hrot=(.05-.10*e*y+.05*tk+(.30*ez(u*2.5) if k.get("runter") else 0)+(.10*ez(u*1.5-.4) if k.get("stumm") else 0),.04*tk,-.1+(.13*sin(u*6) if k.get("nein") else 0)),jaw=j("K",.034 if y else .026),anger=1. if y else k.get("an",.3),blink=(bl2(5,6,12,13) if k.get("stumm") else bl*(not y))); C((B-.47,-1.75+(.10+.2*y+(.35 if k.get("stumm") else 0))*p,1.22),(B-.72,-.25,1.50),42)
    elif s=="bm": mk(B+.30,-.35,-.05,k.get("g",0),hrot=(.03+.06*tk-(.08 if k.get("g")==1 else 0),.05*tk,(.14*sin(u*7) if k.get("nein") else .10*n1)),jaw=j("M",.030),blink=bl); C((B+.22,-1.75+(.14+.2*(k.get("zoom") or 0))*p,1.30),(B+.30,-.3,1.50),44)
    elif s=="bf": lady(B+1.12,-.10,-.12,k.get("g",0),hrot=(.05*tk,.05*sin(t*9),.07*sin(t*5)),jaw=j("F",.024),blink=bl); C((B+.98,-1.42+.25*p,1.24),(B+1.10,-.05,1.29),40)
def render(t,path): frame(t); SC.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
