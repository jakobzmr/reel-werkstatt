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
STY=dict(krause=dict(w=.255,sl="shirtK",sr=2,pt="pantsK",hd="handK",to="torsoK",hw=.25,d=.74),marek=dict(w=.205,sl="grey",sr=1,pt="denim",hd="handM",to="torsoM",hw=.232,d=.68),kundin=dict(w=.20,sl="sleeveF",sr=1,pt="skirtF",hd="handF",to="torsoF",hw=.215,d=.72,frau=True))
HANG=[((-.30,-.02,.21),(-.29,-.07,-.03),{}),((.30,-.02,.21),(.29,-.07,-.03),{})]
def man(k,loc,rz,arms=HANG,hrot=(0,0,0),blink=0,jaw=0,lean=0,bob=0,anger=0,helm=True,beule=False):
    s=STY[k]; K=k=="krause"; w=s["w"]; r=empty(None,(loc[0],loc[1],0),rz); r.scale=(FRAU if STY[k].get("frau") else 1,)*3; b=empty(r,(0,0,.86+bob)); b.rotation_euler=(lean,0,0); sl=mat(s["sl"],s["sr"]); pt=mat(s["pt"],1.5); hm=mat(s["hd"])
    prof=[(w*.92,-.06),(w*1.12 if K else w*.98,.08),(w*1.14 if K else w*1.0,.20),(w*1.02,.36),(w*.98,.46),(w*.62,.55),(.085,.585)]; lathe(b,prof,mat(s["to"]),1.05,s["d"],n=12)
    lathe(b,[(.082 if K else .072,.54),(.070 if K else .058,.67)],mat("neck_"+k,1),n=8)
    for q in(-1,1):
        hip=(q*w*.5,0,.86); kn=(q*w*.56,-.03,.46); an=(q*w*.56,0,.09); limb(r,hip,kn,.112 if K else .10,.082,pt); limb(r,(kn[0],kn[1],.49),an,.084,.072,pt); box(r,(an[0],-.055,.05),(.105,.27,.10),mat("boot")); box(r,(an[0],-.055,.012),(.112,.285,.024),mat("dark"))
        sh=(q*w,0,.47); el,ha,op=arms[0 if q<0 else 1]; limb(b,sh,el,.078 if K else .07,.058,sl); limb(b,el,ha,.060,.046,sl if k!="marek" else hm); hd=Vector(op["dir"]) if op.get("dir") else Vector(ha)-Vector(el); hand(b,ha,hd,hm,op.get("point",False),-q)
    h=head(b,k,hw=s["hw"],loc=(0,-.045,.775 if K else .765),rot=hrot,blink=blink,jaw=jaw,anger=anger)
    if K and helm:
        t=h["top"]; R=h["w"]*1.13; hl=empty(h,(0,.085,t*.52)); lathe(hl,[(R*1.02,0),(R*1.0,.05),(R*.88,.10),(R*.6,.145),(R*.2,.165)],mat("helm"),1,1.12,n=12); lathe(hl,[(R*1.10,-.008),(R*1.10,.008)],mat("helm"),1,1.18,n=12); box(hl,(0,-R*1.22,-.002),(R*1.3,.09,.014),mat("helm"),(.12,0,0)); box(hl,(0,0,.158),(.045,R*1.35,.022),mat("helm"))
    if beule: lathe(h,[(.03,0),(.026,.018),(.01,.03)],mat("beule"),n=8,loc=(.03,.05,h["top"]-.022))
    return r,b,h
