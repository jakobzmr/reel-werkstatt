# Konsolenspiel-Look: game.py out.png shot
import bpy,bmesh,sys,json,os,time,random
from mathutils import Vector,Matrix
from math import sin,cos,pi,radians,hypot,atan2
import numpy as np
W,H,SPP=int(os.environ.get("W",720)),int(os.environ.get("H",1280)),int(os.environ.get("SPP",16)); D=os.path.dirname(os.path.abspath(__file__))+"/"
bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene; COL=SC.collection
_M={}
def mat(tex,rep=1,emit=0,path=None):
    k=(tex,rep,emit)
    if k in _M: return _M[k]
    m=bpy.data.materials.new(tex); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; p=N["Principled BSDF"]; p.inputs["Roughness"].default_value=1; p.inputs["Specular IOR Level"].default_value=0
    i=N.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(path or D+"t/"+tex+".png",check_existing=True); i.interpolation="Closest"; u=N.new("ShaderNodeUVMap"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(rep,rep,1) if not isinstance(rep,tuple) else (*rep,1); L.new(u.outputs[0],mp.inputs[0]); L.new(mp.outputs[0],i.inputs[0]); L.new(i.outputs[0],p.inputs["Base Color"])
    if emit: L.new(i.outputs[0],p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=emit
    _M[k]=m; return m
def obj(me,par,m,loc=(0,0,0),rot=(0,0,0),smooth=True):
    o=bpy.data.objects.new("o",me); COL.objects.link(o); o.parent=par; o.location=loc; o.rotation_euler=rot; me.materials.append(m); [setattr(p,"use_smooth",smooth) for p in me.polygons]; return o
def empty(par=None,loc=(0,0,0),rz=0): o=bpy.data.objects.new("e",None); COL.objects.link(o); o.parent=par; o.location=loc; o.rotation_euler[2]=rz; return o
def lathe(par,prof,m,sx=1,sy=1,n=10,loc=(0,0,0),rot=(0,0,0),smooth=True,cap=True):
    v=[];f=[];uv=[]; z0,z1=prof[0][1],prof[-1][1]; 
    for r,z in prof:
        for i in range(n+1): a=pi/2+2*pi*i/n; v.append((r*cos(a)*sx,r*sin(a)*sy,z)); uv.append((i/n,(z-z0)/((z1-z0) or 1)))
    for j in range(len(prof)-1):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    if cap: f.append(tuple(range(n))[::-1]); f.append(tuple((len(prof)-1)*(n+1)+i for i in range(n)))
    me=bpy.data.meshes.new("l"); me.from_pydata(v,[],f); u=me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
    return obj(me,par,m,loc,rot,smooth)
def box(par,loc,sz,m,rot=(0,0,0),us=None):
    x,y,z=[k/2 for k in sz]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; me=bpy.data.meshes.new("b"); me.from_pydata(v,[],f); u=me.uv_layers.new()
    for p in me.polygons:
        ax=max(range(3),key=lambda i:abs(p.normal[i])); a,b=[(1,2),(0,2),(0,1)][ax]; s=(x,y,z)
        for li in p.loop_indices: c=me.vertices[me.loops[li].vertex_index].co; u.data[li].uv=((c[a]+s[a])/us,(c[b]+s[b])/us) if us else ((c[a]/s[a]+1)/2,(c[b]/s[b]+1)/2)
    return obj(me,par,m,loc,rot,False)
def limb(par,a,b,r0,r1,m,n=8):
    a,b=Vector(a),Vector(b); d=b-a; o=lathe(par,[(r0*.8,0),(r0,.05*d.length),((r0+r1)/2*1.03,.5*d.length),(r1,d.length)],m,n=n); o.rotation_mode="QUATERNION"; o.rotation_quaternion=d.to_track_quat("Z","Y"); o.location=a; return o
# ---------- Kopf aus Foto ----------
OV=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
EYE=[([246,161,160,159,158,157,173],[7,163,144,145,153,154,155],33,133),([466,388,387,386,385,384,398],[249,390,373,374,380,381,382],263,362)]
LU=[191,80,81,82,13,312,311,310,415]; LD=[95,88,178,87,14,317,402,318,324]; OUTD=[146,91,181,84,17,314,405,321,375]; MIDD=[77,90,180,85,16,315,404,320,307,96,89,179,86,15,316,403,319,325]
def head(par,name,hw=.205,loc=(0,0,0),rot=(0,0,0),blink=0,jaw=0,crown=1.0,anger=0):
    J=json.load(open(D+name+".json")); im=bpy.data.images.load(D+name+".png",check_existing=True); iw,ih=im.size; px=np.array(im.pixels[:]).reshape(ih,iw,-1)[::-1,:,:3]
    P=np.array(J["p"]); x=P[:,0]*iw; y=P[:,1]*ih; z=P[:,2]*iw; s=hw/(x[OV].max()-x[OV].min()); cx=(x[OV].max()+x[OV].min())/2; cy=(y[10]+y[152])/2; zc=z[OV].mean()
    V=[Vector(((a-cx)*s,(c-zc)*s,-(b-cy)*s)) for a,b,c in zip(x,y,z)]; UV=[(a/iw,1-b/ih) for a,b in zip(x,y)]
    bg=np.median(np.concatenate([px[:30,:30].reshape(-1,3),px[:30,-30:].reshape(-1,3)]),0); T=[]
    adj={}; [adj.setdefault(a,set()).add(b) or adj.setdefault(b,set()).add(a) for a,b in J["e"]]
    for a in adj:
        for b in adj[a]:
            if b>a: T+=[(a,b,c) for c in adj[a]&adj[b] if c>b]
    def ar(t): (a,b,c)=[V[i] for i in t]; return ((b.x-a.x)*(c.z-a.z)-(c.x-a.x)*(b.z-a.z))
    T=[t if ar(t)>0 else (t[0],t[2],t[1]) for t in T]
    LIN={78,308,*LU,*LD}; EY=[{a,b,*u,*d} for u,d,a,b in EYE]
    T=[t for t in T if not set(t)<=LIN and not any(set(t)<=e for e in EY)]
    for u,d,a,b in EYE:
        U=[a]+u+[b]; Lw=[a]+d+[b]
        for i in range(len(U)-1):
            for t in((U[i],Lw[i],Lw[i+1]),(U[i],Lw[i+1],U[i+1])):
                if len(set(t))==3: T.append(t if ar(t)>0 else (t[0],t[2],t[1]))
    # Augen zu, Kiefer auf
    Q=[v.copy() for v in V]
    for u,d,a,b in EYE:
        for i,k in zip(u,d): Q[i]=V[i].lerp(V[k],blink); Q[i].y-=.002*blink
    mz=(V[13].z+V[14].z)/2; ch=V[152].z; up=set(LU)|{78,308,61,291,13,0}|{185,40,39,37,267,269,270,409,184,74,73,72,11,302,303,304,408,183,42,41,38,12,268,271,272,407}
    for i,v in enumerate(V):
        if i in up: continue
        w=1 if i in LD or i in OUTD or i in MIDD else max(0,min(1,(mz-v.z)/(abs(mz-ch)*.45)))
        if w and v.y<.6*max(q.y for q in V): Q[i].z-=jaw*w; Q[i].y+=jaw*w*.25
    if anger:
        for c,q in((55,1),(285,1)):
            for i,v in enumerate(V):
                d=hypot(v.x-V[c].x,v.z-V[c].z)/(hw*.16)
                if d<1 and v.z>V[159].z+hw*.03: Q[i].z-=anger*hw*.055*(1-d); Q[i].x-=(1 if V[c].x>0 else -1)*anger*hw*.02*(1-d)
    # Schaedel: Umriss im Foto suchen
    n0=len(Q); rings=[[i for i in OV]]; dep=hw*1.0; sil=[]
    for i in OV:
        dx,dy=x[i]-cx,y[i]-cy; r=hypot(dx,dy); k=1.0
        if dy<r*.45:
            for q in np.arange(1.0,2.2,.01):
                X,Y=int(cx+dx*q),int(cy+dy*q)
                if not(0<=X<iw and 0<=Y<ih) or np.abs(px[Y,X]-bg).max()<.075: break
                k=q
        else: k=1.02
        sil.append(k)
    sil=[min(k,1.9) for k in sil]; sm=[(sil[i-1]+2*sil[i]+sil[(i+1)%36])/4 for i in range(36)]
    STEP=[(.55,.10,.55),(.93,.30,.9),(.98,.55,.9),(.90,.80,.78),(.62,1.0,.6),(.25,1.08,.35)]
    for g,dy,ug in STEP:
        R=[]
        for i,k,ks in zip(OV,sm,sil):
            o=Q[i]; lo=max(0,-o.z/(abs(V[152].z)+1e-6)); kk=1+(k-1)*g if g in(.55,) else k*g; kz=kk*(crown if o.z>0 else 1)
            v=Vector((o.x*kk,o.y+(dep*dy+.0)*(1-.25*lo)-(o.y-.0)*min(1,dy),o.z*kz*(1-.10*lo*(dy>.3)) + (.18*hw*lo*dy))); 
            R.append(len(Q)); Q.append(v); ks=min(k,ks); q=1+(ks-1)*.5 if g==.55 else 1+(ks-1)*.8 if ug>.85 else ks*ug; UV.append(((cx+(x[i]-cx)*q)/iw,1-(cy+(y[i]-cy)*min(q,1.0 if lo>.55 else 9))/ih))
        rings.append(R)
    yt=y[10]; bh=max(.12*(cy-yt),(sm[0]-1)*(cy-yt)); HB=lambda v:((cx+v.x/s*.55)/iw,1-(yt-bh*.45-max(-1,min(1,v.z/(hw*.75)))*bh*.38)/ih); nT=len(T)
    F=list(T)
    for A,B in zip(rings,rings[1:]):
        for i in range(36): j=(i+1)%36; F.append((A[i],B[i],B[j],A[j]))
    F.append(tuple(rings[-1]))
    me=bpy.data.meshes.new("head"); me.from_pydata(Q,[],F); u=me.uv_layers.new(); [setattr(u.data[li],"uv",HB(Q[me.loops[li].vertex_index]) if q.index>=nT+36*3 else UV[me.loops[li].vertex_index]) for q in me.polygons for li in q.loop_indices]
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=obj(me,par,mat("face_"+name,path=D+name+"_lo.png"),loc,rot); m=Q[13]
    if jaw>.002: box(o,(0,m.y+.030,mz-jaw*.45),(abs(V[308].x-V[78].x)*.80,.004,jaw*1.0+.006),mat("dark")); box(o,(0,m.y+.026,mz-.004),(abs(V[308].x-V[78].x)*.62,.004,.007),mat("teeth"))
    o["top"]=max(q.z for q in Q); o["w"]=max(abs(q.x) for q in Q); o["bot"]=V[152].z; return o
# ---------- Figuren ----------
def hand(par,p,d,m,point=False,side=1):
    e=empty(par,p); e.rotation_mode="QUATERNION"; e.rotation_quaternion=Vector(d).to_track_quat("Z","Y"); box(e,(0,0,.045),(.085,.04,.09),m)
    if point: box(e,(side*.028,0,.135),(.024,.026,.10),m); [box(e,(side*(.004-.024*i),-.022,.088),(.022,.045,.035),m) for i in range(3)]
    else: [box(e,(.030-.021*i,-.014,.105),(.019,.032,.055),m,(.45,0,0)) for i in range(4)]
    box(e,(side*.05,-.01,.05),(.024,.028,.065),m,(0,side*.5,0)); return e
def drill(par,loc,rot):
    e=empty(par,loc); e.rotation_euler=rot; t,d=mat("teal"),mat("dark"); lathe(e,[(.03,-.09),(.042,-.07),(.042,.06),(.03,.08)],t,n=8,rot=(0,pi/2,0)); box(e,(-.03,0,-.09),(.05,.042,.14),d,(0,.15,0)); box(e,(-.03,0,-.175),(.12,.075,.05),d); box(e,(-.03,0,-.155),(.122,.077,.014),mat("yel")); lathe(e,[(.026,.08),(.022,.12),(.012,.14)],d,n=8,rot=(0,pi/2,0)); lathe(e,[(.006,.14),(.005,.24)],mat("steel"),n=6,rot=(0,pi/2,0)); return e
def man(k,loc,rz,arms,hrot=(0,0,0),blink=0,jaw=0,lean=0,**kw):
    K=k=="krause"; r=empty(None,loc,rz); b=empty(r,(0,0,.86)); b.rotation_euler=(lean,0,0); w=.255 if K else .205; sl=mat("shirtK",2) if K else mat("grey",1); pt=mat("pantsK" if K else "denim",1.5); hm=mat("handK" if K else "handM")
    prof=[(w*.92,-.06),(w*1.12 if K else w*.98,.08),(w*1.14 if K else w*1.0,.20),(w*1.02,.36),(w*.98,.46),(w*.62,.55),(.085,.585)]; lathe(b,prof,mat("torsoK" if K else "torsoM"),1.05,.74 if K else .68,n=12)
    lathe(b,[(.082 if K else .072,.54),(.070 if K else .060,.67)],mat("neck_"+k,1),n=8)
    for q in(-1,1):
        hip=(q*w*.5,0,.86); kn=(q*w*.56,-.03,.46); an=(q*w*.56,0,.09); limb(r,hip,kn,.112 if K else .10,.082,pt); limb(r,(kn[0],kn[1],.49),an,.084,.072,pt); box(r,(an[0],-.055,.05),(.105,.27,.10),mat("boot")); box(r,(an[0],-.055,.012),(.112,.285,.024),mat("dark"))
        sh=(q*w*1.0,0,.47); el,ha,op=arms[0 if q<0 else 1]; limb(b,sh,el,.078 if K else .07,.058,sl); limb(b,el,ha,.060,.046,sl if K else hm); hd=Vector(ha)-Vector(el)
        if op.get("dir"): hd=Vector(op["dir"])
        hand(b,ha,hd,hm,op.get("point",False),-q)
    h=head(b,k,hw=.25 if K else .232,loc=(0,-.045,.775 if K else .765),rot=hrot,blink=blink,jaw=jaw,**kw)
    if K:
        t=h["top"]; R=h["w"]*1.13; hl=empty(h,(0,.085,t*.52)); lathe(hl,[(R*1.02,0),(R*1.0,.05),(R*.88,.10),(R*.6,.145),(R*.2,.165)],mat("helm"),1,1.12,n=12); lathe(hl,[(R*1.10,-.008),(R*1.10,.008)],mat("helm"),1,1.18,n=12); box(hl,(0,-R*1.22,-.002),(R*1.3,.09,.014),mat("helm"),(.12,0,0)); box(hl,(0,0,.158),(.045,R*1.35,.022),mat("helm"))
    return r,b,h
# ---------- Kueche ----------
def room():
    box(None,(0,0,-.05),(6,6,.1),mat("floor",1),us=1.6); box(None,(0,1.05,1.3),(6,.1,2.8),mat("wall",1),us=1.2); box(None,(0,.99,1.17),(6,.03,.56),mat("tiles",1),us=1.1); box(None,(1.95,0,1.3),(.1,6,2.8),mat("wall",1),us=1.2); box(None,(-1.95,0,1.3),(.1,6,2.8),mat("wall",1),us=1.2); box(None,(0,0,2.72),(6,6,.1),mat("ceil",1),us=1.0)
    for x in(-1.6,-1.05,.55,1.1,1.65): box(None,(x,.70,.45),(.54,.56,.80),mat("front")); 
    box(None,(-.25,.95,.45),(1.06,.05,.80),mat("ply")); box(None,(0,.68,.88),(4,.64,.05),mat("oak",1),us=.6); lathe(None,[(.028,0),(.028,.22)],mat("steel"),n=8,loc=(-.25,.7,.55)); limb(None,(-.25,.7,.56),(-.25,.95,.50),.028,.028,mat("steel"))
    lathe(None,[(.02,0),(.02,.26)],mat("steel"),n=8,loc=(-.25,.86,.90)); limb(None,(-.25,.86,1.15),(-.25,.68,1.17),.02,.018,mat("steel")); limb(None,(-.25,.68,1.17),(-.25,.67,1.08),.018,.018,mat("steel")); box(None,(-.25,.66,.908),(.56,.40,.012),mat("steel"))
    box(None,(-1.05,.985,1.86),(.95,.06,.80),mat("win",1,.55)); box(None,(.45,.86,1.86),(.5,.30,.62),mat("front")); box(None,(1.03,.86,1.80),(.5,.30,.62),mat("front"),(0,.10,0)); box(None,(1.6,.86,1.86),(.5,.30,.62),mat("ply"))
    lathe(None,[(.115,0),(.145,.26),(.15,.27)],mat("white"),n=10,loc=(-1.0,.12,0)); box(None,(1.15,.14,.11),(.42,.2,.18),mat("red")); box(None,(1.15,.14,.225),(.2,.03,.03),mat("dark")); box(None,(.75,.62,.935),(.55,.05,.06),mat("yel")); lathe(None,[(.035,0),(.035,.17),(.012,.19),(.012,.24)],mat("teal"),n=8,loc=(.42,.6,.905)); box(None,(1.2,.66,.97),(.22,.16,.13),mat("ply")); box(None,(-.95,.62,.915),(.32,.22,.02),mat("steel")); limb(None,(0,.1,2.7),(.02,.1,2.36),.006,.006,mat("dark")); lathe(None,[(.02,0),(.05,.05),(.05,.09),(.02,.13)],mat("white",1,6),n=8,loc=(.02,.1,2.24))
def cam(p,t,fov): c=bpy.data.cameras.new("c"); c.sensor_fit="VERTICAL"; c.angle=radians(fov); o=bpy.data.objects.new("c",c); COL.objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler(); SC.camera=o
def light():
    w=bpy.data.worlds.new("w"); SC.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.55
    for loc,e,sz,c in(((-1.2,-2.2,2.5),62,1.0,(1,.93,.82)),((1.5,-1.4,2.45),30,.8,(.85,.92,1))): l=bpy.data.lights.new("a","AREA"); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new("a",l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,.2,1.1))-Vector(loc)).to_track_quat("-Z","Y").to_euler()
