# transit.py : Firmenwagen von Puetz & Sohn, Ford Transit (Bauform 1994 bis 2000), kurzer Radstand. Per exec nach figuren.py laden. Front zeigt nach -x, Laenge 4,6 m.
def profil(par,pts,b,m,uv=(-2.33,2.31,.40,2.02),y=0):   # Seitenansicht als Vieleck, ausgezogen auf Breite b
    n=len(pts); v=[(x,y-b/2,z) for x,z in pts]+[(x,y+b/2,z) for x,z in pts]; f=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new("pr"); me.from_pydata(v,[],f); u=me.uv_layers.new(); x0,x1,z0,z1=uv
    for p in me.polygons:
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; u.data[li].uv=((c.x-x0)/(x1-x0),(c.z-z0)/(z1-z0))
    return obj(me,par,m,smooth=False)
def transit(x,y,rz=0,s=1,last=1,roll=0,par=None,z=0,zer=0,tuer=0):   # zer=1: ohne Raeder, Haube offen, auf Ziegeln; tuer=1: Beifahrertuer (Seite +y) als eigenes Teil, Rueckgabe e.tuer
    e=empty(par,(x,y,z),rz); td=None; e.scale=(s,)*3; k=empty(e,(0,0,0)); B=1.88; w=mat("a_weiss"); pl=mat("a_plast"); gl=mat("a_glas",1,.12)
    profil(k,[(-2.27,.40),(-2.31,.78),(-2.24,1.00),(-1.60,1.20),(-1.02,1.90),(-.80,2.00),(2.20,2.02),(2.30,1.92),(2.31,.40)],B,w)
    for q in(-1,1):
        Y=q*(B/2+.006); flip=1 if q>0 else -1
        box(k,(.95,Y,1.20),(2.60,.012,.98),mat("a_seite"),(0,0,0 if q<0 else pi))   # Beschriftung, von beiden Seiten lesbar
        profil(k,[(-1.50,1.20),(-.98,1.84),(-.46,1.84),(-.46,1.20)],.012,gl,y=Y); box(k,(-1.06,Y,1.52),(.03,.020,.64),pl); box(k,(-.40,Y,1.16),(.018,.016,1.42),pl); box(k,(.62,Y,1.16),(.014,.018,1.42),pl) if q<0 else None; box(k,(-.56,q*(B/2+.02),1.06),(.15,.03,.035),pl)
        box(k,(-.02,q*(B/2+.014),.72),(3.0,.03,.11),pl); box(k,(1.02,q*(B/2+.02),1.74),(2.3,.015,.02),pl); box(k,(-1.28,q*(B/2+.16),1.32),(.10,.22,.30),pl); limb(k,(-1.28,q*(B/2),1.22),(-1.28,q*(B/2+.12),1.26),.02,.02,pl)
        for X_ in(-1.50,1.34):
            lathe(k,[(.44,-.012),(.44,.012)],mat("dark"),n=16,loc=(X_,q*(B/2+.012),.40),rot=(pi/2,0,0)); 
            if zer: [box(k,(X_+.17*((i%2)*2-1)*(i<4),q*(B/2-.16),.045+.085*(i//2)),(.30,.22,.08),mat("ziegelrot"),(0,0,.1*(-1)**i),us=.6) for i in range(8)]; continue
            r=empty(e,(X_,q*(B/2-.06),.33)); r.rotation_euler=(0,-roll,0); lathe(r,[(.16,-.11),(.33,-.10),(.33,.10),(.16,.11)],mat("a_reifen"),n=16,rot=(pi/2,0,0)); lathe(r,[(.20,-.115),(.20,.115)],mat("a_felge"),n=10,rot=(pi/2,0,0)); lathe(r,[(.06,-.13),(.06,.13)],pl,n=6,rot=(pi/2,0,0)); [box(r,(.13*cos(a),0,.13*sin(a)),(.035,.245,.035),mat("dark")) for a in(0,1.57,3.14,4.71)]
        box(k,(-2.315,q*.66,.87),(.05,.36,.23),mat("dark")); box(k,(-2.335,q*.66,.87),(.04,.31,.18),mat("a_licht",1,1.0)); box(k,(-2.25,q*.895,.87),(.16,.11,.21),mat("a_orange",1,.4)); box(k,(2.325,q*.86,1.02),(.03,.14,.42),mat("a_rot",1,.3)); box(k,(2.335,q*.86,.90),(.03,.14,.10),mat("a_orange",1,.3))
        for x_,z_ in((-1.02,.50),(.86,.48),(1.86,.52)): box(k,(x_,q*(B/2+.008),z_),(.17,.012,.07),mat("a_rost"))
    hb=empty(k,(-1.93,0,1.110)); hb.rotation_euler=(0,-.303,0); box(hb,(0,0,0),(.34,.40,.012),mat("a_logo"),(0,0,-pi/2))
    d=Vector((.58,0,.70)).normalized(); wi=box(k,(-1.335,0,1.545),(.90,B*.90,.014),gl,(0,-.879,0)); [limb(k,(-1.60,y_,1.23),(-1.30,y_+.42,1.60),.012,.010,mat("dark"),n=4) for y_ in(-.62,.08)]
    box(k,(-2.315,0,.87),(.03,.92,.27),mat("a_grill"),(0,0,pi)); box(k,(-2.33,0,.54),(.17,B+.04,.25),pl); box(k,(-2.425,0,.54),(.012,.52,.125),mat("a_kenn",1,.2),(0,0,pi)); box(k,(2.33,0,.48),(.12,B+.02,.16),pl); box(k,(2.318,0,1.30),(.012,B*.86,1.30),mat("a_heck")); box(k,(2.345,-.35,.66),(.012,.48,.115),mat("a_kenn",1,.2)); box(k,(0,0,.38),(4.3,B*.9,.10),mat("dark"))
    if zer: hz=empty(k,(-1.93,0,1.112)); hz.rotation_euler=(0,-.303,0); box(hz,(0,0,.004),(.60,1.60,.02),mat("dark")); [limb(hz,(-.2+.1*i,-.6+.22*i,.02),(.2-.07*i,-.4+.2*i,.06),.03,.03,mat(c)) for i,c in enumerate(("red","steel","kupfer","blau","yel"))]; kl=empty(k,(-1.66,0,1.22)); kl.rotation_euler=(0,-1.05,0); box(kl,(-.34,0,0),(.68,1.66,.025),w); limb(k,(-2.15,.5,1.02),(-1.90,.5,1.72),.012,.012,mat("steel"))   # Haube offen
    if tuer:
        Y=B/2+.014; box(k,(-.74,Y,1.14),(.62,.012,1.38),mat("dark")); box(k,(-.66,Y+.01,.82),(.34,.014,.30),mat("s_sitz")); box(k,(-.54,Y+.01,1.16),(.13,.014,.62),mat("s_sitz")); box(k,(-.97,Y+.01,.98),(.12,.014,.22),pl)
        td=empty(k,(-1.06,Y+.02,0)); box(td,(.33,0,.84),(.64,.035,.70),w); [box(td,(x_,0,1.52),(.045,.035,.66),w) for x_ in(.03,.63)]; box(td,(.33,0,1.84),(.64,.035,.045),w); box(td,(.33,0,1.51),(.56,.016,.60),gl); box(td,(.52,.024,1.06),(.15,.03,.035),pl); box(td,(.33,.022,.72),(.64,.02,.11),pl)
    if last:   # Dachtraeger, Leiter, Rohre, Kloschuessel
        for X_ in(-.55,.55,1.65): limb(k,(X_,-.86,2.13),(X_,.86,2.13),.022,.022,mat("dark")); [limb(k,(X_,q*.84,2.0),(X_,q*.84,2.14),.02,.02,mat("dark")) for q in(-1,1)]
        for q in(-.74,-.40): limb(k,(-.95,q,2.18),(2.25,q,2.18),.024,.024,mat("yel"))
        [limb(k,(-.80+.32*i,-.74,2.18),(-.80+.32*i,-.40,2.18),.015,.015,mat("yel")) for i in range(10)]; [limb(k,(-.90-.05*(i%2),.0+.11*i,2.19),(2.45+.08*(i%3),.0+.11*i,2.19),.045,.045,mat(c)) for i,c in enumerate(("kupfer","grau","kupfer","orange"))]; box(k,(2.50,.12,2.10),(.02,.11,.17),mat("red",1,.5))
        lathe(k,[(.13,0),(.12,.12),(.20,.28),(.22,.38),(.19,.40)],mat("weiss"),.9,1.2,n=12,loc=(1.15,.58,2.16)); box(k,(1.38,.58,2.52),(.17,.40,.36),mat("weiss"))
    e['h']=1; return (e,k,td) if tuer else (e,k)
