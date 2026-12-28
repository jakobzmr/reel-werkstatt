# figuren.py : Figuren von Puetz & Sohn im Konsolenspiel-Look. Wird per exec geladen, Umgebung: GAME=Ordner mit t/, Gesichtern und px.ttf, SPIEL=spiellook/game.py
import os,sys,json
G=os.environ["GAME"]; exec(open(os.environ["SPIEL"]).read().split("# ---------- Kueche")[0].replace("os.path.dirname(os.path.abspath(__file__))",repr(G)).replace("def man(k,loc","def man_alt(k,loc").replace('J=json.load(open(D+name+".json")); im=bpy.data.images.load(D+name+".png",check_existing=True); iw,ih=im.size; px=np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3]','J,iw,ih,px=foto(name)'))
_FO={}
def foto(n):   # Gesicht nur einmal laden
    if n not in _FO: im=bpy.data.images.load(D+n+".png",check_existing=True); iw,ih=im.size; _FO[n]=(json.load(open(D+n+".json")),iw,ih,np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3])
    return _FO[n]
FRAU=.86   # Frauen grundsaetzlich etwas kleiner als Maenner
STY=dict(willi=dict(w=.25,sl="gruen",pt="gruenH",hd="handW",hw=.25,d=.78,dick=1),marlies=dict(w=.20,sl="leo",pt="rock",hd="handM",hw=.215,d=.72,frau=1),dragan=dict(w=.215,sl="gruen",pt="gruenH",hd="handD",hw=.232,d=.68),can=dict(w=.178,sl="gruen",pt="blau",hd="handC",hw=.215,d=.68,sc=.96),frau_schmitz=dict(w=.195,sl="lila",pt="rock",hd="handS",hw=.21,d=.76,frau=1),
  pascal=dict(w=.215,sl="kuh",pt="kuh",hd="hautP",hw=.225,d=.76),koebes=dict(w=.245,sl="koebesB",pt="schwarz",hd="hautK",hw=.24,d=.82,dick=1),pirat=dict(w=.205,sl="t_pirat",pt="schwarz",hd="hautP",hw=.225,d=.70),
  clown=dict(w=.20,sl="t_clown",pt="tuerk",hd="weiss",d=.72,mask="g_clown"),clown2=dict(w=.23,sl="t_clown2",pt="orange",hd="weiss",d=.8,mask="g_clown2",sc=.94),biene=dict(w=.19,sl="schwarz",pt="schwarz",hd="hautP",d=.74,mask="g_biene",frau=1),funke=dict(w=.21,sl="red",pt="weiss",hd="weiss",d=.70,mask="g_funke",sc=1.04))
HANG=[((-.30,-.02,.21),(-.29,-.07,-.03),{}),((.30,-.02,.21),(.29,-.07,-.03),{})]
def figur(k,loc,rz,arms=HANG,hrot=(0,0,0),blink=0,jaw=0,lean=0,bob=0,anger=0,sitz=0):
    s=STY[k]; K=s.get("dick"); w=s["w"]; r=empty(None,(loc[0],loc[1],loc[2] if len(loc)>2 else 0),rz); r.scale=(FRAU if s.get("frau") else s.get("sc",1),)*3; b=empty(r,(0,0,.86+bob)); b.rotation_euler=(lean,0,0); sl=mat(s["sl"]); pt=mat(s["pt"]); hm=mat(s["hd"])
    lathe(b,[(w*.92,-.06),(w*1.12 if K else w*.98,.08),(w*1.14 if K else w,.20),(w*1.02,.36),(w*.98,.46),(w*.62,.55),(.085,.585)],mat("t_"+k),1.05,s["d"],n=12); lathe(b,[(.085 if K else .068,.54),(.074 if K else .056,.67)],mat("neck_"+(k if not s.get("mask") else "x")),n=8)
    for q in(-1,1):
        kn=(q*w*.56,-.03,.46); an=(q*w*.56,0,.09)
        if sitz: kn=(q*w*.75,-.40,.86); an=(q*w*.80,-.42,.51)
        limb(r,(q*w*.5,0,.86),kn,.112 if K else .10,.082,pt); limb(r,(kn[0],kn[1],kn[2]+.03),an,.084,.072,pt); box(r,(an[0],an[1]-.055,an[2]-.04),(.105,.27,.10),mat("boot")); box(r,(an[0],an[1]-.055,an[2]-.078),(.112,.285,.024),mat("dark"))
        el,ha,op=arms[0 if q<0 else 1]; limb(b,(q*w,0,.47),el,.078 if K else .07,.058,sl); kurz=k in("can","dragan"); limb(b,el,ha,.060,.046,hm if kurz else sl); hd=Vector(op["dir"]) if op.get("dir") else Vector(ha)-Vector(el); hand(b,ha,hd,hm,op.get("point",False),-q)
    if s.get("mask"): return r,b,maske(b,k,(0,-.02,.80),hrot,jaw)
    return r,b,head(b,k,hw=s["hw"],loc=(0,-.045,.775 if K else .765),rot=hrot,blink=blink,jaw=jaw,anger=anger)
