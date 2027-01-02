# umwelt.py : dichte Umgebungen und Requisiten. Jeder Ort hat Vordergrund, Mitte, Hintergrund und Leben.
# Orte: strasse(X), kabine(X), innen(X). Wird in anim14.py per exec geladen.
def ding(par=None,loc=(0,0,0),rz=0,sc=1): e=empty(par,loc,rz); e.scale=(sc,)*3; return e
def alpha(tex):   # Textur mit Durchsicht (Gitter)
    m=mat(tex,(3,2)); N=m.node_tree.nodes; i=next(q for q in N if q.type=="TEX_IMAGE"); m.node_tree.links.new(i.outputs[1],N["Principled BSDF"].inputs["Alpha"]); return m
def prisma(par,loc,sz,m,giebel,rot=0):   # Satteldach, First laengs X
    x,y,z=sz[0]/2,sz[1]/2,sz[2]; e=ding(par,loc,rot); w=(y*y+z*z)**.5; a=math_atan(z,y)
    for q in(-1,1): box(e,(0,q*y/2,z/2),(sz[0]+.3,w+.25,.08),m,(-q*a if q>0 else a,0,0),us=1.6)
    me=bpy.data.meshes.new("g"); me.from_pydata([(-x,-y,0),(-x,y,0),(-x,0,z),(x,-y,0),(x,y,0),(x,0,z)],[],[(0,2,1),(3,4,5)]); u=me.uv_layers.new(); [setattr(u.data[i],"uv",c) for i,c in enumerate([(0,.9),(.5,1),(1,.9)]*2)]; obj(me,e,giebel,smooth=False)
from math import atan2 as math_atan
def rohr(par,p,r,m): [limb(par,p[i],p[i+1],r,r,m) for i in range(len(p)-1)]
def huetchen(x,y,rz=0,um=False,s=1):
    e=ding(None,(x,y,.10 if um else 0),rz,s); e.rotation_euler=(1.5 if um else 0,0,rz); box(e,(0,0,.015),(.34,.34,.03),mat("dark")); 
    for a,b,c,d_,m_ in((.135,0,.108,.13,"orange"),(.108,.13,.088,.22,"white"),(.088,.22,.062,.33,"orange"),(.062,.33,.048,.40,"white"),(.048,.40,.02,.48,"orange")): lathe(e,[(a,b+.03),(c,d_+.03)],mat(m_),n=8)
def becher(x,y,z,um=0,s=1,par=None,m_="white"): e=ding(par,(x,y,z),.4,s); e.rotation_euler=(um,0,.4); lathe(e,[(.032,0),(.044,.11)],mat(m_),n=8); lathe(e,[(.040,.035),(.0435,.085)],mat("blau"),n=8); lathe(e,[(.046,.108),(.046,.118),(.03,.125)],mat("dark"),n=8)
def flasche(x,y,z,um=0,m_="leder",par=None,rz=0): e=ding(par,(x,y,z),rz); e.rotation_euler=(um,0,rz); lathe(e,[(.032,0),(.032,.14),(.013,.19),(.013,.24)],mat(m_),n=8); lathe(e,[(.033,.05),(.033,.11)],mat("gold"),n=8); lathe(e,[(.015,.235),(.015,.25)],mat("red"),n=6)
def kasten(x,y,z,rz=0,par=None):
    e=ding(par,(x,y,z),rz); box(e,(0,0,.14),(.40,.30,.28),mat("gruen")); box(e,(0,-.152,.17),(.26,.006,.10),mat("white")); [flasche(-.14+.093*i,-.09+.09*j,.06,par=e) for i in range(4) for j in range(3) if (i,j)!=(2,0)]
def eimer(x,y,m_="dark",inh="estr",s=1,z=0): e=ding(None,(x,y,z),0,s); lathe(e,[(.12,0),(.155,.28),(.165,.29)],mat(m_),n=8); lathe(e,[(.145,.25),(.15,.262)],mat(inh),n=8); rohr(e,[(-.16,0,.28),(-.13,-.10,.20),(0,-.17,.16),(.13,-.10,.20),(.16,0,.28)],.007,mat("chrom"))
def schaufel(x,y,z,rx=0,ry=0,rz=0): e=ding(None,(x,y,z)); e.rotation_euler=(rx,ry,rz); limb(e,(0,0,.22),(0,0,1.25),.018,.018,mat("oak")); box(e,(0,0,1.27),(.14,.03,.03),mat("oak")); box(e,(0,0,.10),(.24,.02,.28),mat("chrom"))
def palette(x,y,z=0,rz=0,w=1.1,t=.8):
    e=ding(None,(x,y,z),rz); q=mat("oak",1)
    [box(e,(-w/2+.05+i*(w-.1)/2,0,.05),(.09,t,.08),q,us=.5) for i in range(3)]; [box(e,(0,-t/2+.06+i*(t-.12)/4,.11),(w,.11,.022),q,us=.5) for i in range(5)]; return e
def karre(x,y,rz=0,inh="sand"):
    e=ding(None,(x,y,0),rz); lathe(e,[(.20,.32),(.36,.56),(.38,.57)],mat("gruen"),1.25,.85,n=8); lathe(e,[(.33,.52),(.20,.66),(.04,.72)],mat(inh),1.2,.8,n=8); lathe(e,[(.07,-.05),(.19,-.045),(.19,.045),(.07,.05)],mat("dark"),n=10,loc=(.52,0,.19),rot=(pi/2,0,0))
    for q in(-1,1): rohr(e,[(.52,q*.07,.19),(.30,q*.18,.36),(-.35,q*.24,.42),(-.85,q*.27,.56)],.018,mat("chrom")); limb(e,(-.28,q*.22,.40),(-.34,q*.24,.02),.016,.016,mat("chrom")); limb(e,(-.80,q*.27,.55),(-.95,q*.27,.585),.024,.024,mat("red"))
def mischer(x,y,rz=0):
    e=ding(None,(x,y,0),rz); [limb(e,(q*.30,-.25,0),(q*.12,0,.75),.022,.022,mat("blau")) for q in(-1,1)]; [limb(e,(q*.30,.28,0),(q*.12,0,.75),.022,.022,mat("blau")) for q in(-1,1)]; t_=ding(e,(0,-.05,.86)); t_.rotation_euler=(.75,0,0); lathe(t_,[(.16,-.30),(.33,-.12),(.35,.05),(.20,.34),(.21,.36)],mat("orange"),n=10); lathe(t_,[(.355,-.03),(.355,.02)],mat("dark"),n=10); lathe(t_,[(.17,.345),(.17,.352)],mat("estr"),n=8); box(e,(.42,.05,.72),(.20,.24,.26),mat("blau")); box(e,(.525,.05,.76),(.01,.07,.05),mat("red",1,.6)); limb(e,(-.45,0,.85),(-.45,0,.86),.17,.17,mat("red")); limb(e,(-.45,0,.855),(-.12,0,.855),.018,.018,mat("chrom"))
def dixi(x,y,rz=0):
    e=ding(None,(x,y,0),rz); b=mat("blau",1); box(e,(0,0,1.08),(1.05,1.05,2.1),b); box(e,(0,-.53,1.04),(.80,.03,1.84),mat("tuerkis")); [box(e,(q*.5,-.52,1.08),(.06,.06,2.12),mat("white")) for q in(-1,1)]; box(e,(0,0,2.16),(1.14,1.14,.08),mat("white")); box(e,(.05,0,2.25),(.5,.5,.12),mat("white")); box(e,(.0,-.55,1.55),(.34,.012,.20),mat("besetzt")); box(e,(.31,-.56,1.10),(.05,.04,.14),mat("red",1,.5)); limb(e,(.42,.42,2.1),(.42,.42,2.6),.045,.045,mat("dark")); [box(e,(0,-.552,.42+.07*i),(.42,.012,.025),b) for i in range(4)]
def warnbake(x,y,rz=0,licht=True):
    e=ding(None,(x,y,0),rz); box(e,(0,0,.05),(.42,.28,.10),mat("dark")); box(e,(0,0,.62),(.24,.03,.95),mat("white")); [box(e,(0,-.018,.27+.19*i),(.24,.006,.095),mat("red"),(0,.0,0)) for i in range(5)]
    if licht: lathe(e,[(.05,0),(.085,.02),(.085,.13),(.04,.17)],mat("gold",1,1.6),n=8,loc=(0,0,1.10)); box(e,(0,0,1.095),(.16,.08,.03),mat("dark"))
