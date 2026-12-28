# profilbild.py NR AUS.png : drei Profilbilder (1 Hahn im Broetchen, 2 Marlies am Telefon, 3 Willi mit Ohr am Rohr)
import sys,os
exec(open(os.path.dirname(os.path.abspath(__file__))+"/folge1/figuren.py").read()); n=sys.argv[1]; welt(.75); technik()
def flaeche(c):
    m=bpy.data.materials.new("bg"); m.use_nodes=True; N=m.node_tree.nodes; e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(*[(x/255)**2.2 for x in c],1); m.node_tree.links.new(e.outputs[0],N["Material Output"].inputs[0]); box(None,(0,1.2,1.4),(9,.05,9),m)
al((-1.1,-2.2,2.6),40,1.2,(1,.94,.84),(0,0,1.5)); al((1.5,-1.4,2.2),16,.8,(.85,.92,1),(0,0,1.5))
if n=="1":
    flaeche((240,120,30)); m=figur("willi",(0,0),0,[((-.40,-.12,.28),(-.27,-.34,.46),{"dir":(0,-.1,1)}),((.40,-.12,.28),(.27,-.34,.46),{"dir":(0,-.1,1)})],hrot=(.02,.07,-.16),jaw=0,anger=.5)
    broetchen(None,(-.265,-.42,1.46),(.45,.12,.1),s=1.0); hahn(None,(.225,-.42,1.50),(.15,0,-.15),s=1.05); cam((0,-2.35,1.60),(0,-.1,1.585),24)
if n=="2":
    flaeche((40,130,110)); m=figur("marlies",(.02,0),-.12,[((-.36,-.12,.34),(-.195,-.15,.63),{"dir":(.1,0,1)}),((.32,-.10,.24),(.24,-.30,.34),{"dir":(-.2,-.3,1)})],hrot=(.02,-.08,.12),jaw=.026,anger=.7)
    h=empty(m[1],(-.158,-.13,.80)); h.rotation_euler=(.1,.16,0); R=mat("red"); box(h,(0,0,0),(.045,.055,.26),R); box(h,(.022,-.01,.125),(.085,.085,.06),R); box(h,(.035,-.03,-.125),(.10,.095,.06),R)
    for i in range(20): a=i*.9; lathe(h,[(.013,-.013),(.013,.013)],R,n=6,loc=(-.01+.024*cos(a),.024*sin(a)-.03,-.16-i*.024))
    cam((0,-2.2,1.44),(-.035,-.1,1.405),19.5)
if n=="3":
    flaeche((236,184,50)); m=figur("willi",(-.045,0),.15,[((-.36,-.10,.22),(-.30,-.26,.06),{}),((.42,-.16,.36),(.33,-.20,.62),{"dir":(.1,-.1,1)})],hrot=(0,.26,.10),blink=0,jaw=.010)
    rohr(None,(.235,-.16,.2),(.235,-.16,2.6),.055); [lathe(None,[(.075,0),(.075,.07)],mat("messing"),n=8,loc=(.235,-.16,z)) for z in(1.17,1.90)]; cam((.02,-2.35,1.60),(.035,-.1,1.56),22)
SC.render.filepath=os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
