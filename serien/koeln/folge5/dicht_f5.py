# dicht_f5.py : dichte Kulissen fuer "Die Badewanne". Wird in szenen_f5.py per exec geladen, bevor BASE gemerkt wird. Kleinkram aus ../umwelt/umwelt.py
ERS=dict(oak="eiche",chrom="steel",gold="yel",grey="grau",win="schwarz",zeitung="papier",ziegel="ziegelrot",luft="weiss",leder="braun",stein="steinH",sand="beige",karton="beigeD",estr="beton",brot="braun",besetzt="s_klo",g_estrich="estrich",lila="lila")
U=dict(globals()); _m=mat; U["mat"]=lambda n,*a,**k:_m(ERS.get(n,n),*a,**k); exec(open(HIER+"/../umwelt/umwelt.py").read(),U)
kette=lambda p,r,m:U["rohr"](None,p,r,_m(m)); becher=U["becher"]; flasche=U["flasche"]; kasten=U["kasten"]; eimer=U["eimer"]; katze=U["katze"]; saecke=U["saecke"]; ding=U["ding"]
def bild(x,y,z,w,h,t,rz=0,e=.10): box(None,(x,y,z),(w,.025,h),mat(t,1,e),(0,rz,0))
def pflanze(x,y,z,h=.6,sd=1,topf="ziegelrot",par=None):
    R=random.Random(sd); lathe(par,[(.09,0),(.13,.18),(.14,.20)],mat(topf),n=8,loc=(x,y,z))
    for i in range(9):
        a=i*2.4; l=h*R.uniform(.6,1); p=(x+.05*cos(a),y+.05*sin(a),z+.18); q=(x+.16*cos(a),y+.16*sin(a),z+.18+l*.7); s_=(x+.34*cos(a),y+.30*sin(a),z+.18+l*.85); limb(par,p,q,.012,.03,mat("gruen"),n=5); limb(par,q,s_,.045,.008,mat("rasen"),n=5)
def putzloch(x,y,z,w,h,sd,wand=0):   # abgeplatzter Putz, darunter Ziegel, dazu ein Riss
    R=random.Random(sd)
    for i in range(5): sz=(w*R.uniform(.35,.7),.012,h*R.uniform(.3,.6)); p=(x+R.uniform(-.25,.25)*w,y-.001*i,z+R.uniform(-.25,.25)*h); box(None,p if not wand else (x-.001*i*wand,y+p[0]-x,p[2]),sz if not wand else (.012,sz[0],sz[2]),mat("ziegelrot"),us=1.2)
    px,pz=0,-h*.3
    for i in range(6):
        qx,qz=px+R.uniform(-.12,.12),pz-R.uniform(.05,.14); a=(x+px,y-.008,z+pz) if not wand else (x-.008*wand,y+px,z+pz); b=(x+qx,y-.008,z+qz) if not wand else (x-.008*wand,y+qx,z+qz); limb(None,a,b,.007,.006,mat("dark"),n=4); px,pz=qx,qz