def laterne(x,y,rz=0): e=ding(None,(x,y,0),rz); lathe(e,[(.09,0),(.08,.7),(.05,.75),(.045,4.1)],mat("gruen"),n=8); rohr(e,[(0,0,4.1),(.25,0,4.35),(.7,0,4.4)],.035,mat("gruen")); box(e,(.85,0,4.38),(.5,.2,.10),mat("grey")); box(e,(.85,0,4.325),(.42,.15,.02),mat("white",1,1.2))
def baum(x,y,h=3.2,sd=1,z=0):
    R_=random.Random(sd); m=mat("leder",2)
    def ast(p,d,l,r_,n):
        q=(p[0]+d[0]*l,p[1]+d[1]*l,p[2]+d[2]*l); limb(None,p,q,r_,r_*.62,m)
        if n: [ast(q,Vector((d[0]+R_.uniform(-.75,.75),d[1]+R_.uniform(-.4,.4),d[2]+R_.uniform(-.25,.35))).normalized(),l*R_.uniform(.58,.78),r_*.6,n-1) for _ in range(3)]
    ast((x,y,z),Vector((.03,0,1)),h*.36,.10,3)
def muelltonne(x,y,m_,rz=0,auf=0): e=ding(None,(x,y,0),rz); box(e,(0,0,.52),(.48,.52,.92),mat("dark")); box(e,(0,-.01,1.0),(.54,.60,.07),mat(m_),(auf,0,0)); [lathe(e,[(.10,-.03),(.10,.03)],mat("dark"),n=8,loc=(q*.22,.24,.10),rot=(0,pi/2,0)) for q in(-1,1)]; box(e,(0,-.264,.70),(.20,.005,.14),mat("white"))
def container(x,y,rz=0):
    e=ding(None,(x,y,0),rz); g=mat("gold"); box(e,(0,0,.10),(2.1,1.3,.06),g); [box(e,(0,q*.68,.52),(2.5,.05,.85),g,us=1) for q in(-1,1)]; [box(e,(q*1.2,0,.55),(.05,1.34,.80),g,(0,q*.32,0)) for q in(-1,1)]; [box(e,(-1.0+.4*i,-.72,.52),(.06,.05,.85),mat("yel")) for i in range(6)]; box(e,(0,-.755,.58),(1.1,.01,.30),mat("d_eltern",1,.2)) if 0 else None
    R_=random.Random(3)
    for i in range(26): box(e,(R_.uniform(-.95,.95),R_.uniform(-.5,.5),.85+R_.uniform(0,.28)),(R_.uniform(.1,.5),R_.uniform(.08,.2),R_.uniform(.05,.14)),mat(R_.choice(["ziegel","oak","ply","grey","white","tuerkis","karton"])),(R_.uniform(-.6,.6),R_.uniform(-.6,.6),R_.uniform(0,3)))
    lathe(e,[(.10,0),(.19,.10),(.20,.22),(.17,.24)],mat("white"),.8,1,n=8,loc=(-.45,-.2,1.08),rot=(.35,.3,0)); box(e,(-.45,.04,1.38),(.34,.14,.30),mat("white"),(.35,.3,0))   # Kloschuessel
    rohr(e,[(.5,0,.9),(.75,-.1,1.5),(.95,-.1,1.45)],.03,mat("chrom"))
def geruest(x,y,w,et,t=.8):
    n=int(w/1.5)+1; s=mat("chrom")
    for i in range(n):
        X_=x+i*w/(n-1)
        for q in(0,t): limb(None,(X_,y+q,0),(X_,y+q,et*1.9+1.0),.028,.028,s); box(None,(X_,y+q,.02),(.2,.2,.04),mat("oak"))
        for e_ in range(et): limb(None,(X_,y,1.9+1.9*e_),(X_,y+t,1.9+1.9*e_),.022,.022,s)
    for e_ in range(et):
        z=1.9+1.9*e_; [box(None,(x+w/2,y+.13+.26*i,z+.04),(w+.3,.24,.05),mat("oak",1),us=.8) for i in range(3)]; [limb(None,(x,y,z+h_),(x+w,y,z+h_),.022,.022,s) for h_ in(.5,1.0)]; box(None,(x+w/2,y-.02,z+.13),(w,.03,.16),mat("gold"),us=.6); limb(None,(x,y,z-1.7),(x+w/(n-1),y,z),.018,.018,s)
def bauzaun(x,y,n,rz=0,pl=(),lam=None):
    e=ding(None,(x,y,0),rz); s=mat("chrom"); g=alpha("d_gitter")
    for i in range(n):
        x0=i*1.75; rohr(e,[(x0,0,.15),(x0,0,1.75),(x0+1.68,0,1.75),(x0+1.68,0,.15),(x0,0,.15)],.02,s); box(e,(x0+.84,0,.95),(1.66,.002,1.58),g)
        box(e,(x0-.02,0,.06),(.24,.62,.12),mat("d_beton",1),us=.6)
        if i in pl: box(e,(x0+.84,-.03,1.12),(1.56,.01,.62),mat("d_plane",1,.18))
def flaeche(par,P,N,uv,m,name="f"):   # Gitterflaeche: P Punkte, N Vierecke, uv je Punkt
    me=bpy.data.meshes.new(name); me.from_pydata(P,[],N); l=me.uv_layers.new()
    for i,lo in enumerate(me.loops): l.data[i].uv=uv[lo.vertex_index]
    return obj(me,par,m,smooth=False)
def karosse(e,rad=0):   # Peugeot Partner 2006: gewoelbter Kasten aus Laengsschnitt und Breitenverlauf
    PR=[(-1.84,.26),(-1.90,.34),(-1.91,.52),(-1.88,.645),(-1.83,.665),(-1.79,.80),(-1.70,.90),(-1.42,1.00),(-1.13,1.07),(-.86,1.34),(-.62,1.575),(-.42,1.645),(.0,1.685),(.7,1.69),(1.3,1.665),(1.52,1.60),(1.60,1.30),(1.645,.95),(1.66,.58),(1.70,.55),(1.70,.36),(1.64,.26)]
    W=lambda z:.74-.02*max(0,(.5-z)/.3) if z<.95 else .74-.115*((z-.95)/.74)**1.25
    def pu(x,z,t):   # t -1..1 quer
        a=abs(t); f=max(0,min(1,(-1.25-x)/.6)); h=max(0,(x-1.3)/.4); return (x+.27*f*a**3+.07*h*a**4,t*W(z),z-(.05*a**6 if z>1.5 else .05*a**4*f if z>.7 else 0))
    T=[-1,-.94,-.8,-.5,-.17,.17,.5,.8,.94,1]; n=len(T)
    def streifen(i0,i1,m,uvf):
        P=[];U=[]
        for i in range(i0,i1+1):
            for t in T: p=pu(*PR[i],t); P.append(p); U.append(uvf(p,(i-i0)/(i1-i0),t))
        flaeche(e,P,[(r*n+c,r*n+c+1,(r+1)*n+c+1,(r+1)*n+c) for r in range(i1-i0) for c in range(n-1)],U,m)
    yz=lambda z0,z1:(lambda p,s,t:(.5+p[1]/1.5,(p[2]-z0)/(z1-z0)))
    streifen(0,6,mat("p_front",1,.08),lambda p,s,t:(.5-p[1]/1.5,(p[2]-.20)/.82)); streifen(6,8,mat("p_haube",1,.08),lambda p,s,t:(.5-t*.5,s)); streifen(8,10,mat("p_scheibe",1,.12),lambda p,s,t:(.5-t*.5,s)); streifen(10,15,mat("p_lack",1,.05),lambda p,s,t:(.5+t*.5,s*2)); streifen(15,21,mat("p_heck",1,.08),lambda p,s,t:(.5+p[1]/1.5,(p[2]-.20)/1.56))
    for q in(-1,1):
        K_=[pu(*PR[i],q) for i in range(1,21)]; K_=[p for i,p in enumerate(K_) if i==0 or p[0]>max(r[0] for r in K_[:i])+.004]; P=[];U=[];L_=8
        for x,_,zt in K_:
            zs=[.26,.26+(min(zt,.95)-.26)*.5,min(zt,.95)]; zs+=[zs[2]+(zt-zs[2])*k_/5 for k_ in range(1,6)]
            for z in zs: P.append((x,q*(W(z)+.0),z)); U.append(((x+1.92)/3.64,(z-.20)/1.56))
        flaeche(e,P,[(r*L_+c,(r+1)*L_+c,(r+1)*L_+c+1,r*L_+c+1) for r in range(len(K_)-1) for c in range(L_-1)],U,mat(SEITE if q<0 else "p_seite2",1,.10))
        # Scheinwerfer, Spiegel, Raeder
        au=lambda x,z,t,d_=.012:(lambda p:(p[0]-d_,p[1]+q*d_*.6,p[2]+d_*.4))(pu(x,z,t)); RZ=[(-1.835,.668,.50,.97),(-1.79,.80,.52,.975),(-1.70,.90,.60,.98),(-1.52,.968,.80,.985)]; H=[]; HU=[]
        for i_,(x_,z_,ta,tb) in enumerate(RZ):
            for c_ in range(6): H.append(au(x_,z_,q*(ta+(tb-ta)*c_/5),.018)); HU.append((c_/5,i_/3))
        flaeche(e,H,[(r_*6+c_,r_*6+c_+1,(r_+1)*6+c_+1,(r_+1)*6+c_) for r_ in range(3) for c_ in range(5)],HU,mat("p_licht",1,.55))
        lathe(e,[(.05,-.11),(.10,-.06),(.10,.06),(.05,.10)],mat("dark"),.55,1,n=8,loc=(-.96,q*.86,1.13)); box(e,(-.955,q*.76,1.07),(.07,.10,.05),mat("dark")); box(e,(-.905,q*.865,1.13),(.01,.13,.13),mat("d_pfuetze"))
        for X_ in(-1.16,1.06):
            r_=ding(e,(X_,q*.655,.285)); r_.rotation_euler=(0,rad,0); lathe(r_,[(.16,-.10),(.265,-.095),(.285,-.05),(.285,.05),(.265,.095),(.16,.10)],mat("dark"),n=8,rot=(pi/2,0,0)); R_=.235; flaeche(r_,[(R_*cos(a*pi/6),q*.103,R_*sin(a*pi/6)) for a in range(12)],[tuple(range(12))],[(.5+.5*cos(a*pi/6),.5+.5*sin(a*pi/6)) for a in range(12)],mat("p_felge",1,.12)); lathe(e,[(.30,-.05),(.33,0)],mat("dark"),n=8,loc=(X_,q*.69,.30),rot=(pi/2,0,0))
    box(e,(0,0,.24),(3.2,1.2,.08),mat("dark")); p=pu(-1.80,.785,0); flaeche(e,[(p[0]-.035,-.085,.70),(p[0]-.035,.085,.70),(p[0]-.0,.085,.87),(p[0]-.0,-.085,.87)],[(0,1,2,3)],[(1,0),(0,0),(0,1),(1,1)],mat("p_wappen",1,.35))
    [limb(e,(-1.16,y0,1.065),(-1.02,y0+.50,1.19),.014,.010,mat("dark")) for y0 in(-.58,.02)]; limb(e,(-.35,.3,1.66),(.05,.42,2.05),.008,.004,mat("dark"))
