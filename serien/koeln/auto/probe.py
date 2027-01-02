# probe.py AUS.png : Testbild mit Firmenwagen und Team
import os,sys
HIER=os.path.dirname(os.path.abspath(__file__)); F1=HIER+"/../folge1/"; exec(open(F1+"figuren.py").read()); HIER=HIER+"/../folge5"; qd=open(HIER+"/dicht_f5.py").read(); exec(qd[:qd.index("dicht_keller();")]); exec(open(HIER+"/../auto/transit.py").read())
box(None,(0,-2.3,-.05),(16,10,.1),mat("d_asphalt"),us=2.2); box(None,(0,3.3,.02),(16,1.5,.16),mat("d_gehweg"),us=1.3); [box(None,(-5.4+3.62*i,5.0,2.9),(3.6,2.0,5.9),mat(f"d_haus{i+1}")) for i in range(4)]; box(None,(0,30,10),(60,.1,40),mat("d_himmel",1,.85)); U["laterne"](2.3,2.85,pi); U["muelltonne"](-2.2,3.2,"yel",.1,.3); U["muelltonne"](-1.6,3.2,"blau",-.1); U["huetchen"](-1.55,-1.0) if 1 else 0; U["streu"](0,-1.8,.3,3.4,18,["blatt","stein","zettel"],3)
SZ=sys.argv[2] if len(sys.argv)>2 else "seite"
if SZ=="seite": transit(.15,1.45,.18,1); figur("willi",(-1.05,-1.9,0),.12,[((-.37,-.08,.22),(-.32,-.27,.10),{}),((.38,-.10,.40),(.52,-.22,.62),{"dir":(.5,-.2,.8)})]); figur("dragan",(.55,-2.1,0),-.05,blink=.35); figur("can",(1.15,-2.0,0),-.2); cam((-.15,-9.6,2.25),(.05,.6,1.35),38)
if SZ=="front": transit(.35,1.35,.95,1); figur("willi",(1.55,-1.5,0),-.15); cam((-.9,-6.6,1.9),(.15,.6,1.15),42)
if SZ=="heck": transit(-.35,1.35,pi-.95 if 0 else -.95+0*pi,1); figur("can",(-1.5,-1.4,0),.15); cam((.9,-6.6,1.9),(-.15,.6,1.15),42)
al((-3,-5,6),420,2.5,(1,.95,.86),(0,.5,1)); al((4,-4,5),200,2.5,(.9,.94,1),(0,1,1)); welt(.75); technik(); SC.cycles.samples=12; SC.render.filepath=os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
