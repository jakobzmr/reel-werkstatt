# szenen_x1.py timing.json ORDNER still t.. | seg i n : "Koelsch us dem Hahn". Kulissen: Brauhauskeller (0), Buero (20), Kueche Frau Schmitz (40), Brauhaus (60)
import os,sys,json
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read())
q=open(F1+"szenen.py").read(); exec(q[q.index("def buero():"):q.index("    for i in range(13): x=X-1.5")])
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
STY["jupp"]=dict(w=.235,sl="platz",pt="platzH",hd="haut_jupp",hw=.245,d=.80,dick=1); STY["jansen"]=dict(w=.21,sl="navy",pt="cord",hd="handW",hw=.232,d=.78); STY["domschweizer"]=dict(w=.205,sl="robe",pt="robe",hd="handS",hw=.225,d=.76,sc=1.05); STY["pascalz"]=dict(w=.215,sl="navy",pt="cord",hd="hautP",hw=.225,d=.76)
LX,LY,LZ=.30,1.10,1.42   # undichte Kreuzung der beiden Rohre
def fass(x,y,z,s=1,m="grau"): e=empty(None,(x,y,z)); e.scale=(s,)*3; lathe(e,[(.17,0),(.19,.03),(.19,.20),(.205,.22),(.205,.25),(.19,.27),(.19,.42),(.205,.44),(.205,.47),(.19,.49),(.17,.58),(.10,.60)],mat(m),n=14); return e
def keller():
    w=mat("ziegelrot"); box(None,(0,0,-.05),(4.4,6,.1),mat("estrich"),us=1.4); box(None,(0,1.55,1.35),(4.4,.1,2.7),w,us=1.5); [box(None,(q*1.75,-.6,1.35),(.1,4.4,2.7),w,us=1.5) for q in(-1,1)]; box(None,(0,-.6,2.72),(4.4,4.6,.1),mat("putz"))
    [fass(x,y,z) for x,y,z in((-1.32,1.15,0),(-1.32,1.15,.60),(-.86,1.22,0),(1.36,1.18,0),(1.40,.72,0))]
    b,g=mat("rblau"),mat("rgold"); P=lambda a,c,m:limb(None,a,c,.052,.052,m,n=10); y=1.36
    P((-1.8,y,1.98),(-.35,y,1.98),b); P((-1.8,y,1.52),(-.35,y,1.52),g); P((-.35,y,1.98),(.45,y-.02,1.52),b); P((-.35,y-.07,1.52),(.45,y-.07,1.98),g); P((.45,y,1.52),(1.8,y,1.52),b); P((.45,y,1.98),(1.8,y,1.98),g)   # blau und gold sind vertauscht
    [lathe(None,[(.075,-.04),(.075,.04)],mat("messing"),n=10,loc=(x,y-.03,z),rot=(0,pi/2,0)) for x in(-.35,.45) for z in(1.98,1.52)]
    box(None,(1.02,1.47,1.76),(.62,.03,.17),mat("s_wasser")); box(None,(1.02,1.47,1.30),(.62,.03,.17),mat("s_koelsch")); box(None,(-1.02,1.47,2.22),(.62,.03,.17),mat("s_wasser")); box(None,(-.62,1.47,1.74),(.62,.03,.17),mat("s_koelsch"))
    box(None,(0,.4,2.66),(1.0,.12,.05),mat("flut",1,3))