def transporter(x,y,rz=0,s=1,offen=True,leer=0):   # Front nach -x; rollende Raeder ueber die Strecke
    e=ding(None,(x,y,0),rz,s); karosse(e,-x/.285)
    for X_ in(-.5,.35,1.2): limb(e,(X_,-.60,1.80),(X_,.60,1.80),.02,.02,mat("chrom")); [limb(e,(X_,q*.58,1.64),(X_,q*.58,1.82),.02,.02,mat("dark")) for q in(-1,1)]
    for q in(-.50,-.18): limb(e,(-.95,q,1.86),(1.60,q,1.86),.022,.022,mat("oak"))
    for i in range(9): limb(e,(-.85+.29*i,-.50,1.86),(-.85+.29*i,-.18,1.86),.014,.014,mat("oak"))
    [limb(e,(-.85,.10+.10*i,1.87),(1.80+.1*(i%2),.10+.10*i,1.87),.045,.045,mat(["orange","grey","orange","chrom"][i])) for i in range(4)]; box(e,(1.85,.15,1.78),(.02,.10,.16),mat("red",1,.5)); lathe(e,[(.05,0),(.085,.02),(.07,.13),(.03,.15)],mat("orange",1,1.2),n=8,loc=(-.45,0,1.64)); return e
def nachbarin(x,y,z):   # lehnt mit Kissen im Fenster und schaut zu
    e=ding(None,(x,y,z),0,1.35); box(e,(0,0,0),(.62,.20,.10),mat("red")); lathe(e,[(.20,.02),(.22,.18),(.12,.34)],mat("lila"),1,.6,n=8,loc=(0,.06,0)); lathe(e,[(.05,.33),(.11,.40),(.115,.50),(.07,.58)],mat("haut"),n=8,loc=(0,.02,0)); lathe(e,[(.12,.47),(.145,.55),(.10,.66),(.03,.69)],mat("white"),n=8,loc=(0,.05,0)); [limb(e,(q*.20,.03,.20),(q*.08,-.14,.07),.05,.04,mat("lila")) for q in(-1,1)]; [box(e,(q*.04,-.09,.50),(.06,.02,.05),mat("dark")) for q in(-1,1)]
def katze(x,y,z,rz=0,m_="dark"):
    e=ding(None,(x,y,z),rz); lathe(e,[(.07,0),(.085,.08),(.05,.20)],mat(m_),.9,1.2,n=8); lathe(e,[(.03,0),(.062,.04),(.055,.09),(.02,.12)],mat(m_),n=8,loc=(0,-.04,.19)); [lathe(e,[(.018,0),(.002,.05)],mat(m_),n=4,loc=(q*.035,-.04,.29)) for q in(-1,1)]; [box(e,(q*.022,-.10,.25),(.014,.008,.012),mat("gold",1,2)) for q in(-1,1)]; rohr(e,[(0,.08,.02),(.10,.14,.02),(.18,.10,.05)],.016,mat(m_))
def saecke(x,y,n,z=0,rz=0): [box(None,(x+.02*(i%2),y,z+.07+.13*i),(.62,.42,.13),mat("d_sack"),(0,.02*(-1)**i,rz+.06*(-1)**i)) for i in range(n)]
def steine(x,y,z,nx,ny,nz): [box(None,(x+.25*i+r_.uniform(-.008,.008),y+.13*j,z+.045+.085*k_),(.235,.115,.075),mat("ziegel",1),us=.35) for r_ in[random.Random(5)] for i in range(nx) for j in range(ny) for k_ in range(nz) if not(k_==nz-1 and r_.random()<.45)]
def streu(X,Y0,Y1,B,n,was,sd=1):   # Kleinkram auf dem Boden
    R_=random.Random(sd)
    for i in range(n):
        x,y=X+R_.uniform(-B,B),R_.uniform(Y0,Y1); w=R_.choice(was); a=R_.uniform(0,3)
        if w=="stein": lathe(None,[(.04,0),(.045,.025),(.02,.05)],mat("stein"),n=6,loc=(x,y,0),rot=(0,0,a))
        elif w=="blatt": box(None,(x,y,.006),(.07,.045,.004),mat(R_.choice(["orange","leder","gold"])),(0,0,a))
        elif w=="kippe": limb(None,(x,y,.012),(x+.05*cos(a),y+.05*sin(a),.012),.007,.007,mat("white"))
        elif w=="nagel": limb(None,(x,y,.008),(x+.07*cos(a),y+.07*sin(a),.008),.004,.004,mat("chrom"))
        elif w=="brett": box(None,(x,y,.015),(.40,.08,.025),mat("oak",1),(0,0,a),us=.5)
        elif w=="schnee": lathe(None,[(.16,0),(.12,.03),(.03,.045)],mat("white"),1.4,1,n=7,loc=(x,y,0),rot=(0,0,a))
        elif w=="zettel": box(None,(x,y,.008),(.14,.10,.004),mat("zeitung"),(0,0,a))
def hausreihe(x,y,w,h,tex,rz=0,t=3.2,dach=1.5,knt=True):
    e=ding(None,(x,y,0),rz); box(e,(0,0,h/2),(w,t,h),mat(tex,1)); prisma(e,(0,0,h),(w,t,dach),mat("d_dach",1),mat("d_putz")); box(e,(w*.28,-.2,h+dach*.95),(.34,.34,.8),mat("ziegel",1),us=.5); box(e,(0,-t/2-.12,h-.02),(w+.3,.12,.10),mat("grey")); box(e,(-w*.2,-t*.27,h+dach*.52),(.5,.05,.55),mat("win"),(-.75,0,0)); limb(e,(-w*.35,0,h+dach),(-w*.35,0,h+dach+.9),.015,.015,mat("dark")); [limb(e,(-w*.35-.25,0,h+dach+.5+.15*i),(-w*.35+.25,0,h+dach+.5+.15*i),.01,.01,mat("dark")) for i in range(3)]; return e
