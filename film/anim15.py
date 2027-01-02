# anim.py timing.json OUT still t.. | seg i n : Reel im Konsolenspiel-Look
import sys,os,json,time
from math import exp
G=os.environ["GAME"]; src=open(G+"/game.py").read().split("# ---------- Kueche")[0].replace("os.path.dirname(os.path.abspath(__file__))",repr(G))
src=src.replace('J=json.load(open(D+name+".json")); im=bpy.data.images.load(D+name+".png",check_existing=True); iw,ih=im.size; px=np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3]','J,iw,ih,px=foto(name)')
src=src.replace('def man(k,loc','def man_alt(k,loc'); exec(src); exec(open(G+"/game.py").read().split("def cam(")[1].join(["def cam(",""]).split("def light()")[0])
_F={}
def foto(n):
    if n not in _F: im=bpy.data.images.load(D+n+".png",check_existing=True); iw,ih=im.size; _F[n]=(json.load(open(D+n+".json")),iw,ih,np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3])
    return _F[n]
TJ=json.load(open(sys.argv[1])); OUT=sys.argv[2]; MODE=sys.argv[3]; ARG=sys.argv[4:]; FPS=12; os.makedirs(OUT,exist_ok=True)
FRAU=.86  # Frauen grundsaetzlich etwas kleiner als Maenner
STY=dict(krause=dict(w=.255,sl="shirtK",sr=2,pt="pantsK",hd="handK",to="torsoK",hw=.25,d=.74),marek=dict(w=.205,sl="grey",sr=1,pt="denim",hd="handM",to="torsoM",hw=.232,d=.68),azubi=dict(w=.182,sl="sleeveA",sr=1,pt="pantsA",hd="handF",to="torsoA",hw=.215,d=.68,sc=.95),pruefer=dict(w=.20,sl="sleeveP",sr=1,pt="pantsP",hd="handK",to="torsoP",hw=.215,d=.68),kundin=dict(w=.20,sl="sleeveF",sr=1,pt="skirtF",hd="handF",to="torsoF",hw=.215,d=.72,frau=True))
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
        t=h["top"]; R=h["w"]*1.13; hl=empty(h,(0,.085,t*.52)); lathe(hl,[(R*1.02,0),(R*1.0,.05),(R*.88,.10),(R*.6,.145),(R*.2,.165)],mat(HELM),1,1.12,n=12); lathe(hl,[(R*1.10,-.008),(R*1.10,.008)],mat(HELM),1,1.18,n=12); box(hl,(0,-R*1.22,-.002),(R*1.3,.09,.014),mat(HELM),(.12,0,0)); box(hl,(0,0,.158),(.045,R*1.35,.022),mat(HELM))
    if beule: lathe(h,[(.03,0),(.026,.018),(.01,.03)],mat("beule"),n=8,loc=(.03,.05,h["top"]-.022))
    return r,b,h