def kueche():
    X=40; box(None,(X,0,-.05),(5,6,.1),mat("fl_boden"),us=1.4); box(None,(X,1.05,.95),(5,.1,1.9),mat("kfliese"),us=1.0); box(None,(X,1.05,2.35),(5,.1,.9),mat("kueche"),us=1.4); [box(None,(X+q*1.9,0,1.35),(.1,6,2.8),mat("kueche"),us=1.4) for q in(-1,1)]; box(None,(X,0,2.75),(5,6,.1),mat("decke"))
    box(None,(X,.72,.44),(3.7,.56,.88),mat("eiche"),us=1.0); box(None,(X,.70,.90),(3.75,.62,.05),mat("holzD")); [box(None,(X+n*.6,.435,.44),(.02,.01,.80),mat("holzD")) for n in(-2,-1,0,1,2)]
    e=mat("emaille"); box(None,(X+.45,.68,.945),(.62,.46,.04),e); [box(None,(X+.45+q*.29,.68,1.0),(.04,.46,.10),e) for q in(-1,1)]; [box(None,(X+.45,.68+q*.21,1.0),(.62,.04,.10),e) for q in(-1,1)]; box(None,(X+.45,.68,.968),(.52,.36,.012),mat("koelsch",1,.35))
    hahn(None,(X+.45,.90,1.40),(0,0,-pi/2),1.7); box(None,(X-.75,.98,1.75),(.62,.04,.66),mat("fenster",1,.35)); lathe(None,[(.05,0),(.09,.16),(.07,.18)],mat("rosa"),n=10,loc=(X-1.05,.72,.925)); lathe(None,[(.10,0),(.13,.10),(.04,.15)],mat("gruen"),n=8,loc=(X-1.05,.72,1.10)); box(None,(X+1.2,.96,1.75),(.40,.02,.40),mat("kalender"))
def brauhaus():
    X=60; box(None,(X,1,-.05),(6,8,.1),mat("diele"),us=1.4); box(None,(X,2.2,.6),(6,.1,1.2),mat("taefer"),us=1.1); box(None,(X,2.22,1.95),(6,.1,1.6),mat("putz"),us=1.5); box(None,(X,2.12,1.21),(6,.06,.05),mat("holzD")); [box(None,(X+q*2.2,.5,1.35),(.1,6,2.8),mat("taefer"),us=1.1) for q in(-1,1)]; box(None,(X,1,2.75),(6,6,.1),mat("putz"),us=1.5); [box(None,(X,y,2.66),(5,.14,.12),mat("holzD")) for y in(0,1.1,2.0)]
    box(None,(X,2.10,1.92),(1.5,.03,.45),mat("s_brauhaus")); [box(None,(X+q*1.35,2.14,1.80),(.5,.03,.6),mat("fenster",1,.3)) for q in(-1,1)]
def tresen(X): box(None,(X,-.42,.50),(2.6,.44,1.0),mat("taefer"),us=1.0); box(None,(X,-.42,1.02),(2.7,.52,.05),mat("eiche"),us=.8)
def tisch(X): lathe(None,[(.40,1.0),(.42,1.02),(.42,1.05),(.40,1.06)],mat("eiche"),n=16,loc=(X,-.42,0)); limb(None,(X,-.42,0),(X,-.42,1.0),.05,.05,mat("holzD"))
keller(); buero(); kueche(); brauhaus(); welt(.55)
al((-.9,-2.2,2.5),52,1.0,(1,.92,.78),(0,.2,1.2)); al((1.1,-1.6,2.5),24,.8,(.84,.92,1),(.1,.3,1.1)); al((0,.7,2.6),22,.9,(1,.95,.85),(0,1.3,.6))
al((19.2,-2.2,2.4),60,1.0,(1,.92,.80),(20,.1,1.2)); al((21.4,-1.4,2.4),26,.8,(.88,.93,1),(20,.1,1.2)); al((39.1,-2.2,2.5),62,1.0,(1,.95,.84),(40,.2,1.2)); al((41.3,-1.5,2.5),28,.8,(.88,.94,1),(40,.2,1.2)); al((59,-2.3,2.5),62,1.0,(1,.90,.74),(60,.2,1.2)); al((61.4,-1.5,2.5),28,.8,(1,.94,.86),(60,.2,1.2)); al((60,1.2,2.55),30,1,(1,.86,.66),(60,1.6,0))
technik(); c=SC.cycles; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.use_adaptive_sampling=False; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True; SC.render.image_settings.compression=15
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def stange(c): lathe(c,[(.0095,-.03),(.0095,.035)],mat("weiss"),n=7); lathe(c,[(.0098,-.055),(.0098,-.03)],mat("orange"),n=7)
def zigi(m): h=m[2]; v=h.data.vertices[13].co; c=empty(h,(.02,v.y-.045,v.z-.012)); c.rotation_euler=(pi/2+.15,0,.15); stange(c)   # wird nie angezuendet
def glas(par,loc,art="koelsch",s=1.35,voll=1):   # Koelschstange, 0,2 Liter
    e=empty(par,loc); e.scale=(s,)*3; h=.118*voll; lathe(e,[(.021,-.065),(.0245,-.065+h)],mat("koelsch",1,.45) if art=="koelsch" else mat("klar",1,.35),n=12)
    if art=="koelsch": lathe(e,[(.0245,-.065+h),(.0255,-.045+h),(.018,-.036+h)],mat("schaum",1,.25),n=12)
    else: lathe(e,[(.0246,-.067+h),(.0246,-.063+h)],mat("weiss"),n=12)
    return e