def strasse(X):
    box(None,(X,-3.0,-.06),(16,9.0,.1),mat("d_asphalt",1),us=2.4); box(None,(X,2.2,-.02),(16,1.7,.14),mat("d_gehweg",1),us=1.3); box(None,(X,1.36,.0),(16,.14,.20),mat("d_beton",1),us=1); box(None,(X,7,-.05),(16,8,.1),mat("d_matsch",1),us=3)
    box(None,(X,22,5.6),(34,.1,15.5),mat("d_himmel",1,.85)); [box(None,(X-7+1.5*i,-2.6,-.006),(.8,.10,.006),mat("white")) for i in range(10)]
    lathe(None,[(.30,0),(.30,.008)],mat("dark"),n=12,loc=(X+.95,-1.6,-.008)); [box(None,(X+.95,-1.72+.08*i,.002),(.36,.02,.004),mat("grey")) for i in range(4)]
    for px,py,sx,sy in((-1.1,-2.9,.9,.45),(1.5,-1.9,.8,.35)): lathe(None,[(.5,0),(.48,.006)],mat("d_pfuetze"),sx,sy,n=8,loc=(X+px,py,-.010))   # Pfuetzen
    # Rohbau mit Geruest
    z=mat("d_ziegel",1); 
    for zz,hh in((0,2.7),(2.9,2.5)):
        for x0,ww in((-.9,1.0),(1.15,1.1),(3.3,1.0)): box(None,(X+x0,6.0,zz+hh/2),(ww,.3,hh),z,us=1.1)
        box(None,(X+1.2,6.0,zz+.45),(5.2,.28,.9),z,us=1.1); box(None,(X+1.2,6.0,zz+hh-.2),(5.2,.32,.4),mat("d_beton",1),us=1.4); box(None,(X+1.2,8.0,zz+hh+.1),(5.4,4.2,.2),mat("d_beton",1),us=2); box(None,(X+1.2,9.8,zz+hh/2),(5.2,.2,hh),mat("dark"))
    for i in range(6): e=ding(None,(X-1.1+.92*i,7.6,5.5)); [limb(e,(0,q*1.9,0),(0,0,1.5),.06,.06,mat("oak")) for q in(-1,1)]
    limb(None,(X-1.2,7.6,7.0),(X+3.7,7.6,7.0),.07,.07,mat("oak")); geruest(X-1.5,4.7,5.4,2); box(None,(X+1.15,4.64,2.55),(2.6,.02,.80),mat("d_plane",1,.15))
    # Richtkranz-Ersatz: leere Kiste am Seil, Kabel aus dem Fenster
    rohr(None,[(X+.1,5.7,3.9),(X+.05,4.5,3.1),(X+.1,4.4,1.5),(X-.1,4.0,.05),(X-.6,3.1,.04)],.018,mat("orange"))
    hausreihe(X-4.8,8.4,4.2,4.9,"d_haus1",.10); hausreihe(X-9.0,9.0,4.0,5.3,"d_haus3",.14); hausreihe(X+6.6,8.8,4.3,4.6,"d_haus2",-.10); hausreihe(X-1.5,15,4.6,5.6,"d_haus4"); hausreihe(X+4.0,15.5,4.6,5.0,"d_haus1")
    nachbarin(X-3.48,6.72,3.12)
    # Kran
    k=mat("gold"); K0=(X+5.3,13); [limb(None,(K0[0]+a*.28,K0[1]+b*.28,0),(K0[0]+a*.28,K0[1]+b*.28,10.4),.05,.05,k) for a in(-1,1) for b in(-1,1)]; [limb(None,(K0[0]+(-1)**i*.28,K0[1]-.28,.6*i),(K0[0]-(-1)**i*.28,K0[1]-.28,.6*i+.6),.03,.03,k) for i in range(17)]
    limb(None,(K0[0]+2.4,K0[1],10.3),(K0[0]-8.5,K0[1],10.3),.07,.07,k); limb(None,(K0[0]+.3,K0[1],11.3),(K0[0]-8.5,K0[1],10.4),.04,.04,k); [limb(None,(K0[0]-8.5+.7*i,K0[1],10.3),(K0[0]-8.15+.7*i,K0[1],10.42+.045*i),.025,.025,k) for i in range(12)]; box(None,(K0[0]+2.0,K0[1],9.9),(.9,.5,.8),mat("d_beton")); box(None,(K0[0],K0[1]-.35,9.7),(.7,.6,.8),mat("win"))
    bauzaun(X-5.2,3.35,2,0,()); bauzaun(X+1.4,3.3,3,0,(1,)); box(None,(X-2.15,3.28,1.15),(.86,.02,1.06),mat("d_bautafel",1,.25)); [limb(None,(X-2.15+q*.34,3.32,0),(X-2.15+q*.34,3.32,1.7),.03,.03,mat("oak")) for q in(-1,1)]; box(None,(X+2.2,3.24,1.1),(.72,.02,.45),mat("d_eltern",1,.25))
    dixi(X-3.35,4.35,.12); container(X+4.0,2.3,-.05); mischer(X-.95,3.05,.5); palette(X+.25,3.0,rz=.1); steine(X-.15,2.75,.12,4,4,5); saecke(X-3.1,2.5,5,rz=.2); lathe(None,[(.75,0),(.55,.25),(.25,.48),(.04,.56)],mat("sand"),1.3,1,n=9,loc=(X-1.9,4.5,0)); schaufel(X-1.75,4.3,.28,.25,.2); karre(X-4.1,2.2,2.7)
    laterne(X+3.1,1.72,2.9); limb(None,(X-3.75,1.75,0),(X-3.75,1.75,2.7),.03,.03,mat("grey")); box(None,(X-3.75,1.71,2.62),(.95,.02,.24),mat("d_strasse",1,.3)); box(None,(X-3.75,1.71,2.15),(.44,.02,.44),mat("d_halt",1,.3),(0,0,0))
    muelltonne(X+1.9,1.95,"gold",.1,.35); muelltonne(X+2.45,1.98,"blau",-.08); huetchen(X-2.3,1.0); huetchen(X+2.55,.4,.3); huetchen(X+1.75,-.75,1.2,um=True); warnbake(X-2.95,.75,.15); box(None,(X-6.4,4.4,.6),(3.0,.5,1.2),mat("d_hecke",1),us=.8); baum(X-6.0,5.6,4.6,4); baum(X+5.6,6.2,5.0,8); baum(X+2.3,12,5.4,11)
    katze(X+2.47,1.95,1.03,.3); kasten(X+1.15,1.72,.05,.3); kasten(X+1.13,1.70,.33,.15); becher(X+1.1,1.60,.61); flasche(X+.75,1.5,.09,pi/2,rz=.7)
    limb(None,(X-8,7,6.2),(X+8,6.2,6.6),.012,.012,mat("dark")); limb(None,(X-8,7.1,6.0),(X+8,6.3,6.4),.012,.012,mat("dark"))
    streu(X,-2.4,3.0,3.6,58,["blatt","blatt","kippe","stein","zettel","schnee","brett"],4)