def kleid(x,y,z,c,rz=0,sc=1): e=ding(None,(x,y,z),rz,sc); lathe(e,[(.20,0),(.17,.03),(.08,.05)],mat(c),1.3,.8,n=7); lathe(e,[(.10,0),(.08,.05),(.03,.06)],mat(c),1.6,.7,n=6,loc=(.16,.06,.01))
def schuh(x,y,z,rz=0,c="dark"): e=ding(None,(x,y,z),rz); box(e,(0,0,.04),(.10,.27,.06),mat(c)); box(e,(0,.07,.09),(.09,.12,.07),mat(c))
def tasse(x,y,z,c='red'): lathe(None,[(.036,0),(.042,.02),(.042,.085)],mat(c),n=9,loc=(x,y,z)); lathe(None,[(.036,.072),(.036,.078)],mat('kaffee'),n=9,loc=(x,y,z+.009)); box(None,(x+.055,y,z+.045),(.03,.012,.05),mat(c))
def umzugkiste(x,y,z,t,rz=0,s=1): e=ding(None,(x,y,z),rz,s); box(e,(0,0,.17),(.50,.38,.34),mat("beigeD")); box(e,(0,-.193,.17),(.42,.006,.24),mat(t,1,.1)); [box(e,(q*.12,0,.36),(.25,.38,.02),mat("beigeD"),(0,-q*.25,0)) for q in(-1,1)]
def dicht_keller():
    bild(1.12,.975,.33,.30,.22,"x_saeule",.14,.3); bild(-.62,2.02,1.45,.42,.32,"x_hunger",-.05,.2); bild(.72,2.02,1.30,.55,.72,"x_glaeser",0,.1); box(None,(-.05,2.03,1.55),(.62,.03,.36),mat("x_fenster",1,.55))
    umzugkiste(-1.55,1.72,1.10,"x_umzug",.1,.95); umzugkiste(-1.50,1.20,0,"x_umzug2",.25); umzugkiste(-1.56,1.14,.36,"x_umzug",-.1,.85); katze(-1.30,1.02,.66,.4,"orange")
    e=ding(None,(.42,1.72,0)); box(e,(0,0,.43),(.60,.56,.86),mat("weiss")); lathe(e,[(.20,-.02),(.20,.02)],mat("steel"),n=14,loc=(0,-.29,.42),rot=(pi/2,0,0)); lathe(e,[(.15,-.03),(.15,.03)],mat("him_b"),n=14,loc=(0,-.29,.42),rot=(pi/2,0,0)); [box(e,(q,-.285,.78),(.09,.02,.05),mat("dark")) for q in(-.2,0,.2)]; lathe(e,[(.20,.0),(.26,.22),(.27,.23)],mat("blau"),1.2,.8,n=8,loc=(0,0,.86)); [kleid(.36+.10*i,1.72,1.06+.02*i,c,i) for i,c in enumerate(("weiss","pink","rblau"))]
    kette([(-2.0,1.25,1.96),(-1.0,1.25,1.89),(0,1.25,1.87),(1.0,1.25,1.89),(2.0,1.25,1.96)],.007,"weiss")   # Waescheleine
    for i,(x,c) in enumerate(((-1.62,"weiss"),(-1.36,"red"),(-.98,"rblau"),(.32,"pink"),(.58,"weiss"),(1.52,"yel"),(1.75,"lila"))): box(None,(x,1.25,1.80),(.08,.02,.17),mat(c)); box(None,(x+.035,1.25,1.72),(.13,.022,.06),mat(c)); box(None,(x,1.25,1.895),(.02,.03,.05),mat("holz"))
    box(None,(1.98,.55,1.35),(.06,.44,.56),mat("grau")); [box(None,(1.945,.40+.05*(i%6),1.50-.16*(i//6)),(.02,.036,.08),mat(("weiss","red","weiss","blau")[i%4])) for i in range(18)]; [kette([(1.93,.45+.06*i,1.08),(1.90,.42+.07*i,.7),(1.93,.36+.09*i,.3),(1.80,.3+.05*i,.02)],.011,c) for i,c in enumerate(("red","blau","yel","gruen"))]
    saecke(1.62,1.72,4,rz=.1); kasten(1.70,1.16,0,-.3); eimer(-1.72,.52,"blau","badew"); eimer(1.72,.10,"dark","estr",.9); limb(None,(-1.95,.85,0),(-1.99,.95,1.25),.018,.018,mat("holz")); box(None,(-1.94,.84,.10),(.06,.34,.16),mat("braun"))
    putzloch(-1.985,.2,1.3,.7,.5,3,1); kette([(-.3,-.4,2.28),(-.3,-.4,2.28)],.01,"dark"); U["streu"](0,-1.1,1.5,1.8,46,["stein","nagel","brett","zettel","stein","kippe"],6)
    for x,y,a,b in((-.75,-.45,.75,.35),(.95,-.35,.6,.3)): lathe(None,[(.5,0),(.48,.006)],U["mat"]("d_pfuetze"),a,b,n=9,loc=(x,y,.002))
def dicht_praxis():
    z=Z(1); bild(.06,2.02,z+1.50,.50,.62,"x_knoch",.03,.15); bild(-.40,2.025,z+1.97,.58,.24,"x_warte",0,.35); bild(-1.62,2.02,z+1.62,.52,.72,"x_fenster",0,.55); box(None,(1.45,1.435,z+1.20),(.60,.02,.56),mat("x_medi",1,.1))
    # Gerippe mit Puetz-Muetze
    e=ding(None,(-.55,1.55,z),.25,.98); w=mat("weiss"); limb(e,(0,0,0),(0,0,1.50),.012,.012,mat("steel")); [limb(e,(0,-.02,.82+.05*i),(0,-.02,.86+.05*i),.022,.016,w) for i in range(12)]; [lathe(e,[(.13-.008*abs(i-2),-.008),(.13-.008*abs(i-2),.008)],w,1,.55,n=9,loc=(0,-.02,1.08+.07*i),cap=False) for i in range(5)]; lathe(e,[(.05,0),(.11,.06),(.09,.10)],w,1,.6,n=8,loc=(0,-.02,.74)); lathe(e,[(.045,-.13),(.065,-.07),(.095,0),(.09,.07),(.04,.11)],w,1,1.1,n=10,loc=(0,-.03,1.62)); [box(e,(q*.036,-.135,1.63),(.036,.02,.04),mat("dark")) for q in(-1,1)]; box(e,(0,-.12,1.545),(.08,.02,.018),mat("dark")); lathe(e,[(.11,0),(.10,.06),(.04,.09)],mat("gruen"),1,1.1,n=10,loc=(0,-.02,1.68)); box(e,(0,-.17,1.685),(.16,.12,.012),mat("gruen"))
    for q in(-1,1): limb(e,(q*.16,0,1.38),(q*.24,-.03,1.08),.016,.014,w); limb(e,(q*.24,-.03,1.08),(q*.26,-.10,.80),.014,.012,w); limb(e,(q*.07,0,.78),(q*.09,-.03,.42),.022,.016,w); limb(e,(q*.09,-.03,.42),(q*.09,0,.05),.018,.014,w)
    pflanze(1.82,.95,z,.9,4,"weiss"); pflanze(-1.84,.75,z,.7,2); e=ding(None,(.62,1.72,z)); box(e,(0,0,.05),(.34,.40,.10),mat("schwarz")); limb(e,(0,.12,.1),(0,.12,1.15),.025,.025,mat("weiss")); box(e,(0,.10,1.20),(.46,.08,.10),mat("weiss")); box(e,(.07,.05,1.20),(.06,.03,.13),mat("steel"))   # Waage
    lathe(None,[(.10,0),(.12,.32),(.125,.33)],mat("steel"),n=10,loc=(-1.02,1.10,z)); [box(None,(-1.35+.16*i,1.50,z+.575),(.20,.28,.012),mat("papier"),(0,0,.3*i)) for i in range(3)]; lathe(None,[(.15,-.012),(.15,.012)],mat("weiss"),n=14,loc=(.50,2.01,z+1.98),rot=(pi/2,0,0)); limb(None,(.50,1.99,z+1.98),(.50,1.985,z+2.07),.008,.006,mat("dark"),n=4); limb(None,(.50,1.99,z+1.98),(.56,1.985,z+1.96),.008,.006,mat("red"),n=4)
    putzloch(1.985,.1,z+1.45,.7,.5,5,-1); putzloch(1.70,2.03,z+1.85,.3,.3,8); schuh(-1.55,1.10,z,.3,"braun"); schuh(-1.38,1.05,z,.1,"braun"); U["streu"](0,-1.1,.0,1.8,12,["zettel","stein"],9); [box(None,(x,.5,z+2.20),(.10,1.2,.05),mat("weiss",1,1.0)) for x in(-1.35,1.35)]
def dicht_schlaf():
    z=Z(2); bild(-1.20,2.02,z+1.62,.44,.44,"x_hochzeit",.16,.15); bild(-.66,2.02,z+1.84,.34,.27,"x_bad",-.05,.3); box(None,(1.55,2.03,z+1.70),(.66,.03,.74),mat("x_fenster",1,.55)); [box(None,(1.55+q*.40,1.96,z+1.66),(.16,.07,.98),mat("lila")) for q in(-1,1)]; limb(None,(1.05,1.95,z+2.16),(2.0,1.95,z+2.16),.018,.018,mat("messing"))
    e=ding(None,(-1.74,.98,z)); box(e,(0,0,.95),(.50,.85,1.9),mat("holzD"),us=1); box(e,(.256,-.02,.95),(.01,.02,1.7),mat("dark")); [lathe(e,[(.02,0),(.025,.03)],mat("messing"),n=6,loc=(.26,q*.07-.02,.95),rot=(0,pi/2,0)) for q in(-1,1)]; umzugkiste(-1.72,.98,z+1.90,"x_umzug2",1.4,.62); box(e,(.265,-.30,.75),(.03,.22,.50),mat("blau"))   # Hose haengt aus dem Schrank
    lathe(None,[(.07,-.03),(.07,.03)],mat("red"),n=10,loc=(-1.32,1.72,z+.63),rot=(pi/2,0,0)); [lathe(None,[(.03,0),(.02,.01),(.008,.02),(.008,.09),(.035,.13),(.03,.19)],mat("weiss"),n=7,loc=(x,1.72,z+.56)) for x in(-1.60,-1.50)]; flasche(-.78,1.02,z,0); flasche(-.60,.94,z+.03,pi/2,rz=.8)
    kleid(-.95,.42,z,"blau",.5,1.1); kleid(1.45,.55,z,"pink",-.4); kleid(1.15,-.55,z,"weiss",1.3,.8); schuh(-1.25,-.1,z,.5); schuh(-1.02,-.28,z,1.1); schuh(1.52,.05,z,-.4,"red"); schuh(1.70,.12,z,-.1,"red"); pflanze(1.84,1.20,z,.6,6,"blau")
    box(None,(0,-.72,z+.006),(2.6,.75,.010),mat("x_teppich")); putzloch(1.985,.2,z+1.3,.6,.5,7,-1); e=ding(None,(.47,1.90,z+1.31),0,1.15); [lathe(e,q,mat('messing' if k else 'braun'),n=8,loc=l) for k,q,l in((0,[(.05,0),(.085,.05),(.05,.12)],(0,0,0)),(0,[(.03,0),(.07,.05),(.03,.11)],(0,-.01,.11)),(0,[(.01,0),(.03,.02),(.01,.05)],(-.05,0,.20)),(0,[(.01,0),(.03,.02),(.01,.05)],(.05,0,.20)),(0,[(.02,0),(.03,.03),(.02,.07)],(-.09,-.04,.03)),(0,[(.02,0),(.03,.03),(.02,.07)],(.09,-.04,.03)),(1,[(.01,0),(.03,.02),(.01,.04)],(0,-.065,.14)))]; [box(e,(q*.028,-.075,.185),(.014,.01,.016),mat('dark')) for q in(-1,1)]   # Teddy auf dem Betthaupt
    U["streu"](0,-1.1,.0,1.8,10,["stein","zettel"],3)
def dicht_schmitz():
    z=Z(3); bild(-.48,2.02,z+1.70,.34,.42,"x_opa",-.10,.12); bild(-.48,2.02,z+1.26,.40,.19,"x_heimat",.05,.2); bild(.98,2.02,z+1.93,.20,.20,"x_hochzeit",.1,.1); [box(None,(1.45+q*.40,1.96,z+1.50),(.15,.07,1.08),mat("weiss")) for q in(-1,1)]
    e=ding(None,(.92,1.96,z+1.50)); box(e,(0,0,0),(.24,.14,.28),mat("holzD")); [box(e,(q*.07,0,.18),(.20,.18,.03),mat("braun"),(0,q*.75,0)) for q in(-1,1)]; lathe(e,[(.08,-.01),(.08,.01)],mat("weiss"),n=10,loc=(0,-.08,-.02),rot=(pi/2,0,0)); box(e,(0,-.10,.13),(.04,.08,.04),mat("yel"))   # Kuckucksuhr
    box(None,(1.45,1.72,z+.35),(.95,.42,.70),mat("holzD"),us=1); box(None,(1.45,1.505,z+.35),(.85,.02,.55),mat("eiche")); box(None,(1.30,1.70,z+.93),(.50,.40,.42),mat("dark")); [limb(None,(1.30,1.75,z+1.14),(1.30+q*.20,1.78,z+1.48),.006,.005,mat("steel"),n=4) for q in(-1,1)]; pflanze(1.72,1.68,z+.70,.42,3)
    box(None,(-1.45,1.64,z+1.74),(1.02,.34,.02),mat("weiss")); [lathe(None,[(.05,0),(.07,.06),(.04,.12),(.055,.16)],mat(c),n=8,loc=(-1.80+.22*i,1.66,z+1.75)) for i,c in enumerate(("blau","rosa","weiss","yel"))]; box(None,(0,-.25,z+.006),(3.0,1.5,.010),mat("x_teppich"))
    e=ding(None,(-1.35,.60,z),.7); [limb(e,(a*.18,b*.18,0),(a*.18,b*.18,.45),.02,.022,mat("holzD")) for a in(-1,1) for b in(-1,1)]; box(e,(0,0,.47),(.44,.44,.05),mat("lila")); box(e,(0,.20,.78),(.42,.04,.55),mat("holzD")); katze(-1.35,.60,z+.50,.5,"grau"); pflanze(-1.84,.95,z,.9,5); [limb(None,(1.84,.62,z),(1.84,.62,z+1.45),.018,.018,mat("messing"))]; lathe(None,[(.22,0),(.12,.26)],mat("lampe",1,.9),n=10,loc=(1.84,.62,z+1.42))
    putzloch(-1.985,.1,z+1.5,.5,.5,11,1); [lathe(None,[(.06,0),(.075,.045),(.05,.07)],mat("weiss"),n=8,loc=(-.45+.3*i,-.95+.2*i,z+.01),rot=(1.2,i,0)) for i in range(2)]; U["streu"](0,-1.1,.0,1.8,10,["stein","brett"],12)
def dicht_bad():
    z=Z(4); bild(.9,2.02,z+1.5,.66,.80,"x_fenster",0,.5); lathe(None,[(.14,0),(.16,.25),(.22,.38),(.20,.42)],mat("weiss"),.9,1.2,n=10,loc=(1.45,1.45,z)); box(None,(1.45,1.78,z+.72),(.42,.18,.40),mat("weiss")); [box(None,(-.55+.14*i,1.97,z+1.05),(.12,.04,.5),mat(c)) for i,c in enumerate(("red","yel","blau"))]; limb(None,(-.75,1.95,z+1.32),(.0,1.95,z+1.32),.014,.014,mat("steel")); pflanze(-1.8,1.1,z,.7,8,"weiss"); schuh(-1.1,.2,z,.3,"blau"); schuh(-.95,.1,z,.1,"blau")
def erde():   # Erdreich im Schnitt, Strasse, Nachbarhaeuser, Bulli
    G0=Z(1)-.06
    for q in(-1,1):
        x0=q*(2.2+6); box(None,(x0,6,G0/2-2.5),(12,14.5,G0+4.9),mat("x_erde"),us=2.2); box(None,(x0,.3,G0),(12,3.0,.08),mat("d_gehweg"),us=1.3); box(None,(x0,6.5,G0-.02),(12,9.5,.09),mat("d_asphalt"),us=2.4); box(None,(x0,1.85,G0+.02),(12,.14,.12),mat("d_beton"),us=1)
    box(None,(0,.45,-2.6),(4.6,3.5,4.9),mat("x_erde"),us=2.2); box(None,(0,8,G0),(4.6,11,.08),mat("d_asphalt"),us=2.4)
    for a,b,r_,m_ in(((-9,-1.30,1.5),(-2.2,-1.30,1.35),.13,"rohrG"),((2.2,-1.30,.9),(9,-1.30,1.1),.16,"ziegelrot"),((2.2,-1.32,1.75),(9,-1.32,1.75),.05,"yel")): limb(None,a,b,r_,r_,mat(m_),n=8)
    lathe(None,[(.10,0),(.24,.22),(.20,.46),(.09,.56),(.13,.64)],mat("ziegelrot"),n=9,loc=(-3.3,-1.28,.15),rot=(0,.5,0))   # Roemervase
    e=ding(None,(3.2,-1.28,-.3),0,1.2); limb(e,(-.35,0,0),(.35,0,.15),.05,.05,mat("weiss")); [lathe(e,[(.02,-.06),(.08,0),(.02,.06)],mat("weiss"),n=6,loc=p) for p in((-.38,0,.05),(-.36,0,-.07),(.38,0,.20),(.40,0,.09))]
    def nach(x,y,w,h,n,dach=1.4):
        e=ding(None,(x,y,G0)); box(e,(0,0,2.0),(w,3.2,4.0),mat(f"d_haus{n}")); hh=h-4; k=max(1,round(hh/2)); [box(e,(0,0,4+hh/k*(i+.5)),(w,3.2,hh/k),mat(f"x_hausO{n}")) for i in range(k)]; U["prisma"](e,(0,0,h),(w,3.2,dach),mat("d_dach"),mat("d_putz")); box(e,(w*.25,-.3,h+dach),(.4,.4,.9),mat("ziegelrot"),us=.6); limb(e,(-w*.3,0,h+dach*.9),(-w*.3,0,h+dach+1),.02,.02,mat("dark"),n=5); [limb(e,(-w*.3-.3,0,h+dach+.5+.2*i),(-w*.3+.3,0,h+dach+.5+.2*i),.014,.014,mat("dark"),n=4) for i in range(3)]
    nach(-5.0,4.3,4.4,6.0,1); nach(5.0,4.3,4.4,8.0,2); nach(-9.5,4.8,4.4,8.0,3); nach(9.5,4.8,4.4,6.0,4); nach(-6.5,13,4.6,9.0,4); nach(7,13,4.6,10.0,3)
    e=ding(None,(-4.6,16,G0),0,1.0)   # zwei gotische Tuerme in der Ferne
    for q in(-1,1): box(e,(q*1.1,10,5),(1.5,1.5,10),mat("steinD")); lathe(e,[(.95,0),(.1,5.0),(.02,5.4)],mat("steinD"),n=8,loc=(q*1.1,10,10))
    vor=set(bpy.data.objects); U["transporter"](-4.15,.35,0,.95); [setattr(o,"location",o.location+Vector((0,0,G0+.04))) for o in bpy.data.objects if o not in vor and o.parent is None]
    vor=set(bpy.data.objects); U["laterne"](3.0,1.2,pi); U["muelltonne"](3.5,.55,"yel",.1,.3); U["muelltonne"](4.1,.6,"blau",-.1); U["baum"](-7.3,1.0,4.2,4); U["baum"](7.0,1.0,4.6,8); U["huetchen"](2.65,-.6); U["huetchen"](-2.55,-.7,.4); kasten(4.7,.5,.05,.2); U["streu"](-5,-1.0,1.5,2.5,16,["blatt","stein","zettel"],3); U["streu"](5,-1.0,1.5,2.5,16,["blatt","stein","zettel"],5); [setattr(o,"location",o.location+Vector((0,0,G0+.04))) for o in bpy.data.objects if o not in vor and o.parent is None]
    for x,zz in((3.75,2.62),(3.72,5.15),(-3.75,2.62)): U['nachbarin'](x,2.55,G0+zz)
    box(None,(0,42,14),(90,.1,44),mat("d_himmel",1,.85))
def dicht_buero():
    X=20; bild(X-1.18,.87,1.72,.42,1.30,"x_ordner",0,.1); bild(X+1.25,.865,1.22,.52,.35,"x_chef",-.05,.25); bild(X-.68,.875,1.20,.44,.20,"x_heimat",.06,.2); box(None,(X-.68,.855,1.78),(.56,.01,.02),mat("weiss")); [box(None,(X-.68+q*.36,.82,1.76),(.13,.05,.84),mat("leinen")) for q in(-1,1)]
    for i,(x,zz,c) in enumerate(((.42,1.50,"yel"),(.56,1.44,"rosa"),(1.02,1.46,"tuerkis"),(1.46,1.96,"yel"),(1.0,1.98,"rosa"))): box(None,(X+x,.872,zz),(.11,.008,.11),mat(c,1,.1),(0,.12*(-1)**i,0))
    box(None,(X-1.35,.68,1.42),(.46,.36,.20),mat("grau")); box(None,(X-1.35,.60,1.60),(.26,.02,.22),mat("papier"),(-.3,0,0)); box(None,(X-1.35,.46,1.24),(.24,.02,.34),mat("papier"),(.15,0,.05)); pflanze(X+1.55,.55,0,1.1,4,"weiss"); pflanze(X-1.66,.30,0,.8,9)
    [box(None,(X-1.42+.03*(i%2),.30,.04+.07*i),(.34,.26,.065),mat(("gruen","red","navy","weiss")[i%4]),(0,0,.1*(-1)**i)) for i in range(7)]; tasse(X+.20,-.42,.79); [box(None,(X+.18,-.20,.80+.012*i),(.22,.30,.010),mat("papier"),(0,0,.12*(-1)**i)) for i in range(7)]
    kette([(X-.47,-.30,.84),(X-.60,-.44,.80),(X-.48,-.50,.80),(X-.62,-.54,.80),(X-.50,-.56,.72)],.010,"red"); limb(None,(X-.20,-.44,.80),(X-.06,-.40,.80),.008,.008,mat("blau")); broetchen(None,(X+.34,-.46,.79),s=.8)
    umzugkiste(X-1.05,-.35,0,"x_umzug",.2); eimer(X+1.15,-.30,"blau","badew",.9); [limb(None,(X+1.0+.1*i,-.05,0),(X+1.05+.1*i,.02,1.1+.15*i),.028,.028,mat(c)) for i,c in enumerate(("kupfer","kupfer","grau"))]; katze(X-1.35,.60,1.53,-.4,"dark")
dicht_keller(); dicht_praxis(); dicht_schlaf(); dicht_schmitz(); dicht_bad(); dicht_buero(); erde()
def leben(t,s):   # was sich immer bewegt: Lampen pendeln, Fernseher, Dampf
    for e,c in((0,"lampe"),(2,"rosa"),(3,"lampe")):
        x=(.55,-.55,-.62)[(0,2,3).index(e)]; l=empty(None,(x,1.05,Z(e)+2.30)); l.rotation_euler=(.10*sin(t*2.3+e),.22*sin(t*3.1+e),0); limb(l,(0,0,0),(0,0,-.30),.008,.008,mat("dark"),n=4); lathe(l,[(.15,-.44),(.05,-.30),(.02,-.28)],mat(c,1,.5),n=9); lathe(l,[(.03,-.47),(.045,-.43),(.02,-.39)],mat("weiss",1,3),n=7)
    box(None,(1.30,1.495,Z(3)+.94),(.38,.01,.29),mat(f"x_tv{int(t*4)%2}",1,1.0))