HID=[]
def room():
    box(None,(0,0,-.05),(6,7.4,.1),mat("floor",1),us=1.6); box(None,(0,1.05,1.3),(6,.1,2.8),mat("wall",1),us=1.2); box(None,(-.95,.99,1.17),(2.0,.03,.50),mat("tiles",1),us=1.1); box(None,(1.45,.99,1.17),(1.0,.03,.50),mat("tiles",1),us=1.1); box(None,(1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(-1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(0,0,2.72),(6,7.4,.1),mat("ceil",1),us=1.0)
    for x in(-1.65,-1.1,-.55,1.23,1.70): box(None,(x if x>-.6 or x<-.6 else x,.70,.45),(.54 if x<0 else .46,.56,.80),mat("front"))
    box(None,(-.91,.68,.88),(1.95,.64,.05),mat("oak",1),us=.6); box(None,(1.45,.68,.88),(.98,.64,.05),mat("oak",1),us=.6)
    for x in(1.20,1.68): box(None,(x,.84,1.86),(.46,.30,.62),mat("front"))
    box(None,(-1.05,.985,1.86),(.95,.06,.80),mat("win")); lathe(None,[(.02,0),(.02,.26)],mat("steel"),n=8,loc=(-1.0,.86,.90)); limb(None,(-1.0,.86,1.15),(-1.0,.68,1.17),.02,.018,mat("steel")); box(None,(-1.0,.66,.908),(.46,.40,.012),mat("steel")); lathe(None,[(.05,0),(.055,.10)],mat("red"),n=10,loc=(-.45,.62,.905)); lathe(None,[(.07,0),(.09,.05),(.09,.14),(.05,.18)],mat("steel"),n=10,loc=(1.35,.66,.905))
    for x in(.065,.935): box(None,(x,.71,1.10),(.03,.58,2.20),mat("front"))
    box(None,(.5,.71,2.21),(.90,.58,.03),mat("front")); box(None,(.5,.995,1.10),(.86,.012,2.2),mat("ply",1),us=1.); box(None,(.5,.71,.04),(.86,.58,.06),mat("front")); box(None,(.24,.982,1.86),(.17,.008,.20),mat("foto"),(0,.12,0))
    limb(None,(0,-.2,2.7),(.02,-.2,2.46),.006,.006,mat("dark")); lathe(None,[(.02,0),(.05,.05),(.05,.09),(.02,.13)],mat("white",1,6),n=8,loc=(.02,-.2,2.34))
    X=10; box(None,(X,0,-.05),(5,7,.1),mat("floor",1),us=1.6); box(None,(X,.85,1.3),(5,.1,2.8),mat("hallw",1),us=1.2); box(None,(X,0,2.72),(5,7,.1),mat("ceil",1),us=1.); box(None,(X-.55,.78,1.02),(.95,.05,2.04),mat("buero")); box(None,(X-1.06,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.04,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.55,.78,2.08),(1.1,.09,.08),mat("white"))
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
room()
for X in(0,10): al((X-1.2,-2.2,2.5),62,1.0,(1,.93,.82),(X,.2,1.1)); al((X+1.5,-1.4,2.45),30,.8,(.85,.92,1),(X,.2,1.1))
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
    op=k.get("op",0); op=op[0]+(op[1]-op[0])*ez(p*k.get("sp",1)) if isinstance(op,(list,tuple)) else op; LI.hide_render=op<.05; ks=max(0,sin(u*18)) if k.get("knock") and u<1.05 else 0
    for sd in(0,1):
        a_=(1.95*op+sh(.03 if br and not op else 0)); h_=empty(None,(.08 if not sd else .92,.41,1.13)); h_.rotation_euler[2]=-a_ if not sd else a_; box(h_,(.21 if not sd else -.21,0,0),(.415,.02,2.12),mat("hoch")); box(h_,(.36 if not sd else -.36,-.02,.0),(.018,.03,.16),mat("dark"))
    if op>.03:
        B=bl; hx=-.02+.05*tk
        if k.get("schlaf"): B=1; hx=.16+.04*sin(t*2.6)
        if k.get("blinz"): B=max(bl,1-ez(u*1.3-.2)); hx=.12*B
        ch=k.get("kau"); J=j("M") if wh=="M" else (.012*(.5+.5*sin(t*14)) if ch else .004)
        g=.05*tk; eat=1 if ch else 0
        m=man("marek",(.5,.76),0,[((-.29,-.10,.22),(-.17,-.25,.42+.13*eat+g),{"dir":(.25,-.15,1)}),((.27,-.12,.20),(.10,-.25,.20),{"dir":(-1,0,.1)})],hrot=(hx,.10,.10*sin(t*1.7)),blink=B,jaw=J,bob=.006*n1)
        ws=lathe(m[1],[(.012,-.11),(.026,-.09),(.026,.08),(.012,.10)],mat("wurst"),n=8,loc=(-.12,-.27,.57+.13*eat+g),rot=(0,1.15,.2)); box(m[1],(.03,-.215,.16),(.36,.10,.26),mat("kissen"),(.1,.12,0))
        hd=m[2]; R_=hd["w"]*1.06; hl=empty(hd,(0,.075,hd["top"]*.50)); hl.rotation_euler=(-.12,.10,0); mz=mat("muetze"); lathe(hl,[(R_*1.04,-.01),(R_*1.04,.035)],mat("white"),1,1.14,n=12); lathe(hl,[(R_,.03),(R_*.86,.09),(R_*.55,.15)],mz,1,1.12,n=12); limb(hl,(0,0,.13),(.12,-.01,.20),R_*.60,.035,mz); limb(hl,(.115,-.01,.20),(.185,-.03,.09),.045,.02,mz); lathe(hl,[(.012,-.03),(.032,-.01),(.032,.015),(.012,.035)],mat("white"),n=8,loc=(.19,-.03,.07))
    def kr(x,y,rz,g=0,**kw):
        z=.03*tk; arm=[((-.37,-.08,.22),(-.31,-.28,.10),{}),((.37,-.08,.22),(.31,-.28,.10),{})]
        if g==1: arm[1]=((.39,-.20,.37+z),(.33,-.40,.57+z*2),{"point":1,"dir":(-.05,-.15,1)})
        if g==2: arm=[((-.42,-.10,.26),(-.46,-.30,.36+z),{"dir":(-.4,-.6,.5)}),((.42,-.10,.26),(.46,-.30,.36-z),{"dir":(.4,-.6,.5)})]
        if g==3: arm[0]=((-.40,-.14,.30),(-.19,-.17,.62),{"dir":(.1,0,1)})
        if g==4: arm=[((-.42,.0,.22),(-.24,-.18,.10),{"dir":(1,0,0)}),((.42,.0,.22),(.24,-.18,.10),{"dir":(-1,0,0)})]
        if g==5: arm[1]=((.38,-.22,.40),(.30,-.36-.10*ks,.62),{"dir":(-.1,-.5,.9)})
        m=man("krause",(x,y),rz,arm,bob=.006*n1,**kw)
        if g==3: box(m[1],(-.165,-.13,.74),(.035,.09,.17),mat("dark"),(0,.12,0))
        return m
    def lady(x,y,rz,g=0,**kw):
        arm=[((-.24,-.10,.24),(-.05,-.25,.27+.01*n1),{"dir":(.5,0,.8)}),((.24,-.10,.24),(.05,-.25,.27+.01*n1),{"dir":(-.5,0,.8)})]
        if g==3: arm=[((-.32,-.12,.30),(-.165,-.15,.60),{"dir":(.1,0,1)}),((.24,-.10,.24),(.04,-.24,.22),{"dir":(-1,0,.2)})]
        if g==1: arm[1]=((.31,-.17,.34),(.26,-.36,.50+.03*tk),{"point":1,"dir":(-.05,-.15,1)})
        m=man("kundin",(x,y),rz,arm,bob=.005*n1,**kw)
        if g==3: box(m[1],(-.140,-.115,.73),(.03,.08,.16),mat("red"),(0,.12,0))
    if s=="tel": lady(-.50,-.45,.12,3,hrot=(.04*tk,.10,.06*n1-(.45*ez(u*5) if k.get("um") else 0)),jaw=j("F",.022),blink=bl); C((-.42,-1.95+.08*p,1.22),(-.40,-.35,1.33),46)
    elif s=="buero": kr(10.2,-.2,.15,3,hrot=(-.02+.04*tk,.10,.12*n1+(.4*sin(min(u,1.6)*3.9) if k.get("look") else 0)),jaw=j("K"),blink=bl,anger=.2); C((10.0,-1.85+.1*p,1.36),(9.93,-.2,1.50),50)
    elif s=="front":
        hp=k.get("schreck"); kr(-.36,-.02,1.15 if not k.get("cam") else .5,5 if k.get("knock") else 4 if not hp else 2,hrot=(.06*tk,0,.25 if not k.get("cam") else -.1),jaw=j("K") or (.02 if hp else 0),blink=bl,anger=.4); lady(1.30,-.05,-1.0,1 if k.get("zeig") else 0,hrot=(0,0,-.15),jaw=j("F",.022) or (.016 if hp else 0),blink=bl); C((.47,-3.45+.12*p,1.10),(.47,0,1.22),52)
    elif s=="offen": C((.40,-1.12+.06*p,1.42),(.5,.7,1.58),46)
    elif s=="kr":
        y=1 if k.get("yell") else 0; lk=k.get("look"); kr(-.45,-.35,.12,1 if y else 4,hrot=(.05-.10*e*y+.05*tk+(.12*sin(u*7) if k.get("nick") else 0),.04*tk,(.35*sin(min(u,1.6)*3.9) if lk and wh!="K" else 0)-.1),jaw=j("K",.034 if y else .026),anger=1.0 if y else .3,blink=bl*(not y))
        C((-.17,-1.8+(.12+.2*y)*p,1.22),(-.42,-.3,1.50),42)
    elif s=="lady": lady(1.15,-.35,-.15,1 if k.get("zeig") else 0,hrot=(.04*tk,.06,.06*n1),jaw=j("F",.022),blink=bl); C((.95,-1.60+.08*p,1.24),(1.12,-.3,1.31),40)
def render(t,path): frame(t); SC.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
