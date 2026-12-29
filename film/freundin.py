# freundin.py OUT.png front|halb|nah|seite : Spielfigur der Freundin (Gesicht einer erfundenen Person, kein echtes Foto)
# Braucht GAME=Ordner mit game.py, freundin.png/.json/_lo.png und t/
import sys,os
G=os.environ["GAME"]; src=open(G+"/game.py").read().split("# ---------- Kueche")[0].replace("os.path.dirname(os.path.abspath(__file__))",repr(G)); exec(src)
exec("def cam("+open(G+"/game.py").read().split("def cam(")[1].split("def light()")[0])
def grob(im,n,stufen=32):   # Textur auf n Pixel verkleinern und auf wenige Farbstufen bringen
    w_,h_=im.size; f=max(1,round(max(w_,h_)/n))
    if f<1 or im.get("grob"): return
    x=np.array(im.pixels[:]).reshape(h_,w_,-1); h2,w2=max(1,h_//f),max(1,w_//f); y=x[:h2*f,:w2*f].reshape(h2,f,w2,f,-1).mean((1,3)); y[...,:3]=np.round(y[...,:3]*(stufen-1))/(stufen-1); im.scale(w2,h2); im.pixels=y.ravel().tolist(); im["grob"]=1; im.pack()
_mat=mat
def mat(tex,rep=1,emit=0,path=None):
    m=_mat(tex,rep,emit,path)
    for q in m.node_tree.nodes:
        if q.type=="TEX_IMAGE": grob(q.image,9999 if tex[:5]=="face_" else 150 if tex[:2]=="b_" else 100 if tex[:2]=="s_" else 64 if tex.startswith(("torso","spitze")) else 32,24 if tex[:2]=="b_" else 32)
    return m
def rlathe(par,prof,m,sx=1,sy=1,n=10,**kw): kw["smooth"]=False; return lathe(par,prof,m,sx,sy,min(n,8),**kw)
_limb=limb
def limb(par,a,b,r0,r1,m,n=8): return _limb(par,a,b,r0,r1,m,min(n,6))
def haare(h):
    """Lange glatte Haare mit Mittelscheitel: Schale um den Kopf, vorn offen."""
    w=h["w"]; t=h["top"]; cy=.085; N=12
    # Hoehe, Halbbreite, Halbtiefe, Oeffnung vorn (Grad je Seite, 0 = zu)
    L=[(t*1.09,.012,.02,0),(t*1.06,w*.50,.085,6),(t*.93,w*.86,.175,28),(t*.68,w*1.04,.225,48),(t*.35,w*1.10,.262,56),(0,w*1.11,.258,60),(-t*.5,w*1.10,.215,62),(-t*1.0,w*1.04,.155,72),(-t*1.6,w*1.02,.125,76),(-t*2.2,w*.92,.110,78),(-t*2.6,w*.70,.100,80)]
    v=[];f=[];uv=[]
    for j,(z,a,b,o) in enumerate(L):
        for i in range(N+1):
            q=-pi/2+radians(o)+(2*pi-2*radians(o))*i/N; zz=z-(.018*((i*7)%5)/2 if j==len(L)-1 else 0)
            v.append((a*cos(q),cy+b*sin(q),zz)); uv.append((i/N*3,(z-L[-1][0])/(L[0][0]-L[-1][0])))
    for j in range(len(L)-1):
        for i in range(N): a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
    me=bpy.data.meshes.new("haar"); me.from_pydata(v,[],f); u=me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
    o=obj(me,h,mat("haarX"),smooth=False); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=.022; s.offset=1
    for q in(-1,1):   # vordere Straehnen flach ueber Schulter und Brust
        Z=[(t*.30,.99,.035,.012),(-t*.20,1.01,.015,.022),(-t*.70,1.02,-.010,.036),(-t*1.15,1.00,-.050,.044),(-t*1.65,.95,-.084,.040),(-t*2.2,.88,-.090,.016)]; v=[]; uv=[]
        for z,x,y,b in Z: v+=[(q*w*x-b,y+(.025 if q>0 else .045) if q<0 else y,z),(q*w*x+b,y if q<0 else y+.045,z)]; uv+=[(0,z*2),(.7,z*2)]
        me=bpy.data.meshes.new("str"); me.from_pydata(v,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)]); u=me.uv_layers.new()
        for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
        o=obj(me,h,mat("haarX"),smooth=False); m_=o.modifiers.new("s","SOLIDIFY"); m_.thickness=.03; m_.offset=0