def setup():
    SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.max_bounces=2; c.diffuse_bounces=2; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.image_settings.file_format="PNG"; SC.render.threads_mode="FIXED"; SC.render.threads=4
SHOT=sys.argv[2]; room(); light(); setup()
if SHOT=="wide":
    man("krause",(-.38,-.35,0),.5,[((-.36,-.10,.22),(-.27,-.27,.13),{}),((.38,-.20,.38),(.36,-.42,.56),{"point":1,"dir":(.05,-.15,1)})],hrot=(0,0,.15),jaw=.018,anger=1)
    m=man("marek",(.37,-.25,0),-.3,[((-.31,-.06,.22),(-.22,-.28,.22),{}),((.30,-.05,.20),(.22,-.24,.08),{})],hrot=(.10,.12,-.05),blink=.45); drill(m[1],(-.19,-.36,.26),(0,0,2.6)); cam((-.22,-3.0,1.05),(-.03,-.2,1.32),43)
if SHOT=="krause":
    man("krause",(0,-.35,0),.12,[((-.36,-.10,.22),(-.30,-.30,.10),{}),((.38,-.20,.36),(.31,-.38,.56),{"point":1,"dir":(-.05,-.1,1)})],hrot=(.05,0,-.1),jaw=.024,anger=1); cam((.28,-1.8,1.22),(.03,-.3,1.50),42)
if SHOT=="marek":
    m=man("marek",(0,-.35,0),-.15,[((-.31,-.06,.20),(-.10,-.27,.22),{}),((.30,-.05,.20),(.08,-.27,.20),{})],hrot=(.28,.22,.1),blink=1,jaw=.014,lean=.06); drill(m[1],(0,-.33,.33),(0,-.5,.2)); cam((-.25,-1.85,1.36),(0,-.3,1.47),40)
SC.render.filepath=os.path.abspath(sys.argv[1]); t=time.time(); bpy.ops.render.render(write_still=True); print("ZEIT",round(time.time()-t,1))