def hoerer(b,q=-1): h=empty(b,(q*.150,-.11,.80)); h.rotation_euler=(.1,-q*.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.24),R); box(h,(-q*.02,-.01,.115),(.075,.075,.06),R); box(h,(-q*.032,-.03,-.115),(.09,.085,.06),R)
def frame(t):
    for o in list(bpy.data.objects):
        if o.name not in BASE: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.name not in MB and not m.users: bpy.data.meshes.remove(m)
    for m in list(bpy.data.cameras):
        if not m.users: bpy.data.cameras.remove(m)
    a,b,s,k=next((q for q in TJ["shots"] if q[0]<=t<q[1]),TJ["shots"][-1]); u=t-a; p=u/(b-a); e=TJ["env"][min(len(TJ["env"])-1,int(t*12+.5))]; wh=next((l[2] for l in TJ["lines"] if l[0]-.04<=t<=l[1]+.04),None); i=int(t*12+.5); g=k.get("g",0)
    j=lambda w,g=.028:g*min(1,e*1.15) if wh and w in wh else 0
    tk=sin(t*7.3)*(1 if wh else 0); bl=lambda n:1 if (i+n*13)%37 in(4,5) else 0
    def strahl(P,m="koelsch",r=.016,em=.45):   # fliessender Strahl entlang der Punkte
        for n in range(len(P)-1): f_=r*(1+.22*sin(t*34+n*1.9)); limb(None,P[n],P[n+1],f_,f_*.95,mat(m,1,em),n=7)
    def tropf(n,x0,y0,z0,vx,vy,vz,m="koelsch",sd=6,gr=.016,bo=.02):
        R=random.Random(sd)
        for m_ in range(n):
            v=(R.random()+t*1.5)%1; x=x0+R.uniform(-1,1)*vx*v; y=y0+R.uniform(vy,vy*.2)*v; z=z0+R.uniform(.25,1)*vz*v-3.0*v*v
            if bo<z<2.6: box(None,(x,y,z),(gr,gr,gr*2),mat("schaum" if m_%3==0 else m,1,.4),(m_,m_*2,0))
    def spuele(X=40,gl=0):   # Koelsch laeuft aus dem Kuechenhahn
        strahl([Vector((X+.45,.68,z)) for z in(1.24,1.16,1.07,.98)] if not gl else [Vector((X+.45,.68,z)) for z in(1.24,1.21,1.17)]); [lathe(None,[(.03,0),(.045,.012),(.02,.03)],mat("schaum",1,.2),n=8,loc=(X+.45+.13*cos(n*1.3+t),.68+.10*sin(n*1.3+t*.8),.972)) for n in range(6)]
    def leck(st=1):
        for q in range(3): R=random.Random(q+20); zx=R.uniform(-.7,.7); zy=-R.uniform(.35,.9); hz=R.uniform(.9,1.5); P=[Vector((LX+zx*v,1.25+zy*v,1.75+hz*v*.7-1.9*v*v)) for v in[1.05*m_/10 for m_ in range(11)]]; strahl([w for w in P if w.z>.02][:8],r=.011)
        tropf(int(18*st),LX,1.2,1.75,.9,-1.0,2.0); lathe(None,[(.02,.004),(.75+.03*sin(t*3),.006)],mat("koelsch",1,.2),1,.55,n=18,loc=(.25,.62,0),cap=False); [lathe(None,[(.03,0),(.05,.014),(.02,.03)],mat("schaum",1,.2),n=8,loc=(.25+.5*cos(n*1.1),.62+.28*sin(n*1.1),.006)) for n in range(9)]
    def pr(d): return ((.33,-.16,.34),(.17,-.38,.50+d),{"dir":(-.2,-.1,1)})   # rechter Arm mit Glas
    def pg(m,d=0,art="koelsch",voll=1): return glas(m[1],(.165,-.44,.60+d),art,voll=voll)
    HOCH=lambda f:((.36,-.12,.60),(.30,-.30,.92+.03*sin(t*7+f)),{"dir":(0,-.1,1)})
    def gast(n,loc,rz,f=0,hoch=0,trink=0,art="koelsch",**kw):
        kw.setdefault("blink",bl(int(f*3)+2)); kw.setdefault("hrot",(0,0,.08*sin(t*2+f)))
        if trink: ar=((.36,-.16,.44),(.13,-.30,.62),{"dir":(-.3,0,1)})
        else: ar=HOCH(f) if hoch else pr(.015*sin(t*3+f))
        m=figur(n,loc,rz,[HANG[0],ar],**kw); h=ar[1]; glas(m[1],(h[0]-.005,h[1]-.055,h[2]+.10),art); return m
    def willi(loc,rz=0,**kw): kw.setdefault("jaw",j("W",.034)); kw.setdefault("blink",bl(0)); kw.setdefault("hrot",(.02,.05*tk,.06*sin(t*2.1))); return figur("willi",loc,rz,kw.pop("arms",[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.37,-.08,.22),(.32,-.27,.10),{})]),**kw)
    def dragan(loc,rz=0,**kw): kw.setdefault("jaw",j("D",.020)); kw.setdefault("blink",max(bl(6),.35)); kw.setdefault("hrot",(.04,0,.05*sin(t*1.7))); return figur("dragan",loc,rz,kw.pop("arms",HANG),**kw)
    def can(loc,rz=0,**kw): kw.setdefault("jaw",j("C",.03)); kw.setdefault("blink",bl(5)); kw.setdefault("hrot",(-.02,.04*tk,.05)); return figur("can",loc,rz,kw.pop("arms",HANG),**kw)
    OFF=[((-.42,-.10,.26),(-.42,-.30,.40+.03*tk),{"dir":(-.4,-.5,.7)}),((.42,-.10,.26),(.42,-.30,.40-.03*tk),{"dir":(.4,-.5,.7)})]
    # ---------- Kueche ----------
    if s=="hahn":
        X=40; f_=min(1,.25+p*1.1); spuele(gl=1); strahl([Vector((X+.45,.68,z)) for z in(1.20,1.12)]); q_=empty(None,(X+.45,.68,1.055)); glas(q_,(0,0,0),"koelsch",2.0,f_); hand(q_,(.10,-.03,-.03),(-.6,0,.3),mat("handS"),False,1); limb(q_,(.12,-.04,-.05),(.42,-.36,-.26),.034,.05,mat("lila")); cam((X+.18,-.42+.12*p,1.36),(X+.45,.7,1.20),40)
    if s=="schmitz":
        X=40; ar=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.36,-.02,.40),(.46,-.04,.50+.03*tk),{"point":1,"dir":(.9,.5,-.1)})]
        if g: ar[1]=HOCH(0)
        m=figur("frau_schmitz",(X-.10,.10),.05,ar,jaw=j("O",.030),blink=0 if not g else .4,hrot=(.0,.05*tk,-.10+.05*sin(t*2))); hoerer(m[1]); spuele()
        if g: glas(m[1],(.295,-.355,1.02+.03*sin(t*7)))
        cam((X+.12,-2.05+.12*p,1.46),(X+.10,.2,1.33),43)
    if s=="party":
        X=40; m=figur("frau_schmitz",(X-.06,-.10),0,[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),HOCH(0)],jaw=j("O",.030),blink=.35,hrot=(.02,.05*tk,.07*sin(t*3))); hoerer(m[1]); glas(m[1],(.295,-.355,1.02+.03*sin(t*7))); spuele(); bb=lambda f:.035*abs(sin(t*5+f))
        gast("jupp",(X-.54,.16,bb(0)),.15,0,1,jaw=.02); gast("jansen",(X+.54,.14,bb(1)),-.2,1,0,jaw=.012); gast("domschweizer",(X-.20,.36,bb(2)),0,2,1,jaw=.016); cam((X,-2.75+.15*p,1.56),(X+.0,.1,1.36),46)
    # ---------- Buero ----------
    if s=="marlies":
        X=20; arm=[((-.34,-.10,.36),(-.185,-.12,.64),{"dir":(.12,0,1)}),((.32,-.12,.24),(.20,-.34,.10),{})]
        if g==2: arm=[((-.33,-.12,.24),(-.20,-.34,.10),{}),((.33,-.14,.26),(.17,-.38,.40),{"dir":(-.2,-.2,1)})]
        m=figur("marlies",(X-.02,.30),.05,arm,hrot=(.03,.04*tk,.06*sin(t*1.9)+(.2 if g==1 else 0)),jaw=j("M",.026),blink=max(bl(2),.3 if g==1 else 0),anger=.35,lean=-.06)
        if g==2: box(m[1],(.17,-.46,.47),(.33,.012,.37),mat("rechnungX"),(-.12,0,.05))
        else: hoerer(m[1])
        if g: cam((X+.05,-1.75+.08*p,1.42),(X+.02,.1,1.33),37)
        else: cam((X+.22,-2.25+.15*p,1.42),(X+.02,.1,1.32),40)
    if s=="willi_b": X=19.45; m=willi((X,.28),.14,arms=[HANG[0],HOCH(0)],hrot=(.0,.03*tk,.05),blink=.3); glas(m[1],(.295,-.355,1.02+.03*sin(t*7))); cam((X+.12,-1.75+.1*p,1.56),(X+.12,.1,1.53),45)
    # ---------- Keller ----------
    if s in("rohre","willi","can","dragan","rauche","strahl"): leck()
    if s=="rohre":
        z_=.05*sin(u*15); can((.0,.55),2.9,arms=[((-.32,-.16,.42),(-.12,-.38,.62+z_),{"dir":(.2,-.6,.6)}),((.32,-.16,.42),(.12,-.38,.62-z_),{"dir":(-.2,-.6,.6)})],hrot=(-.15,0,0)); willi((-.70,.45),-.55,arms=[HANG[0],HANG[1]],hrot=(-.08,0,-.5),blink=0); cam((.10,-2.0+.2*p,1.60),(.10,1.0,1.62),48)
    if s=="willi":
        na=k.get("nah"); willi((-.05,.10),0,arms=OFF if g==2 else None or (OFF if g==2 else HANG),anger=k.get("an",0),blink=0,hrot=(-.05 if na else .02,.05*tk,.05)); cam((-.02,-1.65+(.5*p if na else 0),1.50),(-.03,.1,1.49),43)
    if s=="can":
        ro=k.get("rohr"); m=can((-.02,.10),0,arms=[((-.33,-.16,.30),(-.15,-.36,.42+.02*tk),{"dir":(.2,-.2,.9)}),((.33,-.16,.30),(.15,-.36,.42-.02*tk),{"dir":(-.2,-.2,.9)})] if ro else HANG)
        if ro: limb(m[1],(-.15,-.41,.20),(-.17,-.41,.74),.042,.042,mat("rblau"),n=10); limb(m[1],(.15,-.41,.20),(.17,-.41,.74),.042,.042,mat("rgold"),n=10)
        willi((-.62,.70),.35,blink=0,hrot=(.0,0,.3)); cam((.0,-1.6,1.46),(0,.1,1.40),43)
    if s=="dragan": z_=.03*sin(t*2); m=dragan((-.04,.12),0,arms=[((-.30,-.10,.22),(-.12,-.28,.24),{"dir":(.5,-.2,.4)}),pr(z_)]); pg(m,z_); cam((-.02,-1.5+.08*p,1.50),(-.02,.1,1.48),42)
    if s in("rauche","strahl"):
        nass=s=="strahl"; q=ez(u/.14) if nass else 0; m=willi((-.08,.10),0,arms=[HANG[0],((.38,-.12,.24),(.16,-.30,.62),{"dir":(-.3,-.1,1)}) if not nass else ((.40,-.10,.30),(.36,-.28,.46),{"dir":(.4,-.2,.8)})],blink=.35 if not nass else 1,hrot=(0,0,0) if not nass else (-.12,.05*sin(t*30),.12),jaw=j("W",.034) if not nass else .016)
        if not nass or u<.10: zigi(m)
        if not nass: l=empty(m[1],(.10,-.36,.70)); box(l,(0,0,0),(.028,.018,.065),mat("tuerk")); box(l,(0,0,.038),(.026,.018,.014),mat("steel"))
        else:
            Z=Vector((-.06,-.10,1.57)); A=Vector((1.1,-.25,1.92)); N=[A.lerp(Z,w/8*q)+Vector((0,0,.10*sin(pi*w/8))) for w in range(9)]; strahl(N,r=.036); R=random.Random(i)
            if q>.8: [box(None,Z+Vector((R.uniform(-.30,.22),R.uniform(-.25,.02),R.uniform(-.22,.24))),(.028,.028,.034),mat("schaum" if n%2 else "koelsch",1,.4),(n,n*2,0)) for n in range(34)]; [lathe(None,[(.02,0),(.05,.02),(.02,.05)],mat("schaum",1,.2),n=8,loc=(-.08+.085*cos(n*1.05),-.03,1.53+.085*sin(n*1.05)-.03)) for n in range(6)]
            c_=empty(None,(-.15-1.0*u,-.35-.3*u,1.55+.8*u-1.9*u*u)); c_.rotation_euler=(t*12,t*7,0); stange(c_)
        dragan((-.72,.85),.25); can((.62,.90),-.25,blink=0); cam((-.04,-1.6+.1*p,1.52),(-.05,.1,1.50),42)
    # ---------- Brauhaus ----------
    if s in("zapfen","koebes","koebes_n"):
        X=60; tresen(X); e_=empty(None,(X+.52,-.40,1.24)); lathe(e_,[(.13,-.17),(.155,-.10),(.16,0),(.155,.10),(.13,.17)],mat("fassK",1,.1),n=14); limb(e_,(0,-.14,-.08),(0,-.27,-.08),.016,.016,mat("messing")); limb(e_,(0,-.26,-.08),(0,-.26,-.12),.016,.013,mat("messing")); box(e_,(0,-.22,-.02),(.02,.02,.09),mat("schwarz"))
        gast("jupp",(X-.95,1.2),.2,0); gast("jansen",(X+1.0,1.3),-.2,1)
    if s=="zapfen": X=60; strahl([Vector((X+.52,-.66,z)) for z in(1.12,1.09,1.06)],"klar",.010,.5); q_=empty(None,(X+.52,-.66,1.10)); glas(q_,(0,0,-.02),"wasser",1.1,min(1,.2+p)); figur("koebes",(X-.02,.06),.35,[((-.36,-.08,.20),(-.30,-.26,.18),{}),((.36,-.20,.22),(.40,-.42,.22),{"dir":(.3,-.5,.4)})],hrot=(.28,0,.35),blink=0); cam((X+.34,-2.15+.15*p,1.52),(X+.27,-.2,1.32),40)
    if s=="koebes": X=60; h=(.20,-.42,.62+.02*tk); m=figur("koebes",(X-.12,.10),0,[((-.42,-.10,.30),(-.44,-.28,.50+.05*tk),{"dir":(-.4,-.4,.8)}),((.38,-.18,.40),h,{"dir":(-.2,-.1,1)})],jaw=j("K",.040),anger=1,blink=0,hrot=(-.02,.06*tk,.04)); glas(m[1],(h[0]-.005,h[1]-.06,h[2]+.10),"wasser",1.7); cam((X+.02,-1.75,1.50),(X+.02,.1,1.44),43)
    if s=="koebes_n": X=60; figur("koebes",(X-.05,.10),0,[HANG[0],((.42,-.12,.34),(.33,-.40,.52),{"point":1,"dir":(.0,-1,.25)})],jaw=j("K",.038),anger=1,blink=0,hrot=(0,.03*tk,0)); cam((X+.0,-1.45+.15*p,1.52),(X-.02,.1,1.52),40)
    if s=="pascal":
        X=60; tisch(X+.0); tr=u<.75 and not g; ar=((.36,-.16,.44),(.13,-.34,.62),{"dir":(-.3,0,1)}) if tr else ((.36,-.14,.46),(.30,-.34,.70+.02*tk),{"dir":(0,-.1,1)}) if not g else ((.33,-.16,.34),(.20,-.38,.40),{"dir":(-.2,-.1,1)}); m=figur("pascalz",(X-.02,.10),0,[((-.36,-.12,.26),(-.30,-.34,.30),{"dir":(0,-.4,.6)}),ar],jaw=max(j("S",.032),.010 if tr else 0),blink=1 if tr else 0 if g else .45,hrot=(-.10 if tr else .02,.04*tk,.05*sin(t*2))); h=ar[1]; glas(m[1],(h[0]-.005,h[1]-.06,h[2]+.10),"wasser",1.55); gast("jupp",(X-.72,.95),.35,0,hrot=(0,0,.35 if g else .1),blink=0 if g else bl(2)); gast("domschweizer",(X+.74,1.05),-.35,1,hrot=(0,0,-.35 if g else 0),blink=0 if g else bl(3)); cam((X-.02,-1.55+.1*p,1.46),(X-.01,.1,1.42),43)
    if s=="starr":   # Musik aus, alle drehen sich um
        X=60; z=.45*ez(u/.35); gast("jupp",(X-.52,.22),.1,0,blink=0,hrot=(0,0,z)); gast("domschweizer",(X+.50,.28),-.1,1,blink=0,hrot=(0,0,-z)); figur("koebes",(X-.18,.75),0,HANG,blink=0,anger=1); gast("jansen",(X+.30,1.05),0,2,blink=0); figur("frau_schmitz",(X+1.0,1.0),-.2,HANG,blink=0); cam((X,-2.75+.45*p,1.58),(X,.3,1.46),44)
    if s=="willi_br": X=60; willi((X-.05,.10),.0,blink=.55,hrot=(.10,.03*tk,-.42),arms=[HANG[0],((.37,-.14,.40),(.14,-.24,.68),{"dir":(-.5,.1,1)})] if 1 else HANG); m=figur("pascalz",(X+.62,.70),-.25,HANG,blink=0,hrot=(.05,0,.2)); gast("jupp",(X-.72,.9),.3,0,blink=0); cam((X+.0,-1.6+.12*p,1.52),(X+.02,.1,1.50),43)
    # ---------- Schluss ----------
    if s in("ende","titel"):
        X=40; bb=lambda f:.05*abs(sin(t*6+f)); spuele(); w_=[((-.37,-.08,.22),(-.32,-.27,.10),{}),HOCH(0)]
        m=willi((X-.22,-.25,bb(0)),.08,arms=w_,jaw=.030,blink=0 if s=="titel" else .3); glas(m[1],(.295,-.355,1.02+.03*sin(t*7)),s=1.7); m=dragan((X-.60,.26,bb(1)),.2,arms=[HANG[0],pr(0)]); pg(m); can((X+.60,.30,bb(2)),-.2,arms=[HANG[0],HOCH(2)],jaw=.026); m=figur("frau_schmitz",(X+.30,-.10,bb(3)),-.1,[HANG[0],HOCH(3)],jaw=.024,blink=.3); glas(m[1],(.295,-.355,1.02+.03*sin(t*7+3))); cam((X+.02,-3.05+.25*p,1.60),(X+.02,.1,1.42 if s=="ende" else 1.72),47)
def render(t,f): frame(t); SC.render.filepath=os.path.abspath(f); bpy.ops.render.render(write_still=True)
if MODE=="still":
    for x in ARG: render(float(x),f"{OUT}/s{float(x):05.2f}.png")
else:
    n0,n1=int(ARG[0]),int(ARG[1])
    for f in range(n0,min(n1,int(TJ["dur"]*FPS))):
        if not os.path.exists(f"{OUT}/f{f:04d}.png"): render(f/FPS+1e-4,f"{OUT}/f{f:04d}.png")