def fhand(par,p,d,m,point=False,side=1,ringe=False):
    e=empty(par,p); e.rotation_mode="QUATERNION"; e.rotation_quaternion=Vector(d).to_track_quat("Z","Y"); box(e,(0,0,.040),(.070,.034,.080),m); N=mat("nagel")
    if point:
        box(e,(side*.024,0,.125),(.018,.020,.095),m); box(e,(side*.024,-.004,.182),(.017,.016,.034),N)
        for i in range(3): x=side*(.004-.020*i); box(e,(x,-.022,.078),(.018,.040,.030),m); box(e,(x,-.046,.070),(.015,.014,.024),N)
    else:
        for i in range(4): x=.026-.0175*i; box(e,(x,-.010,.100),(.0155,.024,.056),m,(.35,0,0)); box(e,(x,-.024,.139),(.0145,.013,.034),N,(.35,0,0))
    box(e,(side*.042,-.010,.045),(.019,.024,.058),m,(0,side*.5,0)); box(e,(side*.060,-.012,.083),(.015,.014,.026),N,(0,side*.5,0))
    if ringe: box(e,(-.0085,-.004,.088),(.018,.028,.007),mat("gold"),(.35,0,0)); box(e,(.0085,-.004,.092),(.018,.028,.006),mat("gold"),(.35,0,0))
    return e
HAENGEN=[((-.235,.0,.20),(-.225,-.06,-.03),{}),((.235,.0,.20),(.225,-.06,-.03),{})]
def freundin(loc=(0,0),rz=0,arms=HAENGEN,hrot=(0,0,0),blink=0,jaw=0,lean=0,bob=0,anger=0,helm=None,beine=None):
    r=empty(None,(loc[0],loc[1],0),rz); r.scale=(.90,)*3; b=empty(r,(0,0,.90+bob)); b.rotation_euler=(lean,0,0); hm=mat("handX"); ho=mat("hoseX",1.5)
    w=.175; f=-w*.70
    rlathe(b,[(w*.90,.02),(w*.80,.12),(w*.86,.20),(w*1.00,.31),(w*1.00,.40),(w*.84,.468),(w*.62,.492)],mat("spitzeR",(3,1.5)),1.0,.70,n=12); rlathe(b,[(w*.64,.485),(w*.40,.520),(.050,.54)],mat("handX"),1.0,.72,n=12)
    me=bpy.data.meshes.new("aus"); me.from_pydata([(-.058,-.098,.478),(.058,-.098,.478),(.040,-.126,.425),(0,-.128,.375),(-.040,-.126,.425)],[],[(0,4,3,2,1)]); me.uv_layers.new(); obj(me,b,mat("handX"),smooth=False)
    for q in(-1,1): box(b,(q*.020,-.134,.368),(.032,.012,.020),mat("schleifeR"),(0,q*.35,0)); box(b,(q*.010,-.133,.340),(.009,.008,.044),mat("schleifeR"),(0,-q*.25,0))
    box(b,(0,-.138,.368),(.012,.014,.014),mat("schleifeR"))
    rlathe(b,[(w*1.02,-.09),(w*1.02,-.02),(w*.92,.055)],ho,1.0,.74,n=12); rlathe(b,[(w*.95,.025),(w*.93,.055)],mat("dark"),1.0,.76,n=12); box(b,(0,-w*.72,.040),(.034,.016,.026),mat("gold"))
    rlathe(b,[(.052,.51),(.047,.70)],mat("neck_freundin"),n=10)
    for i in range(1,14): a=pi*(1.0+i/14); s=sin(pi*i/14); box(b,(.066*cos(a),-.045-.052*s,.540-.058*s),(.013,.007,.007),mat("gold"))
    rlathe(b,[(.010,-.004),(.010,.004)],mat("gold"),n=8,loc=(0,-.104,.474),rot=(pi/2,0,0))
    for q in(-1,1):
        bk=(beine or {}).get(q); hip=(q*w*.50,0,.86); kn,an=bk or ((q*w*.54,-.025,.47),(q*w*.54,0,.10)); limb(r,hip,kn,.098,.074,ho); limb(r,(kn[0],kn[1],kn[2]+.02),an,.076,.066,ho)
        box(r,(an[0],an[1]-.045,an[2]-.055),(.075,.20,.06),mat("boot")); box(r,(an[0],an[1]-.045,an[2]-.085),(.082,.215,.026),mat("dark")); limb(r,(an[0],an[1],an[2]-.03),(an[0]*.5+kn[0]*.5,an[1]*.5+kn[1]*.5,an[2]*.4+kn[2]*.6),.064,.078,mat("boot"))
        sh=(q*w*1.0,0,.435); el,ha,op=arms[0 if q<0 else 1]; ae=mat("spitzeA",(1.5,1.5)); limb(b,sh,el,.060,.050,ae); hv=Vector(el).lerp(Vector(ha),.86); limb(b,el,hv,.048,.066,ae); limb(b,hv,ha,.034,.032,hm); D=Vector(op["dir"]) if op.get("dir") else Vector(ha)-Vector(el)
        fhand(b,ha,D,hm,op.get("point",False),-q,ringe=q>0)
        if q<0:
            c=Vector(ha)-(Vector(ha)-Vector(el)).normalized()*.035; u=empty(b,c); u.rotation_mode="QUATERNION"; u.rotation_quaternion=(Vector(ha)-Vector(el)).to_track_quat("Z","Y"); rlathe(u,[(.036,-.008),(.036,.008)],mat("gold"),n=10); rlathe(u,[(.020,-.006),(.020,.006)],mat("gold"),n=10,loc=(0,-.038,0),rot=(pi/2,0,0)); rlathe(u,[(.015,-.008),(.015,.008)],mat("weissX"),n=10,loc=(0,-.040,0),rot=(pi/2,0,0))
    h=head(b,"freundin",hw=.248,loc=(0,-.045,.768),rot=hrot,blink=blink,jaw=jaw,anger=anger); haare(h); n=h.data.vertices[327].co; rlathe(h,[(.0085,-.002),(.0085,.002)],mat("gold",1,.3),n=8,loc=(n.x-.002,n.y-.007,n.z+.004),rot=(0,pi/2,.35),cap=False)
    for q in(-1,1):   # goldene Creolen
        x=q*h["w"]*1.03
        for i in range(10): a=2*pi*i/10; box(h,(x+q*(.004+.017*cos(a)),-.034-.010*cos(a),-.066+.024*sin(a)),(.0145,.008,.0085),mat("gold",1,.25),(0,-a*q-pi/2,0))
    return r,b,h
