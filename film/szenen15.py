# Einstellungen Reel 12 (TUEV). Variablen wie in anim14: o,u,p,t,k,j,sh,ez,C
SZ15=dict(
# Nahaufnahme in der Halle: wer, Auto dahinter
hn="""
c_=k["wer"]; x_=dict(K=-.14,M=-.10,Z=.10,F=.06,P=.10)[c_]; s_=-1 if c_ in "ZPF" else 1
if not k.get("ohneauto"): auto_k(o+.55*s_+(.35 if s_>0 else -.1),1.35,.66 if s_>0 else 1.0,stange=k.get("st",0),tuer=k.get("tu",1),seite=k.get("se","p_seite"))
m=WER[c_](o+x_,-1.85,.12*s_,k.get("yell",0),hz=-.08*s_) if c_=="K" else WER[c_](o+x_,-1.85,.12*s_,hz=-.08*s_)
if c_=="Z" and k.get("lampe"): lathe(m[1],[(.03,-.13),(.03,.04),(.055,.09),(.055,.11)],mat("gold"),n=8,loc=(.10,-.36,.22),rot=(1.35,0,0)); lathe(m[1],[(.05,0),(.05,.01)],mat("white",1,2.5 if sin(t*23)>.1 and u<1.0 else .1),n=8,loc=(.10,-.48,.245),rot=(pi/2,0,0))
if c_=="M" and k.get("bier"): e_=kasten(0,-.40,.10,0,par=m[1]); box(m[1],(0,-.560,.27),(.34,.01,.17),mat("d_bier",1,.35))
if k.get("bg")=="M": mk(o-1.0,.0,.3,0)
if k.get("bg")=="Z": az(o-.95,.1,.3,0)
if k.get("bg")=="P": man("pruefer",(o+.95,.0),-.4)
if k.get("bg")=="K": kr(o+.95,.1,-.4,4)
fr_=dict(F=-.13).get(c_,0); C((o+.02+sh(.012*k.get("yell",0)),-3.85+(.14+.28*k.get("yell",0)+.2*k.get("zoom",0))*p,1.47+fr_),(o+x_*.55,-1.6,1.47+fr_),48)
""",
# erstes Bild: Stossstange kracht ab
hk="""
v_=u-k.get("t0",.0); e_=auto_k(o+.55,.35,.66,stange=v_<0)
if v_<0: pass
else:
    b_=ding(None,(o+.55,.35,0),.66); s_=stossstange(b_); f_=min(1,v_/.24); w_=max(0,1-(v_-.24)*2.2) if v_>.24 else 1; s_.location=(-1.9-.26*f_,0,.45-.33*f_*f_+.06*abs(sin(v_*16))*w_*(v_>.24)); s_.rotation_euler=(.12*f_,1.0*f_,.06*sin(v_*20)*w_)
    if v_>.20: [staubw(.5*(.07+.42*(v_-.2)),"staub",loc=(o-.95+(.5+.9*(v_-.2))*cos(i_*.7),-.85+(.3+.5*(v_-.2))*sin(i_*.7),.08+.45*(v_-.2)*(1+.5*(i_%2)))) for i_ in (1,3,5,7) if v_<.9]; [lathe(None,[(.02,-.012),(.03,0),(.02,.012)],mat("chrom"),n=6,loc=(o-.9+(.3+1.9*v_)*cos(i_*.9),-.9-.5*v_*(i_%3),max(.02,.4+2.6*v_-5.5*v_*v_))) for i_ in range(7)]
    q_=.05*max(0,1-v_*2); C=lambda P,Z,f:cam((P[0]+sh(q_),P[1],P[2]+sh(q_)),(Z[0]+sh(q_),Z[1],Z[2]+sh(q_)),f)
k["gp"]=2; m=P_(o+.46,-1.35,-.45,hz=-.25) if k.get("wp","P")=="P" else None
kr(o-1.15,.55,.5,2,hrot=(0,0,.2)); 
C((o-.10,-5.3+.35*p,1.55),(o-.22,-.5,1.00),50)
""",
# alles faellt ab
ko="""
f_=ez(u/.35); e_=auto_k(o+.55,.35,.66,stange=False,tuer=False); e_.location.z=-.20*f_; e_.rotation_euler=(.07*f_,.05*sin(u*25)*max(0,1-u),.66)
b_=ding(None,(o+.55,.35,0),.66); s_=stossstange(b_); g_=min(1,u/.25); s_.location=(-2.15,.0,.13); s_.rotation_euler=(.1,1.0,.12)
d_=ding(b_,(0,-.76,.20)); d_.rotation_euler=(1.50*g_,0,0); x_=ding(d_,(0,.76,-.36)); tuer_flaeche(x_,.02,mat("p_seite",1,.10)); tuer_flaeche(x_,-.01,mat("grey"),False)
for i_,(x_,y_) in enumerate(((-1.1,-1.3),(.9,-1.5),(1.9,-.9))): a_=i_*1.9+.5; X_=o+.3+x_+(.9*u)*(1 if i_ else -1); r_=ding(None,(X_,y_,.28)); r_.rotation_euler=(0,(6*u)*(1 if i_ else -1),0); lathe(r_,[(.16,-.08),(.28,-.06),(.28,.06),(.16,.08)],mat("dark"),n=9,rot=(pi/2,0,0)); lathe(r_,[(.17,-.085),(.17,.085)],mat("chrom"),n=7,rot=(pi/2,0,0))
[staubw(.7*(.10+.20*((u*1.2+i_*.13)%1)),"white" if i_%2 else "staub",loc=(o-.35+.5*sin(i_*2.1),-.3+.3*cos(i_*1.7),.9+1.5*((u*.8+i_*.17)%1))) for i_ in range(10)]
k["gp"]=3; m=P_(o-.34,-1.75,.15,hz=.05); mk(o-1.12,.45,.3,2); q_=.05*max(0,1-u*1.5)
C((o+.02+sh(q_),-4.75+.35*p,1.60+sh(q_)),(o-.0,-.6,1.14),50)
""",
# Loch im Boden, von oben
lo="""
box(None,(o,-2.2,.55),(1.9,.5,.05),mat("grey"),us=.5); box(None,(o,-3.75,.55),(1.9,.9,.05),mat("d_dash",1),us=.5); [box(None,(o+q*.72,-2.9,.55),(.65,1.1,.05),mat("grey"),us=.5) for q in(-1,1)]; R_=random.Random(3)
[box(None,(o+.41*cos(a_*.42),-2.88+.44*sin(a_*.42),.565),(.20,.13,.03),mat("leder" if a_%2 else "orange"),(R_.uniform(-.3,.3),R_.uniform(-.3,.3),a_*.42+R_.uniform(-.4,.4))) for a_ in range(15)]
[box(None,(o-.30+.3*i_,-2.9-.9+((i_*.5+t*1.6)%1)*1.6,.02),(.07,.30,.01),mat("white")) for i_ in range(3)]; lathe(None,[(.10,0),(.02,.03)],mat("gruen"),n=6,loc=(o+.12,-3.9+((t*1.6)%1)*2,.03))
for q,c_ in((-.36,"d_klima"),): box(None,(o+q,-2.19,.59),(.46,.24,.012),mat(c_,1,.3),(0,0,.12))
for q in(-1,1): e_=ding(None,(o+.20*q,-3.02+.10*sin(t*12+q),.50),.1*q); box(e_,(0,0,.06),(.16,.42,.15),mat("boot")); limb(e_,(0,-.12,.1),(0,-.35,.62),.085,.10,mat("denim"))
for q in(-.14,.10,.32): box(None,(o+q,-2.28,.68),(.10,.04,.16),mat("dark"),(.5,0,0)); limb(None,(o+q,-2.25,.7),(o+q,-2.1,1.0),.012,.012,mat("chrom"))
C((o+.10,-4.15+.1*p,2.25),(o+.0,-2.85,.50),40)
""",
# Fuesse bremsen auf der Strasse
fe="""
vx=o+1.25-1.55*(1-(1-min(1,u/1.1))**2); e_=auto_k(vx,-1.0,0,stange=0); e_.rotation_euler=(0,-.045*min(1,u*3),0)
for q,y_ in((-.62,-.84),(-.36,-.86)):
    w_=.02*sin(t*40+q*9); limb(e_,(q+.28,-.66,.50),(q,y_,.34),.10,.085,mat("denim")); limb(e_,(q,y_,.36),(q-.16,y_-.02,.13+w_),.082,.07,mat("denim")); f_=ding(e_,(q-.24,y_-.02,.085+w_)); f_.rotation_euler=(0,.28,0); box(f_,(0,0,0),(.36,.15,.13),mat("boot")); box(f_,(0,0,-.06),(.38,.16,.03),mat("dark"))
[staubw(.7*(.06+.16*((t*2.2+i_*.13)%1)),"staub",loc=(vx-.3+1.2*((t*2.2+i_*.13)%1)+.1*(i_%3),-1.85-.1*(i_%2),.06+.35*((t*2.2+i_*.13)%1))) for i_ in range(12)]; [limb(None,(vx-.7+.25*(i_%3)+.3*((t*5+i_*.3)%1),-1.9,.05+.2*((t*5+i_*.3)%1)),(vx-.62+.25*(i_%3)+.3*((t*5+i_*.3)%1),-1.9,.09+.2*((t*5+i_*.3)%1)),.012,.004,mat("gold",1,3)) for i_ in range(9)]
warnbake(o-1.35,-.2,.3); C((vx-.72+sh(.015),-4.0+.2*p,.78+sh(.015)),(vx-.57,-1.5,.62),46)
""",
# Rost und Moos, nah an der Seite
ro="""
e_=auto_k(o+.35,.2,.08,stange=0,seite="p_seiter"); R_=random.Random(4)
for i_ in range(40): a_=R_.uniform(-.95,.95); z_=.56+.06*R_.random()-.02*a_; q_=R_.uniform(.035,.075); lathe(e_,[(q_,-.02),(q_*.9,q_*.5),(q_*.3,q_*.9)],mat("gruen" if i_%3 else "d_hecke"),n=6,loc=(a_,-.76-R_.uniform(0,.05),z_))
for a_ in(-.55,.05,.50,.62): limb(e_,(a_,-.82,.60),(a_,-.83,.74),.018,.015,mat("white")); lathe(e_,[(.07,0),(.055,.04),(.01,.06)],mat("red"),n=8,loc=(a_,-.83,.73)); lathe(e_,[(.014,0),(.01,.008)],mat("white"),n=5,loc=(a_-.02,-.87,.765))
zwerg(e_,.28,-.90,.57,.55) if 0 else zwerg(None,o+1.05,-1.0,0,1.1); [limb(e_,(-.25+.03*i_,-.78,.60),(-.27+.05*i_,-.82,.78+.03*(i_%2)),.008,.002,mat("d_hecke")) for i_ in range(5)]
if k.get("finger",1): limb(None,(o-.62,-2.05,.86),(o-.26,-1.50,.86),.065,.055,mat("sleeveP")); hand(None,(o-.23,-1.45,.86),Vector((.7,.6,-.15)),mat("handK"),True,1)
C((o+.12-.15*p,-3.35+.25*p,1.10),(o+.10,-.5,.84),46)
""",
# Licht: Azubi mit Taschenlampe am Scheinwerfer
la="""
e_=auto_k(o+.75,-.35,.72,stange=0); m=Z_(o-.62,-1.35,-.35,hz=.15); an_=sin(t*25)>-.4 and u>.25
lathe(m[1],[(.03,-.13),(.03,.04),(.055,.09),(.055,.11)],mat("gold"),n=8,loc=(.10,-.36,.24),rot=(1.45,0,0)); lathe(m[1],[(.05,0),(.05,.01)],mat("white",1,4 if an_ else .1),n=8,loc=(.10,-.48,.26),rot=(pi/2,0,0))
if an_: al((o-.72,-1.9,1.1),22,.15,(1,.95,.7),(o-.6,-4,1.0))
k["gp"]=0; P_(o+.56,-1.45,-.45,hz=-.3)
C((o+.05,-4.9+.25*p,1.55),(o+.0,-1,1.12),50)
""",
# Tuer faellt ab
tu="""
f_=max(0,u-k.get("t0",.35)); e_=auto_k(o+.35,.5,.30,stange=0,tuer=f_<=0); q_=.035*max(0,1-abs(f_-.45)*4)
if f_>0: g_=min(1,f_/.45)**2; d_=ding(e_,(0,-.76,.36)); d_.rotation_euler=(1.50*g_,0,0); x_=ding(d_,(0,.76,-.36)); tuer_flaeche(x_,.02,mat("p_seite",1,.10)); tuer_flaeche(x_,-.01,mat("grey"),False)
if f_>.42: [staubw(.7*(.07+.35*(f_-.42)),"staub",loc=(o-.1+(.7+.8*(f_-.4))*cos(i_*.8),-.9+.5*sin(i_*.8),.08+.4*(f_-.42))) for i_ in range(8) if f_<1.2]
m=mk(o-.86,-.85,.45,2,hrot=(.1,0,.3),jaw=j("M",.03)); k["gp"]=3; P_(o+.80,-1.15,-.5,hz=-.2)
C((o+.03+sh(q_),-5.35+.3*p,1.55+sh(q_)),(o+.0,-.5,.98),50)
""",
# Heck offen, Kundin sitzt drin
he="""
e_=transporter(o+.0,1.35,-pi/2,1.0); dk=mat("dark"); f_=ez(u/.3)
box(e_,(1.735,0,.98),(.02,1.22,1.16),dk); box(e_,(1.75,0,.44),(.06,1.25,.10),mat("steel"))
for q in(-1,1): d_=ding(e_,(1.76,q*.64,0)); d_.rotation_euler=(0,0,q*(-.25-1.5*f_)+(pi if 0 else 0)); box(d_,(.0,-q*.32,1.0),(.03,.62,1.16),mat("p_lack",1)); box(d_,(.0+.0,-q*.32,1.30),(.045,.44,.40),mat("d_pfuetze"))
for i_,(y_,z_,m_) in enumerate(((-.44,.62,"karton"),(.44,.60,"white"),(-.46,.92,"karton"),(.47,.86,"blau"))): box(e_,(1.80,y_,z_),(.10,.28,.28),mat(m_))
m=F_(o-.02,-.52,.0,hz=.0); m[0].location.z=-.20; lathe(None,[(.20,.0),(.24,.50),(.22,.52)],mat("red"),n=9,loc=(o,-.40,.0)); palme(None,o+.62,-.72,.0,.85,t*3); [limb(None,(o+q*.30,-.62,.50),(o+q*.16,-.46,1.25),.02,.02,mat("orange")) for q in(-1,1)]; box(None,(o,-.74,.82),(.56,.02,.06),mat("orange"),(0,.12,0))
if k.get("pr",1): P__=k.update(gp=3); P_(o-.74,-.75,.5,hz=.3)
z_=.25*k.get("zoom",0); C((o+.06*(1-z_),-4.75+.55*(not k.get("pr",1))+(.2+.3*k.get("zoom",0))*p+.35*k.get("zoom",0),1.40),(o+.10-.1*k.get("zoom",0),-.5,1.10),48)
""",
# Pruefer kippt um
pf="""
auto_k(o+.85,1.1,.66,stange=0,tuer=0); k["gp"]=3; f_=ez((u-.15)/.55); m=P_(o+.05,-1.3+.2*f_,.05); m[0].rotation_euler=(-1.45*f_,0,.05); m[0].location.z=.12*f_
[box(None,(o+.1+(.3+.9*u)*cos(i_*1.1),-1.6+.4*sin(i_*1.1),max(.02,1.3+1.9*u-2.6*u*u*(1+.1*(i_%3)))),(.21,.28,.005),mat("d_block" if i_%2 else "white",1,.2),(t*5+i_,t*4,i_)) for i_ in range(8)]
if u>.62: [staubw(.7*(.07+.4*(u-.62)),"staub",loc=(o+.0+(.5+.6*(u-.6))*cos(i_*.8),-.6+.6*sin(i_*.8),.07+.3*(u-.6))) for i_ in range(8)]
mk(o-.86,-.35,.35,2); kr(o+.90,-.30,-.35,2); C((o+.03+sh(.02*(u>.62)),-5.5+.3*p,1.70),(o,-.9,1.02),50)
""",
# Pruefer liegt, alle schauen runter
pl="""
auto_k(o+1.2,2.3,.66,stange=0,tuer=0)
m=man("pruefer",(o+.0,-1.0),0,hrot=(-.25,0,.0),blink=1,jaw=.012); m[0].rotation_euler=(-pi/2+.0,0,0); m[0].location=(o,-1.95,.20); h_=m[2]
if k.get("plak",1):
    f_=ez((u-k.get("tp",-1))/.14)
    if f_>0: e_=empty(h_,(0,-.108-.30*(1-f_),h_["top"]*.36)); e_.rotation_euler=(-.10,0,.12); lathe(e_,[(.062,-.004),(.062,.004)],mat("dark"),n=12,rot=(pi/2,0,0)); flaeche(e_,[(.058*cos(a_*pi/8),-.008,.058*sin(a_*pi/8)) for a_ in range(16)],[tuple(range(16))],[(.5+.49*cos(a_*pi/8),.5+.49*sin(a_*pi/8)) for a_ in range(16)],mat("d_plakette",1,.35))
c_=k.get("wer","Z")
mz_=Z_(o+.64,.15,-.35,hz=-.1) if c_=="Z" else az(o+.64,.15,-.75,0,hrot=(.4,0,-.1)); mk_=M_(o-.02,1.15,.05) if c_=="M" else mk(o-.02,1.15,.05,0,hrot=(.35,0,0)); kk_=K_(o-.70,.15,.35,0,hz=.1) if c_=="K" else kr(o-.70,.15,.75,4,hrot=(.4,0,.1))
C((o+.0,-4.55+.25*p,2.45),(o+.0,-.30,.80),48)
""",
# Stirn mit Plakette
ps="""
m=man("pruefer",(o,-1.0),0,hrot=(-.10,.05*sin(t*2),.05),blink=1,jaw=.008+.006*sin(t*3)); m[0].rotation_euler=(-pi/2,0,0); m[0].location=(o,-1.95,.20); h_=m[2]; f_=ez(u/.14) if k.get("neu",1) else 1
e_=empty(h_,(0,-.108-.30*(1-f_),h_["top"]*.36)); e_.rotation_euler=(-.10,0,.12); lathe(e_,[(.062,-.004),(.062,.004)],mat("dark"),n=12,rot=(pi/2,0,0)); flaeche(e_,[(.058*cos(a_*pi/8),-.008,.058*sin(a_*pi/8)) for a_ in range(16)],[tuple(range(16))],[(.5+.49*cos(a_*pi/8),.5+.49*sin(a_*pi/8)) for a_ in range(16)],mat("d_plakette",1,.35))
if f_<1 or u<.5: limb(None,(o+.62,-.25,.95),(o+.16,-.10,.50+.3*min(1,u*3)),.06,.05,mat("sleeveA"))
for i_ in range(4): a_=t*3.2+i_*1.57; lathe(None,[(.002,-.035),(.03,0),(.002,.035)],mat("gold",1,1.5),n=5,loc=(o+.24*cos(a_),.02+.14*sin(a_),.46))
C((o+.08-.08*p,-1.18+.08*p,1.42),(o,-.27,.26),46)
""",
# Auto faellt in die Grube
gr="""
v_=max(0,u-k.get("t0",.25)); f_=min(1,v_/.42)**2; box(None,(o+.25,.45,.016),(4.3,2.3,.012),mat("dark")); [box(None,(o+.25,.45+q*1.2,.03),(4.5,.14,.03),mat("d_warn",1),us=.5) for q in(-1,1)]; [box(None,(o+.25+q*2.2,.45,.03),(.14,2.5,.03),mat("d_warn",1),us=.5) for q in(-1,1)]
e_=auto_k(o+.25,.45,.30,stange=0,tuer=0); e_.location.z=-1.02*f_+.03*sin(v_*30)*max(0,1-v_*2)*(f_>=1); e_.rotation_euler=(.05*f_,.22*f_,.16)
if f_>=1: [staubw(.7*(.10+.40*(v_-.42)),"staub",loc=(o+.25+(1.5+1.0*(v_-.42))*cos(i_*.6),.45+(.9+.6*(v_-.42))*sin(i_*.6),.1+.8*(v_-.42)*(1+.5*(i_%2)))) for i_ in range(11) if v_<1.3]
q_=.06*max(0,1-abs(v_-.5)*3); c_=k.get("wer"); mm_=mk(o+.90,-1.10,-.35,2,jaw=j("M",.03)); kk_=kr(o-.90,-1.10,.35,4,jaw=j("K",.026)); az(o-.1,2.4,.1,2)
C((o+.03+sh(q_),-5.9+.3*p,1.75+sh(q_)),(o+.0,-.3,.92),50)
""")
