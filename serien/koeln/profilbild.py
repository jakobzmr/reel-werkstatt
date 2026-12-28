# profilbild.py NR AUS.png : drei Profilbilder (1 Hahn und Broetchen, 2 Marlies am Telefon, 3 Willi mit Ohr am Rohr, 4 Willi mit Firmenschild, 5 Willi mit Poempel, 6 Willi zuckt die Schultern; 4 bis 6 vor wappen.py)
import sys,os
exec(open(os.path.dirname(os.path.abspath(__file__))+"/folge1/figuren.py").read()); n=sys.argv[1]; welt(.75); technik()
def flaeche(c):
    if n in "456": SC.render.film_transparent=True; return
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
if n=="4":
    from PIL import Image,ImageDraw,ImageFont
    f=lambda z:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",z); im=Image.new("RGB",(600,330),(250,244,226)); d=ImageDraw.Draw(im); d.rectangle((9,9,590,320),outline=(28,84,54),width=12)
    d.text((300,108),"PÜTZ",font=f(150),fill=(28,84,54),anchor="mm"); d.text((300,246),"& SOHN",font=f(84),fill=(28,84,54),anchor="mm"); d.line((96,274,504,218),fill=(214,34,24),width=20); d.line((100,216,500,276),fill=(214,34,24),width=20); q=os.path.dirname(os.path.abspath(sys.argv[2]))+"/schild4.png"; im.save(q)
    flaeche((240,120,30)); m=figur("willi",(0,0),0,[((-.42,-.14,.24),(-.22,-.40,.26),{"dir":(.35,-.1,.9)}),((.42,-.14,.24),(.22,-.40,.26),{"dir":(-.35,-.1,.9)})],hrot=(.03,.05,-.08),jaw=0,anger=.6)
    box(None,(0,-.47,1.225),(.47,.03,.26),mat("schild4",path=q)); cam((0,-2.35,1.50),(0,-.1,1.50),29)
if n=="5":
    flaeche((214,52,40)); m=figur("willi",(-.03,0),.05,[((-.36,-.10,.22),(-.30,-.26,.06),{}),((.42,-.10,.42),(.29,-.24,.62),{"dir":(0,-.1,1)})],hrot=(-.03,-.05,.06),jaw=.032)
    limb(None,(.25,-.30,1.30),(.27,-.30,1.67),.017,.017,mat("eiche")); lathe(None,[(.022,0),(.035,.015),(.085,.055),(.105,.11),(.10,.13)],mat("dark"),n=14,loc=(.27,-.30,1.66)); cam((.02,-2.35,1.62),(.03,-.1,1.64),28)
if n=="6":
    flaeche((250,190,50)); m=figur("willi",(0,0),0,[((-.37,-.12,.24),(-.36,-.30,.50),{"dir":(-.7,-.1,.7)}),((.37,-.12,.24),(.36,-.30,.50),{"dir":(.7,-.1,.7)})],hrot=(.02,.16,-.10),jaw=0,anger=-.3)
    cam((0,-2.35,1.60),(0,-.1,1.60),28)
SC.render.filepath=os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
if n in "456":
    import subprocess; subprocess.run(["python3",os.path.dirname(os.path.abspath(__file__))+"/wappen.py",SC.render.filepath],check=True)