if __name__=="__main__":
    OUT,S=sys.argv[1:3]
    box(None,(0,0,-.05),(8,8,.1),mat("wandX",4)); box(None,(0,1.6,2),(8,.1,5),mat("wandX",4))
    wd=bpy.data.worlds.new("w"); SC.world=wd; wd.use_nodes=True; q=wd.node_tree.nodes["Background"].inputs; q[0].default_value=(.80,.86,1,1); q[1].default_value=.6
    for l,e,c in(((-1.4,-2.6,2.6),85,(1,.94,.86)),((1.6,-1.8,2.2),38,(.86,.93,1))):
        a=bpy.data.lights.new("a","AREA"); a.energy=e; a.size=1.1; a.color=c; o=bpy.data.objects.new("a",a); COL.objects.link(o); o.location=l; o.rotation_euler=(Vector((0,0,1.1))-Vector(l)).to_track_quat("-Z","Y").to_euler()
    huefte=((-.30,-.04,.24),(-.17,-.10,.06),{"dir":(.8,-.3,-.4)}); zeig=((.27,-.13,.25),(.21,-.29,.44),{"point":1,"dir":(-.05,-.15,1)})
    if S=="front": freundin(arms=[huefte,zeig],rz=.12,hrot=(0,.09,-.10)); cam((.05,-3.1,1.12),(0,0,.86),36)
    if S=="nah": freundin(arms=[huefte,zeig],rz=.05,hrot=(0,.09,-.05),jaw=.016); cam((.06,-1.75,1.34),(0,-.05,1.31),38)
    if S=="seite": freundin(rz=.85); cam((.0,-2.6,1.2),(0,0,1.05),40)
    if S=="hinten": freundin(rz=2.7); cam((.0,-2.6,1.2),(0,0,1.05),40)
    SC.render.engine="CYCLES"; c=SC.cycles; c.samples=SPP; c.use_denoising=True; c.max_bounces=2; SC.render.resolution_x=W; SC.render.resolution_y=H; SC.view_settings.view_transform="Standard"; SC.render.threads_mode="FIXED"; SC.render.threads=int(os.environ.get("TH",2))
    p=os.path.abspath(OUT); SC.render.filepath=p; bpy.ops.render.render(write_still=True)
    # gleiche Farbstufen und Rasterung wie in anim10.py
    im=bpy.data.images.load(p); im.colorspace_settings.name="Non-Color"; w_,h_=im.size; x=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,-1); B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47; b_=np.tile(B,(h_//4+1,w_//4+1))[:h_,:w_,None]; g=x[...,:3].mean(-1,keepdims=True); c_=np.clip(g+(x[...,:3]-g)*1.12,0,1); x[...,:3]=np.clip(np.round(c_*26+b_*.8)/26,0,1); im.pixels=x.ravel(); im.filepath_raw=p; im.file_format="PNG"; im.save()