def kabine(X):   # Blick von vorn durch die Scheibe; Fahrer sitzt im Bild rechts
    w=mat("p_lack",1); dk=mat("dark"); da=mat("d_dash",1); hi=mat("d_autohimmel",1)
    box(None,(X,1.05,1.3),(2.5,.06,2.0),mat("d_blech",1),us=1.3); box(None,(X,.2,1.98),(2.3,1.9,.05),hi,us=.8); box(None,(X,9,2.2),(12,.1,12),mat("d_himmel",1,.8))
    for x_ in(-.66,0,.62): box(None,(X+x_,.42,1.02),(.56 if x_ else .44,.22,1.0),mat("d_sitz",1),(-.12,0,0),us=.6); box(None,(X+x_,.52,1.62),(.30,.14,.24),mat("d_sitz",1),us=.5)
    # Saeulen, Scheibenrahmen, Dachkante, Haube, Wischer
    for q in(-1,1): limb(None,(X+q*1.22,-.95,1.02),(X+q*1.04,-.45,2.0),.05,.05,w); box(None,(X+q*1.16,.1,.90),(.08,1.7,.50),da,us=.6); limb(None,(X+q*1.12,.45,1.1),(X+q*1.08,.45,2.0),.06,.06,w); box(None,(X+q*1.50,-.55,1.28),(.26,.12,.36),dk); box(None,(X+q*1.50,-.615,1.28),(.20,.01,.29),mat("luft"))
    box(None,(X,-.48,2.06),(2.35,.22,.12),mat("d_dachkante",1)); box(None,(X,-.99,.97),(2.5,.10,.08),dk); flaeche(None,[(X+c*(1.17-.10*(r_/5)**3),-1.02-.16*r_,.955-.006*r_*r_-.05*abs(c)**4) for r_ in range(6) for c in(-1,-.9,-.6,-.2,.2,.6,.9,1)],[(r_*8+c,(r_+1)*8+c,(r_+1)*8+c+1,r_*8+c+1) for r_ in range(5) for c in range(7)],[(.5+(c*.5-.05)*1.25,.84-.84*r_/5) for r_ in range(6) for c in(-1,-.9,-.6,-.2,.2,.6,.9,1)],mat("p_haube",1,.16)); box(None,(X,-1.35,.62),(2.25,.7,.3),mat("p_lack",1)); box(None,(X,-1.74,.62),(1.7,.02,.24),dk); [box(None,(X,-1.755,.56+.05*i),(1.66,.02,.014),mat("grey")) for i in range(4)]; box(None,(X,-1.77,.64),(.62,.02,.15),mat("d_marke",1,.2)); [box(None,(X+q*1.05,-1.74,.64),(.34,.04,.22),mat("gold",1,.9)) for q in(-1,1)]; box(None,(X,-1.80,.40),(2.5,.16,.20),dk); box(None,(X,-1.89,.40),(.52,.01,.12),mat("d_kenn",1,.2)); [limb(None,(X+x_,-1.02,1.01),(X+x_+.66,-.93,1.15),.014,.010,dk) for x_ in(-.95,.12)]; [limb(None,(X+x_+.2,-1.00,1.035),(X+x_+1.0,-.95,1.06),.008,.008,dk) for x_ in(-.95,.12)]
    for i_,(y_,m_) in enumerate(((-.35,"orange"),(-.18,"orange"),(.0,"oak"),(.2,"grey"))): limb(None,(X-1.0+.45*i_,-.62,2.27),(X-.9+.45*i_,1.2,2.27),.06,.06,mat(m_))
    limb(None,(X-1.1,-.40,2.18),(X+1.1,-.40,2.18),.02,.02,dk); lathe(None,[(.07,0),(.11,.03),(.09,.17),(.03,.2)],mat("orange",1,1.4),n=8,loc=(X+.95,-.35,2.13))
    # Armaturenbrett voller Kram
    box(None,(X,-.72,1.00),(2.3,.46,.08),da,us=.5); box(None,(X,-.50,.80),(2.3,.10,.40),da,us=.5); R_=random.Random(8)
    lathe(None,[(.0,-.0)]+[(.19,-.015),(.205,0),(.19,.015)],dk,n=8,loc=(X+.62,-.42,1.02),rot=(-1.05,0,0),cap=False); box(None,(X+.62,-.42,1.02),(.34,.03,.05),dk,(-1.05+pi/2,0,0)); lathe(None,[(.05,-.02),(.05,.02)],mat("grey"),n=8,loc=(X+.62,-.43,1.02),rot=(-1.05,0,0))
    becher(X-.18,-.72,1.04,s=1.25); becher(X-.05,-.66,1.04,s=1.25); becher(X+.93,-.76,1.04,s=1.2); box(None,(X-.62,-.74,1.06),(.38,.26,.03),mat("zeitung"),(0,0,.25)); box(None,(X-.58,-.72,1.09),(.28,.20,.02),mat("d_plan",1),(0,0,-.2)); box(None,(X-.90,-.68,1.13),(.16,.13,.18),mat("karton"),(0,0,.3)); [lathe(None,[(.045,-.02),(.055,.0),(.03,.03)],mat("brot"),n=7,loc=(X-.90+.05*i,-.68,1.23+.01*i)) for i in(-1,1)]
    limb(None,(X+.18,-.82,1.06),(X+.44,-.70,1.06),.012,.012,mat("gold")); box(None,(X+.30,-.84,1.055),(.34,.03,.018),mat("gold"),(0,0,-.1)); flasche(X+.12,-.60,1.08,pi/2,rz=.9); box(None,(X+.28,-.66,1.08),(.10,.07,.08),mat("red")); [limb(None,(X+.25+.02*i,-.66,1.10),(X+.25+.02*i,-.66,1.17),.006,.006,mat("white")) for i in range(4)]; [lathe(None,[(.016,0),(.014,.012)],mat("gold"),n=6,loc=(X+R_.uniform(-.4,1.0),R_.uniform(-.88,-.55),1.04)) for _ in range(12)]
    e=ding(None,(X+.02,-.82,1.04),-.3,1.25); lathe(e,[(.05,0),(.06,.05),(.04,.09)],mat("oak"),.8,1.4,n=8); [box(e,(q*.035,-.06,.015),(.025,.05,.03),mat("oak")) for q in(-1,1)]   # Wackeldackel-Koerper
    # Spiegel, Sonnenblende mit Zetteln, Foto, Lichterkette-Rest, Werkzeug an der Trennwand
    box(None,(X+.05,-.50,1.90),(.34,.04,.11),dk); [box(None,(X+x_,-.40,1.93),(.60,.03,.16),hi,(.5,0,0),us=.5) for x_ in(-.62,.68)]; box(None,(X-.72,-.44,1.91),(.15,.01,.12),mat("zeitung"),(.5,.1,0)); box(None,(X+.80,-.44,1.91),(.14,.01,.14),mat("d_kalender"),(.5,-.1,0))
    for i,(x_,z_) in enumerate(((-.34,1.75),(.30,1.78))): limb(None,(X+x_,1.0,z_),(X+x_,1.0,z_-.45),.018,.018,mat("oak")); box(None,(X+x_,.99,z_-.47),(.20,.06,.07),mat("chrom"))
    box(None,(X-.34,1.0,1.28),(.10,.03,.10),mat("red")); box(None,(X+1.02,.98,1.62),(.26,.02,.17),mat("d_eltern",1,.2)); [limb(None,(X-.98+.03*i,.98,1.85),(X-1.02+.03*i,.96,1.30-.1*(i%2)),.012,.012,mat(["red","blau","gruen","orange"][i])) for i in range(4)]
    hausreihe(X-4.2,6.5,3.6,4.2,"d_haus2",.1); hausreihe(X+4.3,6.5,3.6,4.4,"d_haus4",-.1); baum(X+2.4,4.5,3.4,5); baum(X-2.6,5.0,3.0,9)
    R_=random.Random(2); [lathe(None,[(.002,-.009),(.005,0),(.002,.006)],mat("luft"),n=5,loc=(X+x_,-.93+.5*(z_-1.05)/.95,z_)) for x_,z_ in((R_.uniform(-1.05,1.05),R_.uniform(1.15,1.95)) for _ in range(34))]   # Tropfen auf der Scheibe