RETRO=1
_lathe=lathe; _limb=limb
def lathe(par,prof,m,sx=1,sy=1,n=10,**kw): kw["smooth"]=False; return _lathe(par,prof,m,sx,sy,min(n,8),**kw)
def limb(par,a,b,r0,r1,m,n=8): return _limb(par,a,b,r0,r1,m,min(n,6) if r0<.03 else min(n,7))
def grob(im,n,stufen=32):   # Textur auf n Pixel verkleinern und auf wenige Farbstufen bringen
    w_,h_=im.size; f=max(1,round(max(w_,h_)/n))
    if f<1 or im.get("grob"): return
    x=np.array(im.pixels[:]).reshape(h_,w_,-1); h2,w2=max(1,h_//f),max(1,w_//f); y=x[:h2*f,:w2*f].reshape(h2,f,w2,f,-1).mean((1,3)); y[...,:3]=np.round(y[...,:3]*(stufen-1))/(stufen-1); im.scale(w2,h2); im.pixels=y.ravel().tolist(); im["grob"]=1; im.pack()
_mat=mat
def mat(tex,rep=1,emit=0,path=None):
    m=_mat(tex,rep,emit,path)
    for q in m.node_tree.nodes:
        if q.type=="TEX_IMAGE": grob(q.image,512 if tex in("d_himmel","d_wand","d_busseite","p_seite","p_seite2","d_plane","p_haube","p_seiter","d_hu") else 256 if tex[:2]=="p_" else 256 if tex[:2]=="d_" else 9999 if tex[:5]=="face_" or tex in("s_kurwa","s_kasse") else 150 if tex[:2]=="b_" else 100 if tex[:2]=="s_" else 128 if tex.startswith("torso") else 64,24 if tex[:2]=="b_" else 32)
    return m
HID=[]; CB=None
man_ohne=man
def man(k,loc,rz,arms=HANG,**kw):
    m=man_ohne(k,loc,rz,arms,**kw); r_,b,h=m; s=STY[k]; w=s["w"]; f=-w*s["d"]
    for q in(-1,1):
        x=q*w*.56
        if k not in("kundin","pruefer"): [box(r_,(x,-.150-.018*i,.103-.006*i),(.062,.007,.007),mat("white")) for i in range(3)]; box(r_,(x,-.098,.47),(.12,.05,.15),mat("dark")); box(r_,(x,-.127,.47),(.08,.012,.10),mat("steel"))
    if k not in("kundin","pruefer"):
        lathe(b,[(w*1.03,-.075),(w*1.05,-.045),(w*1.03,-.015)],mat("leder"),1.05,s["d"],n=12); box(b,(0,f*1.13,-.045),(.075,.02,.055),mat("gold"))
        box(b,(w*.72,f*.90,-.10),(.10,.06,.12),mat("leder"),(0,0,.5)); limb(b,(w*.72,f*.95,-.05),(w*.74,f*.98,.06),.010,.010,mat("oak")); box(b,(w*.745,f*.99,.07),(.075,.03,.03),mat("steel"),(0,0,.5))
        box(b,(-w*.72,f*.98,-.07),(.032,.018,.16),mat("zoll"),(0,0,-.5))
    if k=="krause":
        limb(h,(-h["w"]*1.00,.06,.055),(-h["w"]*1.02,-.075,.030),.0085,.0085,mat("gold")); limb(h,(-h["w"]*1.02,-.075,.030),(-h["w"]*1.02,-.095,.026),.0085,.002,mat("dark"))
        box(b,(-.135,f*.98,.375),(.055,.035,.085),mat("dark"),(-.2,0,-.3)); limb(b,(-.150,f*.95,.42),(-.150,f*.95,.50),.006,.004,mat("dark")); box(b,(-.135,f*1.08,.39),(.034,.004,.022),mat("gruen"),(-.2,0,-.3))
        for i in range(3): limb(b,(.115+.018*i,f*.99,.36),(.115+.018*i,f*.96,.435),.006,.006,mat(["blau","red","dark"][i]))
    if k=="marek":
        for q in(-1,1): lathe(b,[(.017,-.008),(.017,.008)],mat("gold"),n=8,loc=(q*.093,f*.985,.352),rot=(pi/2,0,0))
        lathe(b,[(.092,.545),(.096,.550),(.092,.555)],mat("gold"),n=10)
    if k=="azubi":
        for i in range(11): an=pi*(1.0+i/10); lathe(b,[(.016,-.012),(.018,.012)],mat("red"),n=6,loc=(.118*cos(an),.085*sin(an)-.012,.545))
        for q in(-1,1): lathe(b,[(.045,-.02),(.05,.02)],mat("dark"),n=10,loc=(q*.125,-.04,.545),rot=(0,pi/2,0))
    if k=="kundin":
        for i in range(13): an=pi*(1.0+i/12); lathe(b,[(.006,-.013),(.015,0),(.006,.013)],mat("white"),n=6,loc=(.108*cos(an),.115*sin(an)-.012,.535-.045*sin(pi*i/12)))
    e=COS
    if e in("stein","henge") and (k!="kundin" or e=="henge"):   # Fellumhang mit Zacken
        lathe(b,[(w*1.24,.20),(w*1.22,.33),(w*1.10,.45),(w*.72,.545)],mat("fell",2),1.08,s["d"]*1.10,n=12)
        for i in range(13): an=2*pi*i/13; box(b,(w*1.22*1.08*cos(an),w*1.22*s["d"]*1.1*sin(an),.18),(.075,.012,.075),mat("fell",1),(0,.78,an+pi/2))
        for i in range(5): limb(b,(-.09+.045*i,f*1.14,.43-.022*(2-abs(i-2))),(-.09+.045*i,f*1.16,.385-.022*(2-abs(i-2))),.011,.003,mat("white"))
    if e=="aegypt":
        lathe(b,[(w*1.12,.40),(w*1.00,.47),(w*.62,.555)],mat("nemes",(3,1)),1.08,s["d"]*1.12,n=14)
        if k=="kundin":
            R=h["w"]*1.16; t_=h["top"]; hu=empty(h,(0,.085,t_*.58)); lathe(hu,[(R*1.02,0),(R*1.0,.07),(R*.8,.14),(R*.35,.185)],mat("nemes",(1,1.6)),1,1.12,n=12)
            for q in(-1,1): box(h,(q*(R+.018),.02,-.055),(.05,.13,.26),mat("nemes",(1,2)),(0,q*-.22,0))
            box(h,(0,-.075,t_*.72),(.17,.02,.024),mat("gold")); limb(h,(0,-.085,t_*.76),(0,-.12,t_*.98),.012,.016,mat("gold")); box(h,(0,-.13,t_*1.0),(.03,.035,.022),mat("red"))
    if e=="pisa" and k in("krause","kundin"):   # Federhut bzw. Haube
        t_=h["top"]; R=h["w"]*(1.13 if k=="krause" else 1.1)
        if k=="kundin": hu=empty(h,(0,.09,t_*.62)); lathe(hu,[(R*1.12,-.02),(R*1.2,.03),(R*1.0,.08),(R*.4,.11)],mat("samt"),1,1.05,n=12)
        x0=R*.85
        for i in range(7): limb(h,(x0+.008*i,.06+.018*i,t_*.72+.028*i),(x0+.040+.006*i,.10+.02*i,t_*.72+.05+.026*i),.016,.004,mat("white"))
    if e=="neujahr":   # Partyhut, bei Krause auf dem Helm
        t_=h["top"]; R_=h["w"]*1.13
        if k=="marek":
            hu=empty(h,(0,.085,t_*.62)); lathe(hu,[(R_*1.03,-.03),(R_*1.05,.03)],mat("white"),1,1.15,n=12); lathe(hu,[(R_*1.0,.03),(R_*.92,.09),(R_*.62,.15),(R_*.15,.175)],mat("blau"),1,1.12,n=12); lathe(hu,[(.005,.15),(.045,.185),(.005,.225)],mat("white"),n=7)
        if k=="azubi": hu=empty(h,(.05,.085,t_*1.10),0); hu.rotation_euler=(0,.42,0); lathe(hu,[(.075,-.02),(.052,.07),(.028,.14),(.004,.21)],mat("tuerkis"),n=8); lathe(hu,[(.004,.19),(.027,.215),(.004,.24)],mat("white"),n=6)
        if k=="kundin": hu=empty(h,(0,.085,t_*.66)); lathe(hu,[(R_*1.06,-.02),(R_*1.14,.03),(R_*1.10,.09)],mat("staub"),1,1.14,n=12); lathe(hu,[(R_*1.05,.08),(R_*.8,.14),(R_*.2,.165)],mat("lila"),1,1.12,n=12)
    if e=="mond":
        c=h["top"]*.38; gl=glas(); pr=[(max(.004,.235*sin(pi*i/10)),-.235*cos(pi*i/10)) for i in range(1,11)]; lathe(h,pr,gl,1,1.05,n=18,loc=(0,.075,c+.015)); lathe(b,[(.165,.545),(.185,.56),(.185,.585),(.165,.60)],mat("chrom"),1,.95,n=14)
        for q in(-1,1): box(b,(q*w*.62,f*.96,.33),(.05,.03,.34),mat("white"),(-.12,0,0))
        box(b,(0,f*1.13,.18),(.17,.06,.11),mat("white")); [box(b,(-.05+.035*i,f*1.13-.034,.195),(.018,.008,.018),mat(["red","gruen","gold","blau"][i],1,.8)) for i in range(4)]
    if e=="zukunft":
        if k!="krause": limb(h,(.03,.09,h["top"]*.95),(.05,.09,h["top"]+.10),.006,.006,mat("steel")); lathe(h,[(.006,-.02),(.022,0),(.006,.02)],mat("red",1,2.5),n=8,loc=(.05,.09,h["top"]+.115))
        lathe(b,[(w*1.12,.38),(w*1.22,.43),(w*.75,.535)],mat("chrom",1),1.05,s["d"]*1.1,n=12); lathe(b,[(.03,-.006),(.03,.006)],mat("g_neon",1,2),n=10,loc=(0,f*1.18,.44),rot=(pi/2,0,0))
    return m
HELM="helm"; COS=""; _G=[]
def glas(f=(.75,.9,1,1),al_=.16):
    if not _G:
        m=bpy.data.materials.new("glas"); m.use_nodes=True; p=m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value=f; p.inputs["Alpha"].default_value=al_; p.inputs["Roughness"].default_value=.4; _G.append(m)
    return _G[0]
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
KAP={}
EP=["heute","stein","henge","aegypt","pisa","mauer","mond","zukunft","neujahr","strasse","kabine","innen","baumarkt","halle"]
def fels(x,y,s,m="stein",z=0,sd=0): R=random.Random(sd+int(x*7+y*13)); lathe(None,[(s*.75,0),(s*R.uniform(.9,1.1),s*.3),(s*.7,s*.68),(s*.25,s*.9)],mat(m,2),1,.8,n=7,loc=(x,y,z),rot=(0,0,R.uniform(0,3)),smooth=False)
def bus(X,Y,rz=0):
    e=empty(None,(X,Y,0),rz); box(e,(0,0,.78),(2.3,.95,1.0),mat("white")); box(e,(-1.32,0,.58),(.5,.93,.62),mat("white")); box(e,(-1.19,0,.98),(.34,.88,.42),mat("win"),(0,-.35,0)); box(e,(.25,-.485,.86),(1.1,.02,.62),mat("s_krause")); box(e,(-.78,-.485,.98),(.44,.02,.36),mat("blau")); box(e,(-1.585,0,.38),(.06,.9,.14),mat("dark")); box(e,(-1.60,-.3,.55),(.03,.16,.10),mat("gold",1,1.5))
    for x in(-1.0,.72): lathe(e,[(.10,-.08),(.24,-.075),(.24,.075),(.10,.08)],mat("dark"),n=14,loc=(x,-.44,.24),rot=(pi/2,0,0)); lathe(e,[(.11,-.09),(.11,.09)],mat("steel"),n=10,loc=(x,-.44,.24),rot=(pi/2,0,0))
    limb(e,(-.9,-.3,1.34),(1.1,-.3,1.34),.03,.03,mat("steel")); limb(e,(-.9,-.2,1.36),(1.1,-.2,1.36),.03,.03,mat("oak"))
def carport(X,Y,sc=1,alt=False):
    e=empty(None,(X,Y,0)); e.scale=(sc,)*3; h=mat("oak",1)
    for x,y,g in((-1.25,-.7,1.95),(1.25,-.7,1.62),(-1.25,.7,1.98),(1.25,.7,1.66)): limb(e,(x,y,0),(x+.09*(1 if x>0 else .4),y,g),.06,.055,h,n=6)
    for y in(-.7,.7): box(e,(.03,y,1.83),(2.95,.11,.13),h,(0,.125,0),us=.6)
    for i in range(7): box(e,(-1.2+i*.41,0,1.99-i*.051),(.08,1.9,.09),h,(0,.125,0))
    box(e,(.03,0,1.93),(3.0,1.95,.03),mat("ply" if not alt else "steind",1),(0,.125,0)); box(e,(1.13,-.78,.95),(.09,.03,1.2),mat("ply",1),(0,.5,0)); box(e,(-1.17,-.76,1.35),(.26,.02,.05),mat("band"),(0,.5,0)); box(e,(1.33,-.74,.04),(.30,.24,.05),mat("ziegel",1),us=.5); box(e,(1.32,-.74,.09),(.22,.18,.05),mat("ply",1))
def welt():
    B=dict(heute="sand",stein="g_erde",henge="g_gras",aegypt="g_wueste",pisa="g_pflaster",mauer="g_pflaster",mond="g_mond",zukunft="g_neon",neujahr="g_estrich")
    for n_,ep in enumerate(EP):
        X=20*n_; box(None,(X,1.6,-.05),(12,11,.1),mat(B[ep],1),us=1.5); box(None,(X,6.2,2.6),(9.2,.05,9.2),mat("b_"+ep,1,.62 if ep not in("mond","neujahr") else .9))
    # heute
    X=0; carport(X,1.9); bus(X+1.25,4.1,.12); q=mat("ply",1)
    for i in range(3): box(None,(X-1.55+.03*i,.95,.07+.13*i),(.52,.34,.12),mat("grey",1),(0,0,.08*i))
    for i in range(4): box(None,(X-.55,3.0+i*.02,.06+.07*i),(1.5,.4,.055),mat("oak",1),us=.6)
    for x,y in((X+1.62,.5),(X-1.75,.2)): lathe(None,[(.15,0),(.15,.02),(.10,.025),(.075,.17),(.055,.30),(.03,.42)],mat("red"),n=10,loc=(x,y,0)); lathe(None,[(.079,.17),(.060,.27)],mat("white"),n=10,loc=(x,y,.002))
    lathe(None,[(.09,0),(.12,.22)],mat("dark"),n=10,loc=(X+1.25,.75,0)); limb(None,(X+1.25,.72,.15),(X+1.34,.85,.95),.014,.014,q); box(None,(X-.2,2.6,.45),(.05,.05,.9),q); 
    # steinzeit
    X=20; [fels(X+x,y,s) for x,y,s in((-1.7,1.3,.55),(-1.25,1.9,.75),(1.75,1.9,.8),(1.45,.75,.24),(-1.5,.3,.18),(.55,3.0,.5))]
    for x in(X-1.95,X-.35): pass
    box(None,(X-1.2,2.6,1.2),(.5,.4,2.4),mat("steind",1),us=1); box(None,(X+1.45,2.7,1.2),(.55,.45,2.4),mat("steind",1),us=1); box(None,(X+.1,2.65,2.5),(3.5,.6,.45),mat("stein",1),(0,.06,0),us=1)
    lathe(None,[(.10,-.09),(.44,-.09),(.47,0),(.44,.09),(.10,.09)],mat("stein",2),n=16,loc=(X+.02,1.15,.46),rot=(pi/2,.1,0),smooth=False); lathe(None,[(.10,-.12),(.10,.12)],mat("oak"),n=8,loc=(X+.02,1.15,.46),rot=(pi/2,0,0))
    for i in range(8): an=i*.785; fels(X-.98+.25*cos(an),.62+.20*sin(an),.085,"steind")
    for i in range(3): limb(None,(X-.98+.17*cos(i*2.1),.62+.17*sin(i*2.1),.03),(X-.98-.08*cos(i*2.1),.62-.08*sin(i*2.1),.26),.03,.025,mat("oak"))
    for x,y,rz in((1.15,.35,.5),(.75,.62,-.4)): e=empty(None,(X+x,y,.05),rz); limb(e,(-.13,0,0),(.13,0,0),.022,.022,mat("white")); [lathe(e,[(.01,-.03),(.035,0),(.01,.03)],mat("white"),n=7,loc=(sx,sy,0)) for sx in(-.14,.14) for sy in(-.025,.025)]
    # stonehenge
    X=40
    for x,y,s in((-1.35,2.6,1.),(1.35,2.9,1.),(0.05,3.7,1.1)):
        for q_ in(-1,1): box(None,(X+x+q_*.42*s,y,.95*s),(.34*s,.32*s,1.9*s),mat("stein",1),(0,.02*q_,.1*q_),us=.9)
        box(None,(X+x,y,2.03*s),(1.32*s,.36*s,.28*s),mat("steind",1),(0,.03,0),us=.9)
    box(None,(X+1.35,1.2,.17),(1.0,.36,.32),mat("stein",1),(0,.05,.4),us=.9); fels(X-1.5,.9,.22); box(None,(X-1.62,1.35,.5),(.04,.04,1.0),mat("oak")); box(None,(X-1.62,1.32,.95),(.46,.03,.32),mat("s_krause"),(0,.05,0))
    for i in range(10): limb(None,(X-1.25+.14*(i%5),1.75+.1*(i//5),.0),(X-1.25+.14*(i%5),1.75,.12),.012,.008,mat("g_gras"))
    for x,y in((X+1.75,1.9),(X-.55,2.2)):   # Schafe
        e=empty(None,(x,y,0),.5); R=random.Random(3); [lathe(e,[(.03,-.09),(.10,-.02),(.09,.05),(.03,.09)],mat("white"),n=7,loc=(R.uniform(-.17,.17),R.uniform(-.08,.08),.30+R.uniform(-.05,.07))) for _ in range(12)]; box(e,(-.27,-.02,.36),(.12,.10,.14),mat("dark")); [box(e,(a_,b_,.10),(.035,.035,.2),mat("dark")) for a_ in(-.13,.13) for b_ in(-.05,.05)]
    # aegypten
    X=60
    for i in range(7): w_=2.7-i*.36; box(None,(X+.15,3.7,.17+i*.33),(w_,w_*.7,.33),mat("quader",1),us=.8)
    for i in range(3): box(None,(X-1.55+.5*(i%2)-.1*i,1.4+.1*i,.17+.31*(i//2)),(.46,.42,.30),mat("quader",1),(0,0,.1*i),us=.6)
    for i in range(4): limb(None,(X+.9+.26*i,.95,.05),(X+.9+.26*i,1.75,.05),.05,.05,mat("oak"))
    box(None,(X+1.35,1.35,.30),(.75,.55,.38),mat("quader",1),us=.6); 
    for x in(X-1.72,X+1.9): lathe(None,[(.16,0),(.17,.05),(.12,.12),(.12,1.7),(.20,1.95),(.22,2.05)],mat("nemes",(1,5)),n=12,loc=(x,2.3,0))
    lathe(None,[(.06,0),(.13,.12),(.11,.26),(.05,.33),(.07,.38)],mat("wurst"),n=10,loc=(X-1.3,.65,0)); lathe(None,[(.05,0),(.10,.10),(.08,.2),(.05,.26)],mat("ziegel"),n=10,loc=(X-1.05,.75,0))
    # pisa
    X=80; e=empty(None,(X+.05,4.0,-.1)); e.rotation_euler=(0,.20,0); ma=mat("marmor",2)
    for i in range(7):
        z=.62*i; lathe(e,[(.62,z),(.62,z+.50)],mat("marmor",(6,1)),n=14); lathe(e,[(.80,z+.50),(.82,z+.56),(.80,z+.62)],ma,n=16)
        for q_ in range(12): an=2*pi*q_/12; limb(e,(.74*cos(an),.74*sin(an),z),(.74*cos(an),.74*sin(an),z+.5),.035,.035,ma,n=6); 
        for q_ in range(5): an=pi*(1.1+.2*q_); box(e,(.60*cos(an),.60*sin(an),z+.24),(.16,.10,.32),mat("dark"),(0,0,an+pi/2))
    lathe(e,[(.45,4.34),(.45,4.85),(.5,4.9)],ma,n=12); limb(e,(0,0,4.9),(0,0,5.4),.015,.015,mat("steel")); box(None,(X-1.0,2.5,.5),(.05,.05,1.0),mat("oak"),(0,-.5,0)); box(None,(X+1.0,3.3,1.2),(.10,.10,2.8),mat("oak",1),(0,-.42,0),us=.5)
    for x in(X-1.65,X+1.7): lathe(None,[(.16,0),(.22,.28),(.24,.34)],mat("wurst"),n=10,loc=(x,1.1,0)); [lathe(None,[(.05,-.08),(.12,0),(.05,.10)],mat("gruen"),n=8,loc=(x+.1*cos(i),1.1+.1*sin(i),.44+.09*(i%3))) for i in range(6)]
    for i in range(5): box(None,(X-1.35+.22*(i%3),1.55,.06+.12*(i//3)),(.20,.14,.11),ma,(0,0,.1*i))
    # mauer
    X=100; m_=mat("ziegel",1)
    box(None,(X,2.4,.55),(9,.5,1.1),mat("steind",1),us=.9)
    for i in range(12): box(None,(X-3.3+i*.6,2.2,1.24),(.36,.14,.30),mat("stein",1),us=.9)
    box(None,(X-1.55,2.7,1.0),(1.1,.9,2.0),mat("stein",1),us=.9); box(None,(X-1.55,2.68,2.08),(1.4,1.15,.14),mat("steind",1),us=.9); [box(None,(X-2.1+i*.36,2.15,2.26),(.22,.12,.22),mat("stein",1)) for i in range(4)]; box(None,(X-1.55,2.24,1.45),(.22,.05,.34),mat("dark"))
    for i in range(9): box(None,(X+1.0+.27*(i%3)+.05*(i//3),1.2,.07+.14*(i//3)),(.25,.2,.13),mat("stein",1),us=.5)
    limb(None,(X+.35,2.2,1.05),(X+.35,2.0,2.3),.02,.02,mat("oak")); lathe(None,[(.10,0),(.13,.22)],mat("oak"),n=9,loc=(X-1.2,1.0,0)); lathe(None,[(.12,.18),(.11,.21)],mat("grey"),n=9,loc=(X-1.2,1.0,0))
    # mond
    X=120
    for x,y,s in((-1.2,1.0,.32),(1.3,1.6,.45),(.2,2.4,.5),(-1.7,3.2,.6)): lathe(None,[(s*1.15,0),(s,.07),(s*.8,.02),(.02,.0)],mat("g_mond",2),n=14,loc=(X+x,y,.0),cap=False)
    e=empty(None,(X-1.25,3.2,0)); lathe(e,[(.55,.55),(.62,.7),(.62,1.05),(.5,1.2)],mat("gold",1),n=8,smooth=False); lathe(e,[(.42,1.2),(.52,1.4),(.45,1.85),(.2,2.0)],mat("steel",1),n=8,smooth=False); box(e,(0,-.5,1.55),(.26,.06,.24),mat("win")); [ (limb(e,(.45*cos(q_),.45*sin(q_),.75),(.95*cos(q_),.95*sin(q_),.04),.03,.03,mat("steel")),lathe(e,[(.14,0),(.12,.04)],mat("gold"),n=8,loc=(.95*cos(q_),.95*sin(q_),0))) for q_ in(.8,2.35,3.9,5.5)]; [box(e,(0,-.72-.02*i,.12+.14*i),(.26,.03,.02),mat("steel")) for i in range(4)]
    fels(X+1.7,.8,.16,"g_mond"); fels(X-1.55,.45,.12,"g_mond"); [box(None,(X+.35+.13*(i%2)+.0*i,.9-.24*i,.003),(.09,.17,.008),mat("steind")) for i in range(5)]; box(None,(X+1.1,1.0,.12),(.34,.24,.22),mat("red")); box(None,(X+1.1,1.0,.25),(.16,.04,.05),mat("dark"))
    # zukunft: Carport als Tempel
    X=140; box(None,(X+.1,2.9,.12),(4.0,2.7,.24),mat("marmor",1),us=1.5); box(None,(X+.1,2.8,.27),(3.6,2.4,.08),mat("chrom",1),us=1.5); KAP["cz"]=1; e0=len(bpy.data.objects); carport(X+.1,2.9,.98,True)
    for x in(-1.7,-.85,.1,.95,1.8): lathe(None,[(.10,0),(.03,.03),(.022,.62),(.045,.66),(.02,.71)],mat("gold"),n=10,loc=(X+x,1.35,0))
    for x0,x1 in((-1.7,-.85),(.95,1.8)):
        for i in range(8): p=lambda q_:(X+x0+(x1-x0)*q_,1.35,.62-.20*4*q_*(1-q_)); limb(None,p(i/8),p((i+1)/8),.022,.022,mat("samt"))
    box(None,(X+.62,1.45,.95),(.60,.04,.36),mat("s_tempel",1,.8),(-.15,0,0)); limb(None,(X+.62,1.47,0),(X+.62,1.47,.8),.025,.025,mat("steel"))
    for x in(-1.55,1.75): lathe(None,[(.07,.32),(.10,.36),(.10,.40)],mat("dark"),n=8,loc=(X+x,1.75,0)); lathe(None,[(.08,.40),(.02,.42)],mat("gold",1,4),n=8,loc=(X+x,1.75,0))
def rohbau():
    X=160; z=mat("ziegel",1); gr=mat("steind",1); o_=mat("oak",1)
    box(None,(X,2.6,.50),(7,.22,1.0),z,us=.7); [box(None,(X+x,2.55,1.7),(.34,.34,3.4),gr,us=.9) for x in(-1.95,1.95)]; box(None,(X,2.55,3.35),(7,.4,.34),gr,us=.9); box(None,(X-1.15,2.6,1.13),(1.3,.24,.26),z,us=.7)
    [box(None,(X-1.7+i*.27,2.6,1.33),(.24,.2,.12),z,us=.5) for i in range(3)]
    for q in(-1,1): limb(None,(X+1.45+q*.17,1.75,0),(X+1.38+q*.15,2.35,2.5),.028,.028,o_)   # Leiter
    for i in range(7): box(None,(X+1.45-.01*i,1.80+.085*i,.25+.33*i),(.34,.04,.05),o_)
    box(None,(X-1.42,2.44,1.62),(.62,.03,.62),mat("s_kurwa",1,.35),(0,.06,0))
    lathe(None,[(.15,0),(.19,.32)],mat("blau"),n=8,loc=(X-1.30,1.15,0)); lathe(None,[(.16,.27),(.17,.29)],mat("luft"),n=8,loc=(X-1.30,1.15,0)); limb(None,(X-1.30,1.32,0),(X-1.30,1.32,.82),.018,.018,o_); box(None,(X-1.30,1.29,.80),(.44,.03,.22),mat("s_bad",1,.35),(0,-.07,0))   # das Bad
    box(None,(X+.95,2.42,1.55),(.42,.12,.56),mat("grey",1)); box(None,(X+.95,2.35,1.55),(.34,.02,.46),mat("dark"))   # Sicherungskasten
    for i in range(6): box(None,(X+.83+.048*i,2.33,1.66),(.03,.03,.07),mat(["red","white","blau"][i%3],1,.4))
    R=random.Random(6)
    for i,m_ in enumerate(["red","blau","gold","gruen","red","blau","dark"]):
        p=[(X+.80+.05*i,2.33,1.36)]; 
        for j in range(4): p.append((p[-1][0]+R.uniform(-.16,.16),2.30-.10*j,p[-1][2]-R.uniform(.16,.34)))
        [limb(None,p[j],p[j+1],.013,.013,mat(m_)) for j in range(4)]
    limb(None,(X-.62,1.75,0),(X-.62,1.75,1.45),.02,.02,mat("steel")); box(None,(X-.62,1.70,1.52),(.34,.10,.22),mat("gold")); box(None,(X-.62,1.64,1.52),(.28,.02,.16),mat("white",1,3))   # Baustrahler
    box(None,(X+.32,1.55,.33),(.62,.44,.05),o_,us=.5); [box(None,(X+.32+x,1.55,.16),(.05,.40,.32),o_) for x in(-.25,.25)]
    for x,y_,w_ in((-.45,.55,.5),(-.15,.75,1.9),(1.25,.35,-.6)): e_=empty(None,(X+x,y_,.05),w_); lathe(e_,[(.045,0),(.045,.16),(.018,.23),(.018,.30)],mat("gruen"),n=8,rot=(0,pi/2,0))
    for i in range(40): box(None,(X+R.uniform(-1.8,1.8),R.uniform(-.6,2.0),.006),(.05,.03,.004),mat(["red","gold","tuerkis","rosa","blau"][i%5]),(0,0,R.uniform(0,3)))
    for x,y_,w_,h_ in((-1.0,2.6,1.9,.05),(.9,2.6,2.2,.05)): box(None,(X+x,2.6,1.03 if x>0 else 1.28),(1.2,.30,h_),mat("white"))
    box(None,(X,2.5,3.55),(7,.5,.08),mat("white"))
    for i in range(9): x=-1.75+.44*i; lathe(None,[(.002,-.07),(.055,.02),(.002,.09)],mat(["red","gold","blau","gruen","rosa"][i%5],1,.6),n=6,loc=(X+x,2.36,3.02-.18*sin(pi*i/8)))   # Girlande
    for i in range(8): x=-1.75+.44*i; limb(None,(X+x,2.36,3.10-.18*sin(pi*i/8)),(X+x+.44,2.36,3.10-.18*sin(pi*(i+1)/8)),.008,.008,mat("dark"))
    for i in range(5): box(None,(X+1.72,1.05+.02*i,.06+.115*i),(.42,.30,.10),mat("grey",1),(0,0,.06*i))
    for i in range(7): x=R.uniform(-1.6,1.6); lathe(None,[(.16,0),(.12,.018),(.02,.02)],mat("estr"),n=7,loc=(X+x,R.uniform(-.1,1.2),0))
def al(loc,e,sz,c,to): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"umwelt.py")).read())
NEU=dict(strasse=180,kabine=200,innen=220,baumarkt=240,halle=260)
for n_ in sorted({q[3].get("ep") for q in TJ["shots"]}): globals()[n_](NEU[n_]) if n_ in NEU else None
if any(q[3].get("ep") not in NEU for q in TJ["shots"]): welt(); rohbau()
LI=al((.45,-.55,2.05),9,.5,(1,.88,.70),(.5,.75,1.4))
SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.denoising_prefilter="FAST"; c.seed=1; c.max_bounces=1; c.diffuse_bounces=1; c.glossy_bounces=0; c.transmission_bounces=0; c.use_adaptive_sampling=False; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.image_settings.file_format="PNG"; SC.render.image_settings.compression=15; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",4)); SC.render.use_persistent_data=True
BASE=set(o.name for o in bpy.data.objects); MB=set(m.name for m in bpy.data.meshes)
ez=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def haarig(h,mt,L,bw=1.):   # Bart aus kleinen Zotteln
    RR=random.Random(5); wd=h["w"]; n_=int(26+L*150)
    for i_ in range(n_):
        v_=RR.random(); z_=-.088-L*v_; br=wd*.72*(1-.72*v_)*bw; x_=RR.uniform(-1,1)*br; y_=-.030-.035*(1-(x_/max(br,.01))**2)-.02*v_-max(0,L*v_-.10)*.42+RR.uniform(-.010,.010); r_=RR.uniform(.020,.031); lathe(h,[(r_*.3,-r_*1.9),(r_,-r_*.3),(r_*.9,r_*.6),(r_*.3,r_*1.1)],mat(mt),n=6,loc=(x_,y_,z_),rot=(RR.uniform(-.3,.3),x_*2,0))
def alter(m,wer):   # 20 Jahre aelter: grauer Bart, Pflanzen auf dem Helm
    haarig(m[2],"bartg",dict(K=.16,Z=.40)[wer]); 
    if wer=="K":
        h_=m[2]; [limb(h_,(-.10+.05*i_,.06,.28),(-.13+.065*i_+.02*(i_%2),.05,.40+.03*(i_%3)),.012,.003,mat("d_hecke",1)) for i_ in range(5)]; lathe(h_,[(.05,0),(.085,.05),(.06,.055)],mat("nest"),n=8,loc=(.05,.10,.30)); lathe(h_,[(.02,.04),(.03,.07),(.01,.11)],mat("gold"),n=6,loc=(.05,.10,.30))
def tuch(m,w): box(m[1],(.30+.10*w,-.34,.80),(.16,.012,.20),mat("white"),(0,.3*w,0))
def schrank(x,y,z,ry,rz=0): e_=ding(None,(x,y,z)); e_.rotation_euler=(0,ry,rz); box(e_,(0,0,0),(.62,.24,.72),mat("white")); box(e_,(-.155,-.125,0),(.29,.012,.66),mat("d_pfuetze")); box(e_,(.155,-.125,0),(.29,.012,.66),mat("d_pfuetze")); [box(e_,(q*.03,-.14,0),(.02,.02,.14),mat("chrom")) for q in(-1,1)]
def verkaeufer(x,y,ru):   # laeuft weg, nur von hinten zu sehen
    e_=ding(None,(x,y,.05*abs(sin(ru*13)))); s_=sin(ru*13); [limb(e_,(q*.10,0,.85),(q*.11,-.28*s_*q,.45),.09,.075,mat("denim")) or limb(e_,(q*.11,-.28*s_*q,.45),(q*.11,-.28*s_*q-.25*max(0,-s_*q),.07),.075,.06,mat("denim")) for q in(-1,1)]
    lathe(e_,[(.19,.82),(.21,1.1),(.20,1.35),(.09,1.46)],mat("red"),1.05,.7,n=10); box(e_,(0,-.155,1.18),(.30,.012,.13),mat("d_hilfe",1,.3)); [limb(e_,(q*.20,0,1.36),(q*.30,.20*s_*q,1.12),.06,.05,mat("red")) or limb(e_,(q*.30,.20*s_*q,1.12),(q*.24,.20*s_*q+.2,1.28),.05,.04,mat("haut")) for q in(-1,1)]; lathe(e_,[(.06,1.44),(.115,1.55),(.12,1.68),(.06,1.79)],mat("haut"),n=9); lathe(e_,[(.125,1.60),(.13,1.72),(.06,1.82)],mat("leder"),n=9)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"szenen15.py")).read())
EINST=dict(**SZ15,
auto="""
transporter(o+.1,-.6,k.get("rz",.62)); C((o+.1,-7.2,1.95),(o+.05,-.6,.95),50)
""",
# --- Rohbau: Nahaufnahmen K, M, F, Z ---
ik="""
m=K_(o-.34,-.55,.14,k.get("yell",0),hz=-.10)
if k.get("alt"): alter(m,"K"); verwildert(o)
if k.get("sturz") is not None:
    v_=u-k["sturz"]; fz=max(.37,1.75-5.5*max(0,v_)**2) if v_>0 else 1.75; schrank(o+.52,.25,fz,min(.35,2.2*max(0,v_)),.1)
    if fz<=.37: [lathe(None,[(.02,-.05),(.07+.35*(v_-.5),0),(.02,.06)],mat("staub"),n=6,loc=(o+.52+.5*(v_-.45)*cos(i_)*1.2,.1,.12+.3*(v_-.45)*abs(sin(i_)))) for i_ in range(9) if v_<1.0]; q=.03*max(0,1-(v_-.5)*3); C=lambda P,Z,f:cam((P[0]+sh(q),P[1],P[2]+sh(q)),(Z[0]+sh(q),Z[1],Z[2]+sh(q)),f)
if not k.get("alt"): Z_(o+1.22,3.75,-.3)
eimer(o+.46,-1.25,"blau","estr",.8,.80); box(None,(o+.45,-1.22,.77),(1.2,.3,.05),mat("oak",1),(0,0,.06),us=.5)
nh=k.get("nah",0); C((o+.02-.12*nh,-2.55+.55*nh+(.15+.2*k.get("yell",0))*p,1.46+.04*nh),(o-.14-.16*nh,-.3,1.47+.05*nh),50)
""",
im="""
if k.get("boom2"): schrank(o+.42,-.30,max(.38,1.9-6*u*u) if u<.55 else .38,.25+.1*min(1,u*2),.1)
M_(o-.10,-.50,.10,hz=.05); Z_(o+1.20,3.9,-.3); becher(o-.42,-1.28,.80,s=1.2); box(None,(o-.45,-1.25,.77),(1.0,.3,.05),mat("oak",1),(0,0,-.06),us=.5)
C((o+.08,-2.45+(.15+.3*k.get("zoom",0))*p+(sh(.03) if k.get("boom2") and .3<u<.75 else 0),1.42),(o+.0,-.3,1.46),49)
""",
if_="""
m=F_(o+.20,-.50,-.10,hz=.05); [schrank(o-.72,1.9,.38,.2)]
if k.get("alt"): verwildert(o)
C((o+.02,-2.30+(.12+.2*k.get("zoom",0))*p,1.30),(o+.12,-.3,1.30),48)
""",
iz="""
m=Z_(o+.14,-.50,-.10,hz=.05); alter(m,"Z"); verwildert(o)
C((o+.0,-2.30+.15*p,1.34),(o+.08,-.3,1.38),49)
""",
krach="""
ui=.17; nach=u>=ui; v_=max(0,u-ui); wk=max(0,1-v_*1.6)
if nach: lathe(None,[(.95,0),(.95,.012)],mat("dark"),1,.8,n=11,loc=(o+.1,.6,.0)); [box(None,(o+.1+.92*cos(i_*.52),.6+.74*sin(i_*.52),.03),(.26,.16,.09),mat("d_beton",1),(.2*sin(i_),.2*cos(i_*2),i_*.52)) for i_ in range(12)]
dz=(1.05-36*u*u if not nach else -.35+.06*sin(v_*30)*wk); e_=ding(None,(o+.05,.62,dz+.35),.35); e_.rotation_euler=(.28+(.25*(1-u/ui) if not nach else 0),.22+(.30*(1-u/ui) if not nach else .05*sin(v_*26)*wk),.35); lathe(e_,[(.44,-.10),(.48,0),(.44,.02)],mat("white"),n=10); limb(e_,(.0,.38,0),(.0,.38,1.25),.02,.02,mat("chrom")); rohr(e_,[(0,.38,1.25),(0,.10,1.32),(0,.02,1.26)],.018,mat("chrom")); lathe(e_,[(.09,0),(.03,.05)],mat("chrom"),n=8,loc=(0,.02,1.20)); [limb(e_,(.05*sin(i_),.02+.04*cos(i_),1.18-.25*((t*2+i_*.3)%1)),(.05*sin(i_),.02+.04*cos(i_),1.08-.25*((t*2+i_*.3)%1)),.006,.006,mat("d_pfuetze")) for i_ in range(6)]; box(e_,(.42,.0,.6),(.02,.8,1.2),mat("d_pfuetze"))
if nach: [lathe(None,[(.02,-.05),(.10+.42*v_,0),(.02,.06)],mat("staub"),n=6,loc=(o+.1+(.75+1.0*v_)*cos(i_*.63),.6+(.55+.7*v_)*sin(i_*.63),.10+.7*v_*(1+.5*(i_%2)))) for i_ in range(10) if v_<.62]; [box(None,(o+.1+(.5+2.3*v_)*cos(i_*.9),.55-(.3+1.5*v_)*abs(sin(i_*.9)),max(.05,.2+(3.2+.4*(i_%3))*v_-7.5*v_*v_)),(.16,.12,.07),mat("d_beton",1),(v_*9+i_,v_*7,i_)) for i_ in range(9)]
if not nach: [box(None,(o+.1+.5*cos(i_*1.3),.6+.4*sin(i_*1.3),2.1+.2*(i_%3)-6*u),(.12,.10,.05),mat("d_beton",1),(u*9+i_,i_,0)) for i_ in range(6)]
F_(o+.62,2.05,-.2,hz=.0); s_=.09*wk if nach else 0
C((o-.12+sh(s_),-3.0+.25*p,1.72+sh(s_)),(o+.12,.9,.98),50)
""",
loch="""
lathe(None,[(.95,0),(.95,.012)],mat("dark"),1,.8,n=11,loc=(o+.1,.6,.0)); [box(None,(o+.1+.92*cos(i_*.52),.6+.74*sin(i_*.52),.03),(.26,.16,.09),mat("d_beton",1),(.2*sin(i_),.2*cos(i_*2),i_*.52)) for i_ in range(12)]
dz=-.35 if k.get("ruhe") else -.35*ez(u/.25); e_=ding(None,(o+.05,.62,dz+.35),.35); e_.rotation_euler=(.28,.22+.02*sin(t*9),.35); lathe(e_,[(.44,-.10),(.48,0),(.44,.02)],mat("white"),n=10); limb(e_,(.0,.38,0),(.0,.38,1.25),.02,.02,mat("chrom")); rohr(e_,[(0,.38,1.25),(0,.10,1.32),(0,.02,1.26)],.018,mat("chrom")); lathe(e_,[(.09,0),(.03,.05)],mat("chrom"),n=8,loc=(0,.02,1.20)); [limb(e_,(.05*sin(i_),.02+.04*cos(i_),1.18-.25*((t*2+i_*.3)%1)),(.05*sin(i_),.02+.04*cos(i_),1.08-.25*((t*2+i_*.3)%1)),.006,.006,mat("d_pfuetze")) for i_ in range(6)]; box(e_,(.42,.0,.6),(.02,.8,1.2),mat("d_pfuetze"))
[lathe(None,[(.02,-.05),(.10+.25*u,0),(.02,.06)],mat("staub"),n=6,loc=(o+.1+(.7+.6*u)*cos(i_),.6+(.5+.4*u)*sin(i_),.1+.25*u)) for i_ in range(8) if u<.7 and not k.get("ruhe")]
if k.get("ruhe"): box(None,(o-.45,-.15,max(.03,1.9-9*u*u)),(.20,.20,.02),mat("white"),(u*5 if u<.45 else 0,0,.4))
huetchen(o-.95,.0,.2); C((o-.15+sh(.02),-2.6+.2*p,2.35+sh(.02)),(o+.05,.75,.42),48)
""",
alt="""
verwildert(o); m=Z_(o+.62,1.0,-.2); alter(m,"Z"); m=kr(o-.55,1.0,.2,4,hrot=(.25,0,.1),blink=1); alter(m,"K")
C((o+.14,-4.0+.3*p,1.75),(o+.06,1.0,1.28),54)
""",
# --- Strasse ---
sk="""
m=K_(o-.34,-2.25,.14,k.get("yell",0),hz=-.10)
if k.get("alt"): alter(m,"K")
if k.get("bus",1): transporter(o+1.5,.9,-1.02); 
if k.get("bus",1) and k.get("alt"): pass
huetchen(o+.55,-2.9,.2,s=1.1); vogel(o-.9+1.2*p,5.2,4.2,1.1,1)
C((o+.02,-4.25+(.15+.2*k.get("yell",0))*p,1.46),(o-.14,-2,1.50),50)
""",
sz="""
w_=sin(t*7); m=az(o+.10,-2.25,-.08,1,hrot=(.05+.05*tk,.10*sin(t*3),.05),jaw=j("Z",.024),blink=1 if (i%19) in(4,5) else 0); tuch(m,w_)
[lathe(m[2],[(.003,-.014),(.010,0),(.003,.016)],mat("d_pfuetze",1,.6),n=6,loc=(q*(.045+.02*((t*1.2+q_)%1)),-.10,.10-.16*((t*1.2+q_)%1))) for q in(-1,1) for q_ in(0,.5)]
transporter(o+1.6,1.3,-1.02); warnbake(o-.62,-2.7,.3); vogel(o+.9-1.2*p,5.2,4.2,1.1,1)
C((o-.02,-4.1+.15*p,1.36),(o+.06,-2,1.42),50)
""",
sv="""
ra=k.get("rast",0); vx=o+.5-(5.6 if not ra else 7.5)*max(0,(u-.15))**1.5; e_=transporter(vx,-.1,0)
if k.get("voll"): ladung(e_,t*9)
m=(kr(o+.38,-2.2,pi-.3,1,hrot=(0,0,.5*p))); z_=az(o-.42,-2.1,pi+.2,1); tuch(z_,sin(t*7))
if k.get("alt"): alter(m,"K")
[lathe(None,[(.02,-.06),(.08+.12*((t*2+i_*.2)%1),0),(.02,.08)],mat("staub"),n=6,loc=(vx+1.7+.9*((t*2+i_*.2)%1)+.1*i_,-.3,.15+.5*((t*2+i_*.2)%1))) for i_ in range(9)]
if k.get("voll"): brille(None,min(o+.9,vx+1.2+.6*u),-1.0,.25+abs(.9*cos(u*5))*max(0,1-u*.6),1.2,t*6)
C((o+.0,-5.9+.3*p,1.95),(o-.05,-.2,1.25),55)
""",
sr="""
vx=o+1.05+6.0*(1-ez(u/.85))**2; rz_=.62*ez((u-.25)/.6); e_=transporter(vx,.35,rz_); e_.rotation_euler=(.03*max(0,1-abs(u-.8)*4),.06*max(0,1-abs(u-.8)*4),rz_); ladung(e_,t*9)
m=kr(o-1.0,-1.55,-.5+.0,2,hrot=(0,0,-.3)); 
if k.get("alt"): alter(m,"K"); z_=az(o-1.55,-.9,-.6,1); alter(z_,"Z")
[lathe(None,[(.02,-.06),(.08+.10*((t*2+i_*.2)%1),0),(.02,.08)],mat("staub"),n=6,loc=(vx+1.7+.7*((t*2+i_*.2)%1),-.3,.15+.4*((t*2+i_*.2)%1))) for i_ in range(6)]
C((o-.05+(sh(.02) if .7<u<1 else 0),-6.7+.4*p,1.95),(o+.12,-.2,1.38),55)
""",
ende="""
m=kr(o-.48,-1.9,.12,4,hrot=(.12,0,.1),jaw=j("K")); z_=Z_(o+.42,-1.8,-.1); alter(m,"K"); alter(z_,"Z"); brille(None,o+.05,-2.5,.06,1.2,pi/2,.3); vogel(o-1.2+2*p,4.5,4.0,1.1,1)
[box(None,(o-2+((t*.5+i_*.5)%1)*4,-1.4+.2*i_,.2+.2*abs(sin(t*3+i_))),(.10,.07,.006),mat("orange"),(t*3+i_,t*2,0)) for i_ in range(5)]
C((o+.0,-5.1+.25*p,1.75),(o,-1.5,1.42),52)
""",
# --- Kabine mit Marek am Steuer ---
mk="""
rz_=.006*sin(t*55) if k.get("motor",1) else 0
m=M_(o+.50,-.06,-.12,hz=-.12+(.0 if not k.get("starr") else .10)); [limb(m[1],(q*.20,-.27,.16),(q*.15+.05,-.34,.22),.04,.035,mat("handM")) for q in(-1,1)] if 0 else None
if k.get("bart"): haarig(m[2],k.get("bartm","bartb"),k["bart"])
if k.get("voll"): palme(None,o-.10,.18,.75,1.05,t*7); flamingo(None,o-.66,-.02,.85,1.2); brille(None,o-.38,-.62,1.30,.9,0,.2); zwerg(None,o-.86,-.45,1.06,1.0); grill(None,o+.02,.50,.95,.9)
else: box(None,(o-.62,.0,1.15),(.42,.30,.30),mat("karton"),(0,0,.15)); zwerg(None,o-.62,-.05,1.30,.7)
if k.get("duebel"): limb(m[1],(-.30,-.42,.50),(-.30,-.44,.74),.045,.034,mat("red",1,.5)); [lathe(m[1],[(.052,-.008),(.052,.008)],mat("red",1,.4),n=6,loc=(-.30,-.425-.004*i_,.55+.05*i_)) for i_ in range(3)]
C((o+.10+rz_,-2.75+(.15+.25*k.get("zoom",0))*p,1.60+rz_),(o+.22,0,1.46),50)
""",
# --- Baumarkt ---
bm="""
zt=k.get("zelt"); m=M_(o-(.30 if zt else .04),-.55,.08,hz=.05); wagen(o+.56,-.35,.3) if not zt else wagen(o-1.1,1.6,.2); 
if k.get("bart"): haarig(m[2],k.get("bartm","bartb"),k["bart"])
if k.get("zelt"): zelt(o+.45,2.5,.1); al((o+.0,1.2,.6),7+3*sin(t*13),.2,(1,.5,.15),(o+.3,2.5,.6)); [lathe(None,[(.05,0),(.06,.08),(.004,.22+.08*abs(sin(t*9+i_)))],mat("flamme",1,.8),n=6,loc=(o-.10+.05*cos(i_*2),1.45+.05*sin(i_*2),.1)) for i_ in range(4)]
C((o+.14,-2.65+(.15+.2*k.get("zoom",0))*p,1.55),(o+.06,-.3,1.50),54)
""",
bt="""
xg=-1.2+1.9*ez(u/1.1); m=mk(o-.05,xg-.45,pi,0,hrot=(0,0,.5*sin(t*3))); e_=wagen(o-.05,xg+.45,pi)
if k.get("zelt"): zelt(o+.1,5.2,.1)
C((o+.25,-3.3+.2*p,2.25),(o+.0,3.0,1.30),58)
""",
bp="""
m=M_(o-.28,-.55,.30,hz=.30); verkaeufer(o+.42,4.2+.25*sin(t),.0); palme(None,o-.62,-.95,0,1.25,t*3); box(None,(o+.0,-1.2,.82),(1.4,.3,.05),mat("orange"))
C((o+.10,-2.55+.25*p,1.52),(o+.06,.2,1.48),52)
""",
bf="""
verkaeufer(o+.25-.1*u,2.6+5.0*u,u); [box(None,(o+.3+.25*sin(i_*2.1)*(1+u),2.4+.4*i_,.3+1.2*abs(sin(u*5+i_))*max(0,1-u)),(.16,.20,.006),mat("zeitung"),(t*5+i_,t*4,0)) for i_ in range(6)]; m=mk(o-.52,.3,pi-.3,1)
C((o+.08+sh(.012),-1.9+.9*p,1.6+sh(.012)),(o+.1,4.0,1.62),54)
""",
st1="""
trn=transporter(o+1.18,.75,-1.02,1.0)
k_=K_(o-.34,-2.15,.10,1,hz=.10); m_=M_(o-1.20,-1.0,.45,hz=.35); z_=Z_(o-.72,5.05,.1); z_[0].location.z=1.97
vogel(o-.9,5.2,4.2,1.1,1); vogel(o-.2,5.8,4.6,1.0,2); vogel(o+2.3,9.5,6.4,1.2,3)
huetchen(o+1.25,-2.95,.2,s=1.1); warnbake(o-1.55,-2.75,.3)
for i_ in range(6): p_=(t*.5+i_/6)%1; r_=.05+.16*p_; lathe(None,[(.4*r_,-.7*r_),(r_,0),(.4*r_,.7*r_)],mat("white"),n=6,loc=(o-4.0+.3*p_,8.0,7.3+1.5*p_))
C((o-.42,-6.1+.25*p,2.35),(o-.24,1.2,1.62),58)
""",
ka1="""
K_(o+.56,-.06,-.12,0,hz=-.16); M_(o-.56,-.06,.12,hz=.28); Z_(o+.0,.26,0,hz=.0)
e_=ding(None,(o+.02,-.82,1.16),-.3+.25*sin(t*6),1.25); lathe(e_,[(.02,-.05),(.055,-.01),(.05,.045),(.02,.07)],mat("oak"),.9,1.1,n=8); lathe(e_,[(.03,0),(.022,.06)],mat("oak"),n=6,loc=(0,-.03,-.015),rot=(pi/2,0,0)); box(e_,(0,-.095,-.005),(.022,.014,.018),mat("dark")); [box(e_,(q*.05,.0,.0),(.018,.045,.09),mat("leder"),(0,q*.2,0)) for q in(-1,1)]; [box(e_,(q*.022,-.052,.025),(.016,.012,.018),mat("dark")) for q in(-1,1)]
a_=.18*sin(t*3); limb(None,(o+.24,-.52,1.84),(o+.24+.16*sin(a_),-.52,1.84-.16),.004,.004,mat("dark")); lathe(None,[(.065,0),(.06,.03),(.035,.06),(.01,.065)],mat("gold"),n=8,loc=(o+.24+.16*sin(a_),-.52,1.63)); lathe(None,[(.075,-.004),(.075,.004)],mat("gold"),n=8,loc=(o+.24+.16*sin(a_),-.52,1.63))
C((o+.02,-3.25+.15*p,1.66),(o,0,1.44),54)
""",
in1="""
K_(o-.42,-.50,.12,1,hz=-.06); z_=Z_(o+1.22,3.75,-.3)
eimer(o+.50,-1.35,"blau","estr",.95,.72); box(None,(o+.45,-1.32,.69),(1.5,.34,.05),mat("oak",1),(0,0,.06),us=.5); flasche(o+.20,-1.38,.72); becher(o+.06,-1.30,.72,s=1.15); [limb(None,(o-1.02+q*.20,-1.38,0),(o-1.02+q*.16,-1.18,2.6),.026,.026,mat("oak")) for q in(-1,1)] if 0 else None
limb(None,(o+.48,-1.25,.96),(o+.58,-1.38,1.24),.016,.016,mat("oak")); box(None,(o+.60,-1.40,1.27),(.05,.05,.10),mat("red"))
for i_ in range(26): box(None,(o-1.4+.11*i_+.05*sin(t+i_),-.3+.13*(i_%9),.5+((i_*.37+t*.03)%1)*2.0),(.008,.008,.008),mat("white",1,.8))
C((o+.14,-2.75+.2*p,1.50),(o-.06,-.3,1.40),56)
""",
in2="""
K_(o-.58,.15,.25,1,hz=-.1); M_(o+.20,.42,-.25,hz=.1); z_=Z_(o+1.22,3.9,-.3)
for q in(-1,1): limb(None,(o+.86+q*.19,-1.35,0),(o+.86+q*.16,-.95,2.6),.03,.03,mat("oak"))
for i_ in range(7): box(None,(o+.86,-1.32+.055*i_,.22+.33*i_),(.36,.05,.05),mat("oak"))
eimer(o-.62,-1.6,"blau","estr",1.1); limb(None,(o-.66,-1.55,.2),(o-.50,-1.7,.74),.016,.016,mat("oak"))
C((o+.14,-4.0+.25*p,1.75),(o+.06,1.0,1.28),54)
""")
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
        if k.get("hammer"): h0=Vector((.33,-.44,.50)) if g==1 else Vector((.27,-.30,.10)); h1=h0+Vector((-.02,-.05,.30)); limb(m[1],h0,h1,.016,.018,mat("oak")); box(m[1],h1,(.17,.06,.065),mat("chrom"))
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
        return m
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
    # ---------- Haben wir immer so gemacht ----------
    global HELM,COS
    ep=k.get("ep","heute"); o=20*EP.index(ep); COS=ep; HELM=dict(stein="stein",henge="steind",aegypt="gold",pisa="samt",mond="white",zukunft="chrom").get(ep,"helm")
    warm={"stein":(1,.78,.55),"aegypt":(1,.90,.70),"pisa":(1,.92,.78),"mauer":(1,.88,.78),"zukunft":(1,.80,.92),"henge":(.94,.97,1),"neujahr":(1,.84,.62)}.get(ep,(1,.94,.85))
    dk=k.get("dunkel",0) or (k.get("boom") is not None and u>k["boom"])
    if ep=="strasse":
        for loc_,to_,e_,c_ in(((o-6,-7,8),(o,2,1),1050,(1,.90,.76)),((o+6,-5,7),(o+1,4,2),380,(.76,.86,1)),((o-1,2.5,9),(o+1,6,2),650,(1,.95,.88))): al(loc_,e_,3.,c_,to_)
    elif ep=="kabine":
        al((o-1.1,-3.0,3.0),62,1.4,(1,.95,.88),(o,.1,1.4)); al((o+1.4,-2.6,2.2),36,1.2,(.82,.90,1),(o,.1,1.3)); al((o,-3,7),420,3,(1,.95,.9),(o,6,2)); al((o,-.6,1.9),5,.5,(1,.95,.85),(o,.3,1.4))
    elif ep=="baumarkt":
        al((o-.9,-2.8,3.0),105,1.4,(1,.97,.90),(o,.2,1.3)); al((o+1.2,-2.0,2.4),40,1.0,(.82,.90,1),(o,.2,1.2)); [al((o,1.2+3.6*i_,3.6),95,1.2,(.95,.98,1),(o,1.4+3.6*i_,0)) for i_ in range(4)]
    elif ep=="halle":
        al((o-1.3,-4.2,3.3),185,1.6,(1,.97,.90),(o,.3,1.1)); al((o+1.9,-3.4,2.8),75,1.2,(.80,.89,1),(o+.1,.4,1.1)); al((o+.3,2.6,3.6),190,2.2,(.95,.98,1),(o+.3,4.2,.5)); al((o-2.5,8,7),900,3,(1,.95,.88),(o-2.5,11,1))
    elif ep=="innen":
        al((o-.9,-2.8,2.7),150,1.2,(1,.90,.74),(o,.4,1.2)); al((o+1.5,-2.0,2.4),62,1.0,(.72,.84,1),(o,.4,1.2)); al((o-1.05,3.6,2.3),110,.9,(.86,.93,1),(o-.5,1.2,.4)); al((o+1.9,4.2,1.6),85,.5,(1,.88,.6),(o+1.0,5.6,1.2)); al((o+.55,1.3,2.2),34,.3,(1,.82,.5),(o+.3,2.4,1.0)); al((o-2,6,7),900,3,(1,.95,.9),(o-2,10,2))
    elif ep=="neujahr":
        al((o-1.6,-3.2,3.4),190,1.6,(1,.95,.88),(o,.6,1.0)); al((o+1.55,-2.4,2.6),80,1.2,(.85,.92,1),(o,.3,1.2)); al((o-.6,1.2,3.8),110,1.6,(1,.93,.84),(o,2.6,.9))
        v_=u-k["boom"] if k.get("boom") is not None else -1; KX,KY,KZ=o+.32,1.50,.36
        if v_>0:
            q=max(0,.06-.06*v_); C=lambda P,Z,f:cam((P[0]+sh(q),P[1],P[2]+sh(q)),(Z[0]+sh(q*.6),Z[1],Z[2]+sh(q*.6)),f)
            if v_<.25: rr=.2+2.6*v_; [lathe(None,[(rr*.3,-rr*.8),(rr*(1.1-.2*i_),0),(rr*.3,rr*.8)],mat(["gold","orange","white"][i_],1,1.1),n=7,loc=(KX+.06*i_,KY-.1-.1*i_,.75)) for i_ in range(3)]
        vo_=k.get("voll",.3); weg=v_>0 or k.get("weg")
        if s!="kg" or 1:
            if weg: lathe(None,[(.17,0),(.19,.05),(.15,.09),(.18,.13)],mat("glasb"),n=9,loc=(KX,KY,KZ))
            else:
                wa=.02*sin(t*40)*k.get("wackel",0); e_=empty(None,(KX,KY,KZ)); e_.rotation_euler=(0,wa,0); h_=.05+.44*vo_
                lathe(e_,[(.19,0),(.205,.03),(.205,h_)],mat("muenzen",(3,2)),n=12); lathe(e_,[(.01,h_+.03),(.205,h_)][::-1],mat("muenzen",(3,1)),n=12)
                if vo_<.95: lathe(e_,[(.207,h_),(.207,.50),(.16,.56)],mat("glasb"),n=12)
                lathe(e_,[(.17,.55),(.175,.60)],mat("gold"),n=12); box(e_,(0,-.212,.27),(.34,.014,.19),mat("s_kasse",1,.35))
        if k.get("muenze") is not None:   # Muenzen fallen in die Kasse
            for i_ in range(k["muenze"]):
                f_=(u-.10-.13*i_)/.38
                if 0<f_<1: e_=empty(None,(KX-.45*(1-f_)*(1 if i_%2 else -1),KY-.3*(1-f_),KZ+.62+1.5*(1-f_)*f_*1.6+.5*(1-f_))); e_.rotation_euler=(t*17+i_,t*9,0); lathe(e_,[(.07,-.01),(.07,.01)],mat("gold",1,.5),n=10)
        if v_>0 or k.get("regen"):   # Geldregen
            for i_ in range(46):
                if v_>0: an=i_*.61; vv=1.0+1.3*((i_*37)%10)/10; X_=KX+vv*v_*cos(an)*.9; Y_=KY-1.1*v_*(.3+.7*((i_*13)%7)/7); Z_0=.8+vv*v_*(1.6+.9*sin(an))-2.6*v_*v_
                else: X_=o-1.9+.083*i_+.05*sin(t*3+i_); Y_=-.1+.28*(i_%7); Z_0=3.3-((t*.75+i_*.37)%1)*3.3
                e_=empty(None,(X_,Y_,max(.02,Z_0))); e_.rotation_euler=(t*9+i_,t*7+i_*2,0); (lathe(e_,[(.045,-.007),(.045,.007)],mat("gold" if i_%4 else "chrom",1,.4),n=8) if i_%5 else box(e_,(0,0,0),(.16,.004,.08),mat("gruen",1,.3)))
        for i_ in range(16): box(None,(o-2+.27*i_+.08*sin(t*1.5+i_),.2+.35*(i_%8),3.4-((t*.16+i_*.37)%1)*3.3),(.03,.03,.03),mat("white",1,.6))   # Schnee
        if s in("kg","mg","zg","fg") and wh:   # Atemwolken
            fx_={"kg":-.36,"mg":.02,"zg":.43,"fg":.43}[s]
            for i_ in range(2): p_=(t*1.3+i_*.5)%1; r_=.02+.045*p_; lathe(None,[(.4*r_,-.7*r_),(r_,0),(.4*r_,.7*r_)],mat("white"),n=6,loc=(o+fx_+.16+.16*p_,-.80-.10*p_,1.50+.10*p_))
        if k.get("rot"): fx_={"kg":-.36,"mg":.04}.get(s,0); al((o+fx_,-1.35,1.62),(26 if s=="mg" else 10)*min(1,.2+u*1.1)*k["rot"],.35,(1,.02,.02),(o+fx_,-.4,1.56)); q=.016*min(1,.3+u)*k["rot"]; C=lambda P,Z,f:cam((P[0]+sh(q),P[1],P[2]+sh(q)),(Z[0]+sh(q*.6),Z[1],Z[2]+sh(q*.6)),f)
    else:
        al((o-1.6,-3.2,3.4),205 if ep!="mond" else 165,1.6 if ep!="mond" else .5,warm,(o,.6,1.0)); al((o+1.55,-2.4,2.6),85,1.2,(.85,.93,1),(o,.3,1.2)); al((o,1.0,4.6),120,2.,warm,(o,3.2,.8))
    def vogel(x,y,z,s=1,ph=0,m_="dark"):
        fl=.10*sin(t*11+ph)*s; [limb(None,(x,y,z),(x+q_*.15*s,y,z+.05*s+fl),.016*s,.006*s,mat(m_)) for q_ in(-1,1)]; limb(None,(x-.05*s,y,z),(x+.06*s,y,z),.02*s,.012*s,mat(m_))
    def fahne(x,y,z,m_,w_=.62,h_=.40,still=0):
        for i_ in range(6): a_=.05*sin(t*5-i_*.9)*(i_/5) if not still else .02*sin(i_*1.4); box(None,(x+w_*(i_+.5)/6,y+a_,z),(w_/6+.008,.012,h_),fmat(m_,i_))
    def fmat(m_,i_): return mat(m_,(1,1)) if m_!="s_krause" else mat("gold")
    if ep in("heute","henge","mauer","pisa"): [vogel(o-2.4+((t*.55+i_*1.7)%5),4.6,3.0+.25*i_+.08*sin(t*2+i_),1.1,i_*2) for i_ in range(3)]
    if ep=="stein":
        for i_ in range(3): vogel(o-2.6+((t*.5+i_*1.9)%5.2),4.9,2.75+.3*i_,2.4,i_*2,"b_stein" if 0 else "leder")
        for i_ in range(7):   # Lagerfeuer
            h_=.16+.13*abs(sin(t*9+i_*1.9)); x_=o-.98+.07*cos(i_*.9); y_=.62+.05*sin(i_*.9); lathe(None,[(.045,0),(.055,h_*.3),(.03,h_*.7),(.004,h_)],mat("gold" if i_%2 else "flamme",1,.55 if i_%2 else .7),n=6,loc=(x_,y_,.10))
        for i_ in range(4): p_=((t*.5+i_*.25)%1); r_=.05+.09*p_; lathe(None,[(r_*.4,-r_*.7),(r_,0),(r_*.4,r_*.7)],mat("staub"),n=7,loc=(o-.98+.12*sin(p_*4+i_),.68,.5+1.2*p_))
        al((o-.98,.35,.45),5+1.5*sin(t*13),.2,(1,.5,.15),(o-.4,-.3,1))
    if ep=="mauer": fahne(o+.36,2.0,2.1,"red")
    if ep=="mond":
        limb(None,(o+1.05,2.2,0),(o+1.05,2.2,1.95),.018,.018,mat("steel")); box(None,(o+1.42,2.2,1.70),(.72,.012,.46),mat("s_krause"),(0,.02*sin(t*2),0))
        lathe(None,[(.01,-.05),(.09,0),(.01,.05)],mat("gold",1,2.5 if sin(t*6)>0 else .2),n=8,loc=(o-1.25,3.2,2.05))
    if ep=="zukunft":
        for i_ in range(2): x_=o-2.6+((t*.9+i_*2.6)%5.2); z_=2.75+.45*i_+.05*sin(t*3+i_); lathe(None,[(.05,-.04),(.26,0),(.12,.05)],mat("chrom"),n=12,loc=(x_,4.6,z_)); lathe(None,[(.12,.03),(.09,.10),(.02,.13)],mat("blau",1,1.2),n=10,loc=(x_,4.6,z_)); lathe(None,[(.10,-.06),(.02,-.09)],mat("gold",1,3),n=8,loc=(x_,4.6,z_))
        ro=empty(None,(o-1.45,.55,0),.4+.3*sin(t*.8)); lathe(ro,[(.13,.05),(.17,.12),(.17,.42),(.13,.48)],mat("chrom"),n=12); lathe(ro,[(.12,.50),(.13,.60),(.07,.68)],mat("white"),n=12); [box(ro,(q_*.05,-.12,.59),(.035,.02,.035),mat("blau",1,3)) for q_ in(-1,1)]; [lathe(ro,[(.05,-.03),(.05,.03)],mat("dark"),n=8,loc=(q_*.13,0,.05),rot=(0,pi/2,0)) for q_ in(-1,1)]; limb(ro,(.17,-.02,.30),(.30,-.12,.42),.015,.015,mat("steel")); limb(ro,(.30,-.12,.42),(.30,-.12,.72),.012,.012,mat("oak"))
    if ep=="pisa": [vogel(o+x_,3.0+.2*i_,.10+.03*abs(sin(t*4+i_)),.8,i_,"grey") for i_,x_ in enumerate((-.5,-.2,.45))]
    hp=.10*abs(sin(t*2.4)) if ep=="mond" else 0   # Mondhuepfen
    def glasK(x,y,**kw):   # Krauses Kopf im Glas
        e_=empty(None,(x,y,0),kw.get("rz",0)); lathe(e_,[(.30,0),(.30,.06),(.20,.12),(.18,.90),(.27,.98),(.27,1.10)],mat("chrom",1),n=14); [box(e_,(-.09+.06*i_,-.265,1.04),(.03,.02,.03),mat(["red","gold","gruen","blau"][i_],1,3 if sin(t*7+i_*1.6)>0 else .3)) for i_ in range(4)]; box(e_,(0,-.19,.62),(.24,.03,.16),mat("s_krause"))
        h=head(e_,"krause",hw=.25,loc=(0,-.02,1.40+.012*sin(t*2.2)),rot=kw.get("hrot",(0,0,0)),blink=kw.get("blink",0),jaw=kw.get("jaw",0),anger=kw.get("anger",0))
        T_=h["top"]; R_=h["w"]*1.13; hl=empty(h,(0,.085,T_*.52)); lathe(hl,[(R_*1.02,0),(R_,.05),(R_*.88,.10),(R_*.6,.145),(R_*.2,.165)],mat("helm"),1,1.12,n=12); lathe(hl,[(R_*1.10,-.008),(R_*1.10,.008)],mat("helm"),1,1.18,n=12)
        lathe(e_,[(.245,1.10),(.255,1.2),(.255,1.66),(.20,1.80),(.06,1.86)],glas(),n=18); lathe(e_,[(.26,1.10),(.265,1.13)],mat("gold"),n=16)
        for i_ in range(6): p_=(t*.45+i_/6)%1; q_=.012+.006*(i_%2); lathe(e_,[(q_*.3,-q_),(q_,0),(q_*.3,q_)],mat("white",1,.6),n=6,loc=(.20*cos(i_*2.3),-.12+.05*sin(i_),1.14+.5*p_))
    def K_(x,y,rz,yell=0,hz=0):
        kw=dict(hrot=(.05-.10*e*yell+.05*tk,.04*tk,hz+(.12*sin(u*9) if k.get("nein") else 0)),jaw=j("K",.034 if yell else .026),anger=1. if yell else k.get("an",.3),blink=bl*(not yell))
        if ep=="zukunft": return glasK(x,y,rz=rz*.6,**kw)
        return kr(x,y,rz,1 if yell else k.get("gk",4),**kw)
    def Z_(x,y,rz,hz=0): return az(x,y,rz,k.get("gz",0),hrot=(.04+.05*tk,.05*sin(t*5),hz+.06*sin(t*1.9)),jaw=j("Z",.024),blink=1 if (i%19) in(4,5) else 0)
    def M_(x,y,rz,hz=0):
        m=M0(x,y,rz,hz)
        if k.get("kabel"):
            for i_,m_ in enumerate(["red","blau","gold","gruen","white"]):
                for q_ in(-1,1): p0=Vector((q_*.215,-.30,.19)); p1=p0+Vector((q_*(.02+.035*i_),-.05,.10-.03*abs(i_-2))); p2=p1+Vector((q_*.05,-.02,-.18-.05*i_)); limb(m[1],p0,p1,.013,.013,mat(m_,1,.2)); limb(m[1],p1,p2,.013,.013,mat(m_,1,.2)); lathe(m[1],[(.004,-.014),(.011,0),(.004,.014)],mat("gold",1,1),n=6,loc=p1)
        if k.get("daumen"):   # Hammer rechts, dicker roter Daumen links
            h0=Vector((-.22,-.30,.14)); h1=h0+Vector((.02,-.06,.32)); limb(m[1],h0,h1,.016,.018,mat("oak")); box(m[1],h1,(.18,.065,.07),mat("chrom"))
            d_=.050+.008*sin(t*16); lathe(m[1],[(.02,-.06),(d_,0),(d_*.95,.06),(.012,.11)],mat("red",1,.5),n=9,loc=(.20,-.34,.26))
        if k.get("rohr"): P_=[Vector(x_) for x_ in((-.44,-.34,.10),(-.22,-.34,.17),(-.05,-.35,.40),(.06,-.35,.40),(.22,-.34,.17),(.44,-.34,.10))]; [limb(m[1],P_[i_],P_[i_+1],.032,.032,mat("chrom")) for i_ in range(5)]; [lathe(m[1],[(.033,-.02),(.033,.02)],mat("orange"),n=8,loc=q_) for q_ in P_[1:5]]
        return m
    def M0(x,y,rz,hz=0): return mk(x,y,rz,k.get("g",0),hrot=(.03+.06*tk,.05*tk,hz+(.14*sin(u*7) if k.get("nein") else .08*n1)),jaw=j("M",.030),blink=bl*(not k.get("rot")),anger=min(1,.3+u)*k.get("rot",0))
    def F_(x,y,rz,hz=0): return lady(x,y,rz,k.get("gf",0),hrot=(-.03+.05*tk,.04*sin(t*3),hz+.05*sin(t*2)),jaw=j("F",.024),blink=bl)
    def P_(x,y,rz,hz=0):
        g=k.get("gp",0); z=.03*tk; arm=[((-.27,-.12,.22),(-.13,-.32,.24),{"dir":(.5,-.6,.4)}),((.28,-.10,.22),(.17,-.33,.33+z),{"dir":(-.4,-.5,.5)})]
        if g==1: arm=[((-.33,-.04,.20),(-.35,-.14,-.04),{}),((.34,-.22,.38+z),(.30,-.50,.47+z*2),{"point":1,"dir":(.02,-1,.12)})]
        if g==2: arm[0]=((-.34,-.22,.38+z),(-.30,-.50,.44+z*2),{"point":1,"dir":(-.02,-1,.08)})
        if g==3: arm=[((-.37,-.06,.46),(-.20,-.10,.82+z),{"dir":(.5,0,.8)}),((.37,-.06,.46),(.20,-.10,.82-z),{"dir":(-.5,0,.8)})]
        m=man("pruefer",(x,y),rz,arm,bob=.005*n1,hrot=(.03+.05*tk,.04*tk,hz+(.10*sin(u*8) if k.get("nein") else 0)),jaw=j("P",.032 if k.get("yell") else .026),anger=1. if k.get("yell") else .45,blink=bl*(not k.get("yell")))
        if g==1: box(m[1],(-.37,-.17,-.16),(.02,.24,.31),mat("oak"),(0,0,-.5)); box(m[1],(-.36,-.185,-.16),(.02,.20,.27),mat("d_block",1,.2),(0,0,-.5))
        if g==0: box(m[1],(-.05,-.40,.30),(.24,.018,.31),mat("oak"),(-.55,0,.1)); box(m[1],(-.05,-.425,.305),(.21,.006,.27),mat("d_block",1,.2),(-.55,0,.1)); box(m[1],(-.05,-.33,.43),(.09,.03,.03),mat("chrom"),(-.55,0,.1))
        if g==0: limb(m[1],(.15,-.37,.32),(.10,-.42,.42),.009,.009,mat("red"))
        return m
    WER=dict(K=K_,Z=Z_,M=M_,F=F_,P=P_)
    if s=="if": s="if_"
    if s in EINST: exec(EINST[s],{**globals(),**locals()})
    elif s=="weit":
        w_=k["wer"]; xs={1:(0,),2:(-.52,.52),3:(-.72,.02,.74)}[len(w_)]
        for c_,x_ in zip(w_,xs): m=WER[c_](o+x_,-.30-(.12 if x_ else -.15),-x_*.75,hz=-x_*.45)
        C((o+.10*sin(t*.5),-4.75+.22*p,1.55),(o,.4,1.42),47)
    elif s=="zl":   # Azubi liegt im Estrich
        f_=ez(u/.35) if k.get("rutsch") else 1; m=Z_(o+1.30-.1*(1-f_)*4,-.10,0,hz=.0); m[0].rotation_euler=(0,-1.45*f_,0); m[0].location.z=.13*f_
        for i_ in range(9): lathe(None,[(.17,0),(.12,.05),(.03,.07)],mat("estr"),n=7,loc=(o+.95-.2*i_,-.34+.10*(i_%3),0))
        if f_<1 or u<.8: [box(None,(o+.4-.9*sin(i_*1.3)*min(1,u*1.6),-.25,.1+1.6*u*(1-u*1.2)*(.4+.1*(i_%6))),(.06,.05,.05),mat("estr")) for i_ in range(12) if u<.8]
        C((o+.10,-3.35+.2*p,1.0),(o+.08,-.05,.58),46)
    elif s=="zs":   # Azubi steckt fest
        m=Z_(o+.02,-.45,-.03,hz=.03); m[0].location.z=-.40; m[0].rotation_euler=(0,.06*sin(t*7),-.03); lathe(None,[(.52,0),(.44,.045),(.34,.06),(.05,.06)],mat("estr"),n=8,loc=(o+.02,-.42,0)); C((o+.12,-2.55+.2*p,1.15),(o+.02,-.4,.78),46)
    elif s=="kasse": C((o+.20,-.25+.1*p,1.02),(o+.32,1.5,.70),40)
    elif s=="fuss":   # Ziegel faellt auf Mareks Fuss
        M_(o,-.40,.05); f_=min(1,u/.22); hop=max(0,.10*sin((u-.22)*14)*exp(-(u-.22)*3)) if u>.22 else 0
        box(None,(o+.13+.25*max(0,u-.22)*(u<.6) ,-.62,.17+1.3*(1-f_*f_)+hop),(.27,.14,.12),mat("ziegel",1),(0,.25*(1-f_),.2),us=.5)
        if u>.22: [box(None,(o+.13+cos(i_*.9)*(u-.2)*.9,-.68,.16+sin(i_*.9)*(u-.2)*.7),(.04,.02,.04),mat("gold",1,2)) for i_ in range(8) if u<.6]
        C((o+.35+sh(.02 if .22<u<.5 else 0),-1.95,.62+sh(.02 if .22<u<.5 else 0)),(o+.08,-.5,.34),46)
    elif s=="tot": C((o+.55-.5*p,-4.6+.35*p,2.1),(o,2.2,1.65),50)   # Umgebung
    elif s=="kg": y=1 if k.get("yell") else 0; K_(o-.40,-.55,.10,y,hz=-.08); C((o-.12,-2.15+(.12+.2*y)*p,1.32),(o-.36,-.5,1.50),46)
    elif s=="mg": M_(o,-.40,.05); C((o+.18,-2.05+(.12+.22*(k.get("zoom") or 0))*p,1.32),(o+.05,-.3,1.50),46)
    elif s=="zg": Z_(o+.45,-.45,-.08,hz=.04); C((o+.25,-2.0+(.10+.2*(k.get("zoom") or 0))*p,1.32),(o+.42,-.4,1.46),46)
    elif s=="fg": F_(o+.45,-.45,-.10); C((o+.25,-1.95+(.10+.2*(k.get("zoom") or 0))*p,1.24),(o+.42,-.4,1.33),44)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def render(t,path):
    frame(t); q=os.path.abspath(path); SC.render.filepath=q; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(q); im.colorspace_settings.name="Non-Color"; w_,h_=im.size; x=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,-1); b_=np.tile(BAY,(h_//4+1,w_//4+1))[:h_,:w_,None]; L_=26
    c_=x[...,:3]; g_=c_.mean(-1,keepdims=True); c_=np.clip(g_+(c_-g_)*1.12,0,1); x[...,:3]=np.clip(np.round(c_*L_+b_*.8)/L_,0,1); im.pixels=x.ravel(); im.filepath_raw=q; im.file_format="PNG"; im.save(); bpy.data.images.remove(im)
if MODE=="still":
    for x in ARG: q=time.time(); render(float(x),f"{OUT}/s{float(x):05.2f}.png"); print("ZEIT",x,round(time.time()-q,1),flush=True)
else:
    i0,n=int(ARG[0]),int(ARG[1])
    for i in range(i0,int(TJ["dur"]*FPS),n):
        p=f"{OUT}/f{i:04d}.png"
        if not os.path.exists(p): render(i/FPS,p+".tmp.png"); os.replace(p+".tmp.png",p)
    print("FERTIG",flush=True)