def hahn(par,loc,rot=(0,0,0),s=1):   # Auslaufhahn aus Messing mit rotem Griff
    e=empty(par,loc); e.rotation_euler=rot; e.scale=(s,)*3; m=mat("messing"); lathe(e,[(.034,-.13),(.034,-.09),(.024,-.085),(.024,.02),(.034,.03),(.034,.055)],m,n=8,rot=(0,pi/2,0)); limb(e,(.045,0,0),(.12,0,-.012),.022,.022,m); limb(e,(.115,0,-.005),(.13,0,-.10),.022,.025,m); lathe(e,[(.018,.02),(.014,.075)],m,n=8); box(e,(0,0,.088),(.17,.036,.022),mat("red")); return e
def broetchen(par,loc,rot=(0,0,0),s=1):   # Roeggelchen mit dickem Kaese
    e=empty(par,loc); e.rotation_euler=rot; e.scale=(s,)*3; lathe(e,[(.085,0),(.10,.02),(.098,.038)],mat("braun"),1.25,1,n=12); box(e,(0,0,.054),(.23,.17,.034),mat("yel"),(0,0,.12)); lathe(e,[(.098,0),(.10,.02),(.075,.055),(.03,.07)],mat("braun"),1.25,1,n=12,loc=(0,0,.072)); return e
def rohr(par,a,b,r=.022,m="kupfer"): return limb(par,a,b,r,r,mat(m),n=8)
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
def cam(p,t,fov): c=bpy.data.cameras.new("c"); c.sensor_fit="VERTICAL"; c.angle=radians(fov); o=bpy.data.objects.new("c",c); COL.objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); SC.camera=o
def welt(v=.6): w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; n=w.node_tree.nodes["Background"]; n.inputs[0].default_value=(.82,.86,1,1); n.inputs[1].default_value=v
def technik():
    SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.max_bounces=2; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.image_settings.file_format="PNG"

def maske(b,k,loc,rot,jaw):   # Statisten: gemaltes Gesicht statt Foto, dazu Hut oder Fuehler
    e=empty(b,loc); e.rotation_euler=rot; m=mat(STY[k]["mask"]); lathe(e,[(.05,-.15),(.095,-.12),(.118,-.04),(.120,.04),(.10,.11),(.05,.15)],m,1,1.05,n=14)
    if jaw>.002: lathe(e,[(.026,-.004),(.030,.004)],mat("dark"),1,.5+jaw*28,n=10,loc=(0,-.118,-.062),rot=(pi/2,0,0))
    if k[:5]=="clown":
        lathe(e,[(.008,-.024),(.024,-.008),(.024,.01),(.008,.026)],mat("red"),n=8,loc=(0,-.140,-.005)); h=mat("orange" if k=="clown" else "pink")
        for i in range(12):
            a=-.35+i/11*(pi+.7); r=.045 if i in(0,1,10,11) else .036; lathe(e,[(r*.5,-r*.8),(r,-r*.1),(r*.5,r*.8)],h,n=7,loc=(.128*cos(a),.035,.055+.075*sin(a)))
        lathe(e,[(.062,0),(.034,.09),(.004,.18)],mat("tuerk" if k=="clown" else "red"),n=10,loc=(.02,.02,.135),rot=(0,.14,0))
    if k=="biene":
        lathe(e,[(.128,.03),(.124,.08),(.09,.145),(.03,.17)],mat("schwarz"),n=12,loc=(0,.02,0))
        for q in(-1,1): limb(e,(q*.05,0,.15),(q*.085,-.02,.27),.006,.006,mat("schwarz")); lathe(e,[(.01,-.022),(.024,0),(.01,.022)],mat("yel"),n=7,loc=(q*.088,-.02,.285))
    if k=="funke":
        lathe(e,[(.122,.06),(.118,.10),(.07,.14)],mat("weiss"),n=12,loc=(0,.02,0)); box(e,(0,.0,.165),(.36,.05,.11),mat("red")); box(e,(0,-.028,.215),(.37,.012,.02),mat("weiss")); lathe(e,[(.012,-.02),(.028,0),(.02,.09)],mat("weiss"),n=7,loc=(.10,0,.22))
    return e
def kuhkopf(par,loc,rot=(0,0,0),s=1):
    e=empty(par,loc); e.rotation_euler=rot; e.scale=(s,)*3; k=mat("kuh"); lathe(e,[(.10,-.19),(.165,-.12),(.182,0),(.165,.11),(.09,.19)],k,1,1.0,n=12); lathe(e,[(.125,0),(.118,.09),(.075,.135)],mat("kuhrosa"),1,.78,n=12,loc=(0,-.13,-.075),rot=(pi/2,0,0))
    for q in(-1,1):
        lathe(e,[(.012,-.01),(.012,.01)],mat("dark"),n=6,loc=(q*.045,-.262,-.055),rot=(pi/2,0,0)); lathe(e,[(.034,-.008),(.034,.008)],mat("weiss"),n=10,loc=(q*.075,-.172,.055),rot=(pi/2,0,q*.35)); lathe(e,[(.016,-.012),(.016,.012)],mat("dark"),n=8,loc=(q*.073,-.180,.050),rot=(pi/2,0,q*.35)); box(e,(q*.235,.0,.07),(.15,.03,.075),k,(0,q*.35,0)); limb(e,(q*.09,.02,.16),(q*.145,.02,.29),.026,.008,mat("beige"))
    return e
