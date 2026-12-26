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
    box(None,(0,0,-.05),(6,7.4,.1),mat("floor",1),us=1.6); a=box(None,(0,1.05,1.3),(6,.1,2.8),mat("wall",1),us=1.2); b=box(None,(0,.99,1.17),(6,.03,.50),mat("tiles",1),us=1.1); box(None,(1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(-1.95,0,1.3),(.1,7.4,2.8),mat("wall",1),us=1.2); box(None,(0,0,2.72),(6,7.4,.1),mat("ceil",1),us=1.0); box(None,(0,-3.55,1.3),(6,.1,2.8),mat("wall",1),us=1.2); box(None,(-.75,-3.48,1.02),(.95,.05,2.04),mat("tuer"),(0,0,0))
    for x in(-1.65,-1.1): box(None,(x,.70,.45),(.54,.56,.80),mat("front"))
    box(None,(1.62,.70,.45),(.54,.56,.80),mat("front")); box(None,(-1.05,.68,.88),(1.75,.64,.05),mat("oak",1),us=.6); box(None,(1.64,.68,.88),(.62,.64,.05),mat("oak",1),us=.6); box(None,(-.55,.95,.45),(.55,.05,.80),mat("ply")); lathe(None,[(.028,0),(.028,.22)],mat("steel"),n=8,loc=(-.6,.7,.55))
    lathe(None,[(.02,0),(.02,.26)],mat("steel"),n=8,loc=(-.6,.86,.90)); limb(None,(-.6,.86,1.15),(-.6,.68,1.17),.02,.018,mat("steel")); limb(None,(-.6,.68,1.17),(-.6,.67,1.08),.018,.018,mat("steel")); box(None,(-.6,.66,.908),(.46,.40,.012),mat("steel"))
    c=box(None,(-1.1,.985,1.86),(.95,.06,.80),mat("win"))
    for x in(-.13,1.13): box(None,(x,.71,1.72),(.025,.58,.62),mat("ply"))
    box(None,(.5,.71,2.03),(1.285,.58,.025),mat("ply")); d=box(None,(.5,.995,1.72),(1.25,.012,.62),mat("ply")); HID.extend([a,b,c,d])
    box(None,(1.40,.44,1.72),(.02,.58,.62),mat("front"),(0,0,.75))
    lathe(None,[(.115,0),(.145,.26),(.15,.27)],mat("white"),n=10,loc=(-1.3,.1,0)); box(None,(1.45,.0,.11),(.42,.2,.18),mat("red")); box(None,(1.45,.0,.225),(.2,.03,.03),mat("dark")); box(None,(-1.35,.62,.935),(.45,.05,.06),mat("yel")); box(None,(1.6,.66,.97),(.22,.16,.13),mat("ply")); limb(None,(0,-.2,2.7),(.02,-.2,2.46),.006,.006,mat("dark")); lathe(None,[(.02,0),(.05,.05),(.05,.09),(.02,.13)],mat("white",1,6),n=8,loc=(.02,-.2,2.34))
    X=10; box(None,(X,0,-.05),(5,7,.1),mat("floor",1),us=1.6); box(None,(X,.85,1.3),(5,.1,2.8),mat("hallw",1),us=1.2); box(None,(X,0,2.72),(5,7,.1),mat("ceil",1),us=1.); box(None,(X-.55,.78,1.02),(.95,.05,2.04),mat("tuer")); box(None,(X-1.06,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.04,.78,1.03),(.07,.09,2.08),mat("white")); box(None,(X-.55,.78,2.08),(1.1,.09,.08),mat("white")); limb(None,(X+.6,.77,2.7),(X+.66,.72,1.9),.008,.008,mat("red")); limb(None,(X+.75,.77,2.7),(X+.74,.72,2.0),.008,.008,mat("teal"))
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
room()
for X in(0,10): al((X-1.2,-2.2,2.5),62,1.0,(1,.93,.82),(X,.2,1.1)); al((X+1.5,-1.4,2.45),30,.8,(.85,.92,1),(X,.2,1.1))
LI=al((.4,2.0,2.0),16,.5,(1,.9,.75),(.25,.6,1.6))
SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.transmission_bounces=0; c.use_adaptive_sampling=False; c.caustics_reflective=False; c.caustics_refractive=False; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.image_settings.file_format="PNG"; SC.render.image_settings.compression=15; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
MX,KX=.18,.80
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); br=any(q[0]<=t<=q[1] for q in TJ["drill"]); sn=next((q for q in TJ["snore"] if q[0]<=t<=q[1]),None)
    j=lambda who,g=.026:(g*min(1,e*1.15) if wh==who else 0); i=int(t*12+.5); R=random.Random(i*7+3); sh=lambda g:R.uniform(-g,g); n1=sin(t*2.1); tk=sin(t*7.3)*(1 if wh else 0); bl=1 if (i%31) in(4,5) else 0
    IN=s=="inside"
    for o in HID: o.hide_render=IN
    LI.hide_render=not IN; q=.012 if k.get("shake") and br else 0; C=lambda P,Z,f:cam((P[0]+sh(q),P[1],P[2]+sh(q)),(Z[0]+sh(q*.6),Z[1],Z[2]+sh(q*.6)),f)
    def mk_in(x=MX,**kw):   # Marek, Kopf im Schrank
        v=.012 if br else 0; m=man("marek",(x,.62),pi,[((-.30,.0,.20),(-.28+sh(v),-.13,.17+sh(v)),{"dir":(0,-.25,1)}),((.30,-.02,.21),(.29,-.07,-.03),{})],bob=.006*n1+sh(v*.4),lean=.02+.015*n1,**kw); drill(m[1],(-.28+sh(v),-.17,.31+sh(v)),(0,(.0 if br else .22)+sh(v*3),-pi/2)); return m
    def kr(x,y,rz,g=0,**kw):  # Krause, Geste g
        z=.03*tk; arm=[((-.37,-.08,.22),(-.31,-.28,.10),{}),((.37,-.08,.22),(.31,-.28,.10),{})]
        if g==1: arm[1]=((.39,-.20,.37+z),(.33,-.40,.57+z*2),{"point":1,"dir":(-.05,-.15,1)})
        if g==2: arm=[((-.42,-.10,.26),(-.46,-.30,.36+z),{"dir":(-.4,-.6,.5)}),((.42,-.10,.26),(.46,-.30,.36-z),{"dir":(.4,-.6,.5)})]
        if g==3: arm[0]=((-.40,-.14,.30),(-.19,-.17,.62),{"dir":(.1,0,1)})
        if g==4: arm=[((-.42,.0,.22),(-.24,-.18,.10),{"dir":(1,0,0)}),((.42,.0,.22),(.24,-.18,.10),{"dir":(-1,0,0)})]
        m=man("krause",(x,y),rz,arm,bob=.006*n1,**kw)
        if g==3: box(m[1],(-.165,-.13,.74),(.035,.09,.17),mat("dark"),(0,.12,0))
        return m
    lady=lambda x,y,rz,**kw:man("kundin",(x,y),rz,[((-.24,-.10,.24),(-.05,-.25,.27+.01*n1),{"dir":(.5,0,.8)}),((.24,-.10,.24),(.05,-.25,.27+.01*n1),{"dir":(-.5,0,.8)})],bob=.005*n1,blink=bl,**kw)
    if s in("krause","yell"):
        y=1 if k.get("yell") else 0; lk=k.get("look"); hz=(.35*sin(min(u,1.6)*3.9) if lk and wh!="K" else 0)-.1; g=1 if y else 2 if k.get("ask") else 4 if lk else 1
        kr(-.45,-.35,.12,g,hrot=(.05-.10*e*y+.05*tk,.04*tk,hz),jaw=j("K",.034 if y else .026),anger=1.0 if y else .5 if lk else .2,blink=bl*(not y))
        if s=="yell": z=.10*ez(p*2); C((-.36+sh(.012*e),-1.42+z,1.42),(-.44,-.3,1.60),38)
        else: C((-.17,-1.8+.12*p,1.22),(-.42,-.3,1.50),42)
    elif s=="back":
        mk_in(hrot=(.1,0,.05*n1)); 
        if k.get("lady"): lady(-.45,-.05,2.2)
        C((.75-.1*p,-2.3 if k.get("lady") else -2.0,1.0),(-.02 if k.get("lady") else .2,.4,1.28),50 if k.get("lady") else 46)
    elif s=="drill": mk_in(); C((1.45,-.10+.05*p,1.33),(.46,.74,1.14),36)
    elif s=="wide":
        mk_in(hrot=(.1,0,0)); hp=k.get("happy"); kr(-.62,-.30,1.0 if not hp else .55,2 if hp else 0,hrot=(0,0,.35 if not hp else -.1),jaw=j("K") if not hp else .008,anger=0,blink=bl); C((-.1,-3.2+.15*p,1.08),(-.22,0,1.24),46)
    elif s=="inside":
        aw=k.get("awake"); bk=k.get("bonk"); hz=0;hx=.05;hy=0;up=0;B=0;J=j("M")
        if aw: B=bl; hz=.18*sin(t*3)*(1 if k.get("panic") else .4); hx=-.02+.05*tk
        else: B=1; hx=.20+.05*sin(t*2.6); hy=.22; J=max(J,.010+(.016 if sn or br else 0)*(.5+.5*sin(t*9)))
        if k.get("yawn"): J=.05*sin(pi*ez(p)); B=ez(p*2.5); hx=-.18*sin(pi*p)
        if k.get("fall"): z=ez(p*1.5); B=max(ez(p*2.2),0); hx=.26*z; hy=.22*z; J=.030*sin(pi*ez(p*1.6))+.012*z
        if bk: up=.10*ez(u/.12) if u<.12 else .10*max(0,1-(u-.12)/.35); hx=-.15; J=.035; B=1 if u>.12 else 0
        if k.get("peek"): kr(.80,-.12,pi+.42,0,hrot=(.05,0,-.05),jaw=j("K"),anger=.8,lean=.05)
        m=man("marek",(MX,.62),pi,HANG,hrot=(hx,hy,hz),blink=B,jaw=J,bob=up+.006*n1,beule=bool(k.get("panic"))); v=.02 if bk and u>.12 else 0
        cam((MX+.16+sh(v),1.95-.12*p,1.52+sh(v)),(MX+.03+sh(v),.6,1.66+sh(v)),38)
    elif s=="hall":
        kr(10.2,-.2,.15,3,hrot=(-.04+.04*tk,.10,.12*n1+(-.5*ez(u*4) if k.get("point") else 0)),jaw=j("K") if not k.get("point") else .006,anger=0,blink=bl); C((10.0,-1.85+.1*p,1.36),(9.93,-.2,1.50),50)
    elif s=="two":
        kr(-.38,-.35,.55,4,hrot=(0,0,.15),anger=.9,blink=bl); m=man("marek",(.37,-.25),-.35,[((-.31,-.10,.24),(-.27,-.32,.34+.04*tk),{"dir":(-.3,-.5,.7)}),((.31,-.10,.24),(.29,-.30,.30-.04*tk),{"dir":(.3,-.5,.7)})],hrot=(.03*tk,.05*tk,-.05),jaw=j("M"),blink=bl,beule=True); C((.05,-2.75+.12*p,1.12),(.0,-.2,1.40),44)
    elif s=="door":
        z=1-ez(p*1.15)**.8 if p<1 else 0; h=empty(None,(1.13,.41,1.72)); h.rotation_euler[2]=1.75*z; box(h,(-.315,0,0),(.62,.02,.62),mat("front")); h2=empty(None,(-.13,.41,1.72)); box(h2,(.315,0,0),(.62,.02,.62),mat("front")); m=man("marek",(-.22,-.05),1.0,hrot=(0,0,.4),jaw=.004,beule=True); cam((.35,-2.0,1.40),(.20,.3,1.58),46)
    elif s=="both":
        mk_in(hrot=(.1,0,0)); v=.008 if br or sn else 0; man("krause",(KX,.60),pi,HANG,hrot=(.1,0,0),bob=sh(v)+.006*n1,lean=.02,helm=False)
        if k.get("lady"): lady(-.40,-.15,.9,hrot=(0,.08,.15),jaw=j("F"))
        else: lathe(None,[(.16,0),(.155,.05),(.13,.10),(.09,.145),(.03,.165)],mat("helm"),n=12,loc=(-.25,.35,0))
        C((.25,-3.1+.15*p,1.0),(.14 if k.get("lady") else .42,.3,1.24),50 if k.get("lady") else 42)
    elif s=="kundin": lady(-.45,-.35,.10,hrot=(.03*tk,.08,.05*n1),jaw=j("F",.022)); C((-.25,-1.55+.08*p,1.26),(-.43,-.3,1.31),40)
def render(t,path): frame(t); SC.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