def innen(X):
    b=mat("d_beton",1); z=mat("d_ziegel",1); o_=mat("oak",1)
    box(None,(X,1.4,-.05),(7,9.0,.1),mat("g_estrich",1),us=1.8); box(None,(X,1.4,3.02),(7,9,.12),b,us=1.6); box(None,(X-2.15,1.0,1.5),(.16,8,3),mat("d_wand",1),us=3.0)
    # Rueckwand mit Fensterloch links, Durchgang rechts
    for x_,w_,z_,h_ in((-1.90,.50,1.5,3.0),(-1.05,1.2,.45,.9),(-1.05,1.2,2.70,.64),(.10,1.1,1.5,3.0),(1.15,1.0,2.62,.76),(2.1,.9,1.5,3.0)): box(None,(X+x_,2.9,z_),(w_,.28,h_),z,us=1.0)
    box(None,(X-1.05,2.86,2.33),(1.5,.34,.16),b,us=.9); box(None,(X+1.15,2.86,2.18),(1.3,.34,.16),b,us=.9); box(None,(X-1.05,2.82,.93),(1.3,.40,.06),b,us=.8); box(None,(X+2.45,1.0,1.5),(.16,8,3),z,us=1.1)
    for i in range(3): limb(None,(X-.05+1.1*i*.35,2.3,0),(X-.05+1.1*i*.35,2.3,0),.01,.01,b)
    for x_,y_ in((-.35,1.9),(1.95,1.2)): limb(None,(X+x_,y_,0),(X+x_,y_,1.7),.045,.045,mat("red")); limb(None,(X+x_,y_,1.6),(X+x_,y_,2.94),.033,.033,mat("chrom")); box(None,(X+x_,y_,2.95),(.22,.22,.03),mat("red")); box(None,(X+x_,y_,.01),(.22,.22,.03),mat("red"))   # Deckenstuetzen
    # hinterer Raum und draussen
    box(None,(X+1.3,6.2,1.5),(3.2,.2,3),mat("d_putz",1),us=2); box(None,(X+2.9,4.8,1.5),(.2,3.4,3),mat("d_putz",1),us=2); box(None,(X,13,3.4),(26,.1,10),mat("d_himmel",1,1.0)); box(None,(X-1.2,8,-.1),(9,9,.1),mat("d_matsch",1),us=2.5)
    hausreihe(X-2.8,10.6,4.2,3.6,"d_haus1",.1); baum(X-1.2,6.6,3.6,3); geruest(X-3.4,4.2,3.0,1,.6); dixi(X-1.95,7.2,.25)
    eimer(X+1.5,4.6,"white","white",1.1); [limb(None,(X+.95+q*.18,5.2,0),(X+.95+q*.14,5.6,2.2),.03,.03,o_) for q in(-1,1)]; [box(None,(X+.95,5.22+.06*i,.3+.32*i),(.34,.04,.05),o_) for i in range(6)]; al_lampe(X+2.0,4.6)
    # Technik: Rohre, Kabel, Schlitze, Sicherungskasten
    for i,(m_,r_) in enumerate((("orange",.055),("chrom",.025),("chrom",.025),("blau",.022))): rohr(None,[(X-2.02,-.6,2.55-.12*i),(X-2.02,2.60-.05*i,2.55-.12*i),(X+.30+.06*i,2.66-.03*i,2.55-.12*i),(X+.30+.06*i,2.66-.03*i,.02)],r_,mat(m_))
    box(None,(X+.02,2.72,1.62),(.46,.12,.62),mat("grey")); box(None,(X+.02,2.65,1.62),(.38,.02,.52),mat("dark")); [box(None,(X-.12+.048*(i%7),2.635,1.74-.16*(i//7)),(.036,.03,.08),mat(["white","blau","white","red"][i%4],1,.2)) for i in range(14)]; R_=random.Random(6)
    for i,m_ in enumerate(["red","blau","gold","gruen","red","dark","orange","white"]):
        p=[(X-.15+.05*i,2.64,1.36)]; [p.append((p[-1][0]+R_.uniform(-.13,.13),2.60-.07*j,p[-1][2]-R_.uniform(.14,.34))) for j in range(4)]; rohr(None,p,.011,mat(m_))
    for i,(x_,y_,l_) in enumerate(((-.9,.9,.75),(.55,1.4,.55),(1.5,.5,.8))): rohr(None,[(X+x_,y_,2.96),(X+x_+.03,y_,2.96-l_*.6),(X+x_-.02,y_,2.96-l_)],.010,mat("dark")); [limb(None,(X+x_-.02,y_,2.96-l_),(X+x_-.02+q*.05,y_-.02,2.88-l_),.007,.007,mat(c_)) for q,c_ in((-1,"blau"),(0,"gold"),(1,"red"))]
    rohr(None,[(X+.55,1.4,2.41),(X+.55,1.4,2.34)],.02,mat("dark")); lathe(None,[(.02,-.05),(.05,0),(.03,.05)],mat("white",1,5),n=8,loc=(X+.55,1.4,2.28))
    # Zettelwand, Plan, Kalender, Radio, Werkbank
    box(None,(X+.02,2.64,2.16),(.50,.012,.28),mat("d_eltern",1,.25),(0,.04,0)); box(None,(X-1.72,2.74,1.72),(.34,.012,.44),mat("d_kalender",1,.25),(0,-.05,0)); [box(None,(X-.33+.04*q,2.74,1.55-.16*q),(.12,.01,.13),mat(m_),(0,.1*q,0)) for q,m_ in enumerate(("gold","rosa","tuerkis"))]
    box(None,(X-1.10,1.95,.84),(1.15,.62,.06),o_,us=.5); [limb(None,(X-1.10+a*.48,1.95+c_*.22,0),(X-1.10+a*.42,1.95+c_*.18,.82),.03,.03,o_) for a in(-1,1) for c_ in(-1,1)]; box(None,(X-1.25,1.86,.885),(.54,.42,.012),mat("d_plan",1,.2),(0,0,.12)); becher(X-.72,1.80,.87,s=1.2); becher(X-.82,1.96,.87,s=1.2); flasche(X-.62,2.05,.87); box(None,(X-1.58,2.08,1.0),(.30,.13,.22),mat("red")); [lathe(None,[(.05,-.01),(.05,.01)],mat("dark"),n=8,loc=(X-1.58+q*.085,2.00,.98),rot=(pi/2,0,0)) for q in(-1,1)]; limb(None,(X-1.46,2.08,1.1),(X-1.36,2.08,1.42),.006,.004,mat("chrom")); box(None,(X-.98,1.80,.90),(.20,.09,.05),mat("brot")); box(None,(X-.60,1.78,.90),(.07,.16,.05),mat("orange")); schaufel(X-.42,2.52,0,-.10,.04)
    lathe(None,[(.28,-.16),(.28,-.13),(.11,-.13),(.11,.13),(.28,.13),(.28,.16)],o_,n=12,loc=(X+.72,1.95,.28),rot=(pi/2,0,.3)); lathe(None,[(.19,-.12),(.19,.12)],mat("orange"),n=12,loc=(X+.72,1.95,.28),rot=(pi/2,0,.3))   # Kabeltrommel
    palette(X+1.75,2.0,rz=.1,w=.9,t=.7); saecke(X+1.75,2.0,6,.12); steine(X-1.95,.55,0,3,2,4); eimer(X-1.32,.62,"dark","estr"); eimer(X-1.02,.86,"white","dark",.8); huetchen(X+1.55,1.2,um=True,rz=.5,s=.8); karre(X+.95,3.9,-1.9); kasten(X-1.62,1.15,0,.2); katze(X+1.75,1.95,.93,.5,"orange"); box(None,(X+.95,2.45,.02),(1.1,.35,.03),o_,us=.5)
    rohr(None,[(X+.55,1.9,.03),(X+.2,1.3,.02),(X+.5,.7,.02),(X-.1,.3,.02),(X-.6,.5,.02),(X-.9,1.4,.02)],.016,mat("orange"))
    streu(X,-.9,2.5,1.9,46,["nagel","stein","brett","kippe","zettel","stein"],7)
def al_lampe(x,y): limb(None,(x,y,0),(x,y,1.5),.02,.02,mat("chrom")); [limb(None,(x,y,.5),(x+.35*cos(a),y+.35*sin(a),0),.015,.015,mat("chrom")) for a in(0,2.1,4.2)]; box(None,(x,y-.03,1.58),(.34,.10,.24),mat("gold")); box(None,(x,y-.09,1.58),(.28,.02,.18),mat("white",1,4))
# ---------- Baumarkt und Mitbringsel ----------
def palme(e,x,y,z,s=1,w=0):
    q=ding(e,(x,y,z),0,s); lathe(q,[(.13,0),(.17,.24)],mat("ziegel"),n=8); rohr(q,[(0,0,.2),(.03,0,.5),(.0,0,.8),(.06,0,1.05)],.035,mat("leder"))
    for i in range(8): a=i*.785; rohr(q,[(.06,0,1.05),(.06+.22*cos(a),.22*sin(a),1.17+.02*sin(w+i)),(.06+.42*cos(a),.42*sin(a),1.02+.04*sin(w+i))],.022,mat("d_hecke")); box(q,(.06+.30*cos(a),.30*sin(a),1.12),(.34,.10,.012),mat("d_hecke"),(0,.35,a))
def grill(e,x,y,z,s=1): q=ding(e,(x,y,z),0,s); [limb(q,(.05*cos(a),.05*sin(a),.45),(.26*cos(a),.26*sin(a),0),.014,.014,mat("chrom")) for a in(0,2.1,4.2)]; lathe(q,[(.06,.42),(.24,.52),(.27,.62)],mat("red"),n=10); lathe(q,[(.27,.63),(.22,.76),(.06,.84)],mat("red"),n=10); box(q,(0,0,.87),(.12,.03,.04),mat("dark"))
def brille(e,x,y,z,s=1,rx=0,rz=0): q=ding(e,(x,y,z),0,s); q.rotation_euler=(rx,0,rz); [limb(q,(.15*cos(a*.785),0,.20*sin(a*.785)),(.15*cos(a*.785+.785),0,.20*sin(a*.785+.785)),.04,.04,mat("rosa")) for a in range(8)]
def flamingo(e,x,y,z,s=1): q=ding(e,(x,y,z),0,s); lathe(q,[(.03,-.16),(.12,0),(.10,.10),(.02,.2)],mat("rosa"),n=8,rot=(0,pi/2,0),loc=(0,0,.45)); [limb(q,(d_,0,.4),(d_,0,0),.01,.01,mat("gold")) for d_ in(-.03,.05)]; rohr(q,[(-.13,0,.5),(-.22,0,.66),(-.16,0,.82),(-.22,0,.88)],.025,mat("rosa")); limb(q,(-.22,0,.88),(-.30,0,.82),.03,.006,mat("dark"))
def zwerg(e,x,y,z,s=1): q=ding(e,(x,y,z),0,s); lathe(q,[(.11,0),(.13,.12),(.08,.24)],mat("blau"),n=8); lathe(q,[(.05,.22),(.08,.28),(.05,.36)],mat("haut"),n=8); lathe(q,[(.09,.33),(.05,.44),(.005,.58)],mat("red"),n=8); lathe(q,[(.02,.12),(.06,.2),(.05,.27)],mat("white"),n=6,loc=(0,-.06,0))
def ladung(e,w=0):   # alles ausser dem Duebel, aufs Dach geschnallt
    palme(e,.9,.1,1.95,1.0,w); grill(e,.05,-.25,1.92,1.0); flamingo(e,.45,-.5,1.92,1.1); brille(e,-.45,-.5,2.15,1.1,0,.2); zwerg(e,-.75,.1,1.95,1.1); box(e,(-.1,.35,2.1),(.7,.5,.35),mat("karton"),(0,0,.1)); box(e,(1.25,-.4,2.05),(.4,.4,.25),mat("karton"),(0,0,-.2)); rohr(e,[(-.1,-.72,1.75),(-.1,-.35,2.5),(-.1,.4,2.35),(-.1,.72,1.75)],.014,mat("blau"))
def wagen(x,y,rz=0,voll=1):
    e=ding(None,(x,y,0),rz); c=mat("chrom"); box(e,(0,0,.32),(.62,1.0,.05),mat("grey")); [limb(e,(a*.30,b*.48,.06),(a*.30,b*.48,1.0 if b<0 else .36),.016,.016,c) for a in(-1,1) for b in(-1,1)]; limb(e,(-.33,-.48,1.0),(.33,-.48,1.0),.025,.025,mat("orange")); [lathe(e,[(.05,-.02),(.05,.02)],mat("dark"),n=8,loc=(a*.28,b*.44,.05),rot=(0,pi/2,0)) for a in(-1,1) for b in(-1,1)]
    if voll: palme(e,.12,.30,.36,1.0); grill(e,-.14,-.05,.36,1.0); box(e,(.10,-.22,.5),(.34,.30,.30),mat("karton"),(0,0,.2)); brille(e,.14,-.40,.86,.9,0,.3); flamingo(e,-.22,.38,.36,1.1)
    return e
def zelt(x,y,rz=0):   # in Gang 17 wohnt jemand
    e=ding(None,(x,y,0),rz); me=bpy.data.meshes.new("z"); me.from_pydata([(-.55,-.7,0),(.55,-.7,0),(0,-.7,1.0),(-.55,.7,0),(.55,.7,0),(0,.7,1.0)],[],[(0,2,5,3),(1,4,5,2),(3,5,4)]); u=me.uv_layers.new(); [setattr(u.data[i],"uv",((i%4 in(1,2))*1.,(i//2%2)*1.)) for i in range(len(me.loops))]; obj(me,e,mat("gruen"),smooth=False); box(e,(0,.1,.06),(.6,1.0,.10),mat("blau")); box(e,(0,.45,.16),(.4,.25,.10),mat("white"))
    for i in range(5): limb(None,(x-.55+.12*cos(i*1.25),y-1.05+.12*sin(i*1.25),.02),(x-.55,y-1.05,.20),.02,.015,mat("oak"))
    rohr(None,[(x-1.15,y+.3,2.05),(x,y+.3,1.85),(x+1.15,y+.3,2.05)],.01,mat("white")); [box(None,(x-.6+.4*i,y+.3,1.72-.02*abs(i-1.5)),(.24,.012,.28),mat(m_)) for i,m_ in enumerate(("red","white","blau","gold"))]
def baumarkt(X):
    rg=mat("d_regal",1,.10); box(None,(X,5,-.05),(8,18,.1),mat("d_marktboden",1),us=1.6); box(None,(X,5,3.9),(8,18,.1),mat("d_blech",1),us=2); box(None,(X,13.5,2),(8,.1,4),mat("d_ziegel",1),us=1.4); box(None,(X,13.4,2.9),(3.6,.06,.9),mat("d_murkshaus",1,.4))
    for q in(-1,1):
        for j in range(5): y=-1.6+2.9*j; box(None,(X+q*1.75,y+1.4,1.35),(.60,2.8,2.7),rg); [box(None,(X+q*1.44,y+.0,1.4),(.07,.07,2.8),mat("orange")) ]; [box(None,(X+q*1.60+(-q)*.02,y+.5+.62*i,2.86),(.5,.5,.34+.1*(i%3)),mat(["karton","blau","karton","red"][(i+j)%4]),(0,0,.1*i)) for i in range(4)]
        for j in range(4): y=-.9+2.2*j; [lathe(None,[(.09,0),(.10,.20),(.09,.22)],mat(["white","gold","tuerkis","red"][(i+j)%4]),n=8,loc=(X+q*1.36,y+.24*i,0.02 if i%2 else .02)) for i in range(4)]
        for j in range(3): box(None,(X+q*1.40,.9+3.1*j,1.95),(.02,.64,.34),mat("d_angebot",1,.35))
    for j in range(6): box(None,(X,-1.0+2.4*j,3.78),(1.5,.24,.06),mat("white",1,3)); [limb(None,(X+q*.8,-1+2.4*j,3.8),(X+q*.8,-1+2.4*j,3.7),.01,.01,mat("dark")) for q in(-1,1)]
    box(None,(X+.0,2.9,2.95),(1.1,.05,.68),mat("d_gang",1,.35)); [limb(None,(X+q*.45,2.9,3.3),(X+q*.45,2.9,3.85),.01,.01,mat("dark")) for q in(-1,1)]; box(None,(X-.75,7.5,2.75),(1.0,.05,.5),mat("d_hilfe",1,.35)); [limb(None,(X-.75+q*.4,7.5,3.0),(X-.75+q*.4,7.5,3.85),.01,.01,mat("dark")) for q in(-1,1)]
    palette(X+.85,6.2,rz=.1); saecke(X+.85,6.2,7,.12); huetchen(X-.95,2.1); streu(X,-1,7,1.0,16,["zettel","nagel","brett"],3)
    box(None,(X+1.1,1.6,.22),(.3,.4,.44),mat("karton"),(0,0,.3)); box(None,(X+1.1,1.6,.52),(.24,.3,.16),mat("karton"),(0,0,-.2)); zwerg(None,X-1.15,1.2,0,1.2); zwerg(None,X-1.2,1.6,0,1.2)
def verwildert(X):   # 20 Jahre spaeter: Pflanzen und Spinnweben im Rohbau
    R_=random.Random(12); h=mat("d_hecke",1)
    for i in range(26): x,y=X+R_.uniform(-1.8,1.9),R_.uniform(.2,2.6); [limb(None,(x,y,0),(x+R_.uniform(-.12,.12),y,R_.uniform(.14,.42)),.014,.003,h) for _ in range(4)]
    for x0 in(-1.55,-.55,.45,1.85):
        p=[(X+x0,2.70,3.0)]; [p.append((p[-1][0]+R_.uniform(-.16,.16),2.66,p[-1][2]-.32)) for _ in range(R_.randint(4,8))]; rohr(None,p,.016,h); [box(None,(a+R_.uniform(-.12,.12),2.62,c+R_.uniform(-.1,.1)),(.13,.02,.10),mat("d_hecke",1,.6),(0,R_.uniform(0,3),0)) for a,b,c in p for _ in range(3)]
    baum(X+1.45,.95,2.2,6); [lathe(None,[(.04,-.10),(.20,-.02),(.16,.12),(.03,.2)],h,n=7,loc=(X+1.45+R_.uniform(-.4,.4),.95+R_.uniform(-.3,.3),1.75+R_.uniform(-.3,.5))) for _ in range(9)]
    for a,b in(((-2.0,.9,2.9),1),((1.0,2.6,2.9),-1)): [limb(None,(X+a[0],a[1],a[2]),(X+a[0]+b*.75*cos(k*.3),a[1],a[2]-.75*sin(k*.3)),.004,.004,mat("white")) for k in range(6)]; [limb(None,(X+a[0]+b*r_*cos(k*.3),a[1],a[2]-r_*sin(k*.3)),(X+a[0]+b*r_*cos(k*.3+.3),a[1],a[2]-r_*sin(k*.3+.3)),.004,.004,mat("white")) for k in range(5) for r_ in(.25,.48,.68)]
# ---------- Pruefhalle und Schaeden am Firmenwagen ----------
SEITE="p_seite"
def profil(x,z,t):
    W=.74-.02*max(0,(.5-z)/.3) if z<.95 else .74-.115*((z-.95)/.74)**1.25
    a=abs(t); f=max(0,min(1,(-1.25-x)/.6)); return (x+.27*f*a**3,t*W,z-(.05*a**4*f if z>.7 else 0))
def front_stueck(e,pr,d,m,uvf=None,z_=0):
    T=[-1,-.94,-.8,-.5,-.17,.17,.5,.8,.94,1]; n=len(T); P=[]; U=[]
    for i,(x,z) in enumerate(pr):
        for t in T: p=profil(x,z,t); P.append((p[0]-d,p[1]*(1+d*.6),p[2]+z_)); U.append((.5-p[1]/1.5,(z-.20)/.82) if uvf is None else uvf(p,i/(len(pr)-1),t))
    return flaeche(e,P,[(r*n+c,r*n+c+1,(r+1)*n+c+1,(r+1)*n+c) for r in range(len(pr)-1) for c in range(n-1)],U,m)
SP=[(-1.84,.26),(-1.90,.34),(-1.91,.52),(-1.88,.645),(-1.83,.665)]
def stossstange(par): r=ding(par,(-1.9,0,.45)); e=ding(r,(1.9,0,-.45)); front_stueck(e,SP,.035,mat("p_front",1,.08)); front_stueck(e,SP,.005,mat("dark")); return r   # Drehpunkt in der Stange
def ohne_stange(e):
    front_stueck(e,SP,.014,mat("dark")); q=[profil(-1.90,.47,t) for t in(-.9,-.5,0,.5,.9)]; rohr(e,[(p[0]-.03,p[1],p[2]) for p in q],.035,mat("chrom")); [limb(e,(-1.93,q_*.45,.47),(-1.86,q_*.45,.47),.05,.05,mat("orange")) for q_ in(-1,1)]; rohr(e,[(-1.93,.2,.44),(-1.97,.25,.3),(-1.95,.15,.12),(-2.0,.2,.02)],.012,mat("red")); rohr(e,[(-1.93,-.3,.44),(-1.99,-.25,.26),(-1.96,-.33,.10)],.012,mat("blau"))
TUR=[(-1.14,1.0),(-1.10,.72),(-1.00,.36),(-.12,.36),(-.10,1.0),(-.15,1.56),(-.66,1.55)]
def tuer_flaeche(par,d,m,uv=True):
    Y=lambda z:-(.74-.02*max(0,(.5-z)/.3) if z<.95 else .74-.115*((z-.95)/.74)**1.25)-d
    P=[(x,Y(z),z) for x,z in TUR+[(-.90,1.28),(-.125,1.28)]]; return flaeche(par,P,[(1,2,3),(0,1,3,4),(0,4,8,7),(7,8,5,6)],[((p[0]+1.92)/3.64,(p[2]-.20)/1.56) if uv else (p[0],p[2]) for p in P],m)
def staubw(r,mt,loc):   # Staubwolke aus drei kleinen Knollen
    for i,(dx,dz,q) in enumerate(((-.55,-.1,.42),(.45,.0,.50),(-.05,.5,.36))): R_=r*q; lathe(None,[(.25*R_,-.8*R_),(.8*R_,-.45*R_),(R_,0),(.8*R_,.45*R_),(.25*R_,.8*R_)],mat(mt),n=7,loc=(loc[0]+dx*r,loc[1]+.1*r*i,loc[2]+dz*r))
def ohne_tuer(e): tuer_flaeche(e,.035,mat("dark"),False); box(e,(-.42,-.80,.72),(.40,.02,.22),mat("d_sitz",1),us=.5); box(e,(-.27,-.80,1.05),(.14,.02,.62),mat("d_sitz",1),(0,.12,0),us=.5); rohr(e,[(-.92,-.80,1.02),(-.80,-.77,1.12),(-.72,-.77,.98)],.018,mat("grey"))
def auto_k(x,y,rz=0,stange=True,tuer=True,seite="p_seite",s=1):
    global SEITE
    SEITE=seite; e=transporter(x,y,rz,s); SEITE="p_seite"
    if not stange: ohne_stange(e)
    if not tuer: ohne_tuer(e)
    return e
def kleinwagen(x,y,z,rz,m_):
    e=ding(None,(x,y,z),rz); P=[(-1.7,.25),(-1.72,.62),(-.95,.78),(-.45,1.22),(.75,1.24),(1.35,.80),(1.62,.72),(1.62,.25)]; n=len(P)
    flaeche(e,[(a,q*.72,b) for q in(-1,1) for a,b in P],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[(.5,.5)]*(2*n),mat(m_))
    [flaeche(e,[(a,q*.73,b) for a,b in((-.80,.80),(-.42,1.15),(.68,1.17),(1.12,.80))],[(0,1,2,3)],[(0,0),(0,1),(1,1),(1,0)],mat("d_pfuetze")) for q in(-1,1)]
    [lathe(e,[(.27,-.09),(.27,.09)],mat("dark"),n=9,loc=(a,q*.66,.25),rot=(pi/2,0,0)) or lathe(e,[(.15,-.10),(.15,.10)],mat("chrom"),n=7,loc=(a,q*.66,.25),rot=(pi/2,0,0)) for a in(-1.08,1.0) for q in(-1,1)]; [lathe(e,[(.09,0),(.09,.03)],mat("white",1,.8),n=7,loc=(-1.74,q*.48,.58),rot=(0,-pi/2,0)) for q in(-1,1)]; return e
def halle(X):
    b=mat("d_beton",1); w=mat("d_hallwand",1); wn=mat("d_warn",1)
    box(None,(X,2.5,-.05),(12,16,.1),mat("d_halle",1),us=1.9); box(None,(X+1.55,6.0,1.9),(5.3,.2,3.8),w,us=3.8); box(None,(X-4.9,6.0,1.9),(2.2,.2,3.8),w,us=3.8); box(None,(X-2.45,6.0,3.45),(2.8,.2,.8),w,us=3.8); box(None,(X+4.0,2,1.9),(.2,8,3.8),w,us=3.8); box(None,(X-4.6,2,1.9),(.2,8,3.8),w,us=3.8); box(None,(X,2.5,3.85),(12,9,.1),mat("d_blech",1),us=2)
    # Tor nach draussen
    box(None,(X-2.5,14,3.4),(20,.1,11),mat("d_himmel",1,.95)); box(None,(X-2.5,10,-.06),(9,8,.1),mat("d_asphalt",1),us=2.4); hausreihe(X-3.9,12.2,3.4,2.6,"d_haus2"); baum(X-1.55,9.6,3.0,4); [box(None,(X-2.45,5.86,2.98-.10*i),(2.9,.05,.085),mat("grey")) for i in range(4)]; [box(None,(X-2.45+q*1.42,5.85,1.5),(.14,.14,3.0),wn,us=.5) for q in(-1,1)]; kleinwagen(X-2.9,9.0,0,.5,"grey")
    # Arbeitsgrube, Rollen
    box(None,(X+.45,.7,.004),(1.15,4.4,.012),mat("dark")); [box(None,(X+.45+q*.62,.7,.012),(.12,4.5,.02),wn,us=.5) for q in(-1,1)]; [lathe(None,[(.07,-.28),(.07,.28)],mat("steel"),n=8,loc=(X+.45+q*1.0,-1.9+.2*i,-.02),rot=(0,pi/2,0)) for q in(-1,1) for i in(0,1)]
    # Hebebuehne mit Patient
    for q in(-1,1): box(None,(X+2.6+q*1.15,4.5,1.6),(.18,.22,3.2),mat("blau")); box(None,(X+2.6+q*.75,4.5,1.50),(.8,.12,.09),mat("gold"))
    kleinwagen(X+2.6,4.5,1.50,-.12,"red"); lathe(None,[(.16,0),(.18,.30)],mat("blau"),n=8,loc=(X+2.5,4.2,0))
    # Schilder
    box(None,(X-.12,5.86,3.22),(2.3,.06,.72),mat("d_hu",1,.5)); box(None,(X+.22,5.86,1.95),(.95,.05,.95),mat("d_ruhe",1,.3)); box(None,(X-.68,5.86,2.00),(.72,.05,.72),mat("d_regel",1,.3)); box(None,(X+1.2,5.86,2.45),(.8,.05,.4),mat("d_warten",1,.3))
    # Werkzeugschrank, Reifen, Kompressor, Besenecke
    e=ding(None,(X-.45,5.35,0)); box(e,(0,0,.5),(.95,.5,1.0),mat("red")); [box(e,(0,-.26,.14+.16*i),(.86,.02,.13),mat("torte" if 0 else "red")) or box(e,(0,-.28,.17+.16*i),(.5,.02,.025),mat("chrom")) for i in range(6)]; kasten(X-.45,5.3,1.0,.1)
    for i in range(5): lathe(None,[(.14,0),(.27,.02),(.27,.15),(.14,.17)],mat("dark"),n=10,loc=(X-3.9+.02*(i%2),4.6,.17*i)); lathe(None,[(.14,0),(.27,.02),(.27,.15),(.14,.17)],mat("dark"),n=10,loc=(X-3.35,4.9,.17*(i%3)))
    e=ding(None,(X+3.3,1.4,0),.3); lathe(e,[(.05,-.45),(.20,-.40),(.20,.40),(.05,.45)],mat("gruen"),n=9,loc=(0,0,.35),rot=(0,pi/2,0)); box(e,(0,0,.64),(.4,.26,.2),mat("grey"))
    [box(None,(X+x_,y_,3.76),(1.6,.18,.06),mat("white",1,3)) for x_ in(-2.2,.3,2.6) for y_ in(.6,3.4)]; rohr(None,[(X-.9,5.8,2.9),(X+4,5.8,2.9)],.035,mat("gold")); rohr(None,[(X+.9,5.78,.4),(X+.9,5.78,1.5),(X+1.3,5.7,1.2),(X+1.4,5.4,.1),(X+1.0,5.0,.03),(X+.3,4.7,.03)],.022,mat("orange"))
    for i in range(3): box(None,(X+1.05+.34*i,5.45,.42),(.30,.32,.05),mat("orange")); box(None,(X+1.05+.34*i,5.62,.66),(.30,.05,.40),mat("orange"))
    skelett(X+1.39,5.42); huetchen(X-1.6,2.6,.2,s=1.1); huetchen(X+2.3,-.6,.4,um=True); streu(X,-2.0,4,2.2,34,["nagel","zettel","nagel","kippe"],4)
def skelett(x,y):   # wartet seit 1994
    e=ding(None,(x,y,.45)); w=mat("white"); limb(e,(0,0,.02),(0,.08,.48),.03,.03,w); [limb(e,(-.12,-.02+.012*i,.20+.075*i),(.12,-.02+.012*i,.20+.075*i),.018,.018,w) for i in range(4)]; lathe(e,[(.05,.52),(.10,.60),(.11,.70),(.06,.79)],w,n=8,loc=(0,.06,0)); [box(e,(q*.045,-.055,.69),(.045,.03,.05),mat("dark")) for q in(-1,1)]; box(e,(0,-.05,.58),(.10,.02,.02),mat("dark")); [limb(e,(q*.06,0,.02),(q*.09,-.34,.02),.024,.02,w) or limb(e,(q*.09,-.34,.02),(q*.09,-.34,-.42),.022,.018,w) for q in(-1,1)]; [limb(e,(q*.14,0,.44),(q*.18,-.10,.22),.018,.016,w) or limb(e,(q*.18,-.10,.22),(q*.05,-.24,.22),.016,.014,w) for q in(-1,1)]; box(e,(0,-.28,.24),(.26,.16,.01),mat("zeitung"),(.5,0,0))
