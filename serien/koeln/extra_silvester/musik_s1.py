# musik_s1.py (im Ordner mit timing.json und vo.wav): Schunkelwalzer und Geraeusche fuer "Silvester 1999". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); z='v=sf.read("vo.wav")[0]'; assert z in q; mitte,ende=q.split(z); exec(mitte)
for n,x in T["sfx"]:
    if n=="alarm": [put(fx,x+j_*.22,np.sign(np.sin(2*np.pi*(980 if j_%2 else 740)*tt(.18)))*env(int(.18*SR),.004,.02)*.045,.65) for j_ in range(4)]; put(fx,x,flt(nz(.7),[3000,9000],"band")*(r.random(int(.7*SR))>.9)*.12,.65)
    elif n=="tok": put(fx,x,tok(190,.5))
    elif n=="knall": put(fx,x,thud(1.2)); put(fx,x,flt(nz(1.2),500)*np.exp(-tt(1.2)*3.5)*2.0); put(fx,x,flt(nz(.4),[600,6000],"band")*np.exp(-tt(.4)*11)*.7)
    elif n=="zeit": t=tt(1.1); [put(fx,x,np.sin(2*np.pi*np.cumsum((1700+q_*240)*np.exp(-t*2.2)*(1+.05*np.sin(2*np.pi*13*t)))/SR)*env(len(t),.05,.4)*.05,.2+.3*q_) for q_ in range(3)]
    elif n=="glocke": [put(fx,x+j_*.5,ring(392,1.6,.12,((1,1),(2.0,.6),(2.4,.4),(3.0,.25)))) for j_ in range(2)]
    elif n=="tippen": [put(fx,x+j_*.115+r.uniform(0,.02),flt(nz(.03),[1500,7000],"band")*np.exp(-tt(.03)*150)*.35,.6) for j_ in range(7)]; put(fx,x+.85,ring(2100,.5,.07,((1,1),(2.7,.4))),.65)
    elif n=="wieher":
        t=tt(1.05); fr=(1150-620*(t/1.05))*(1+.13*np.sin(2*np.pi*(11+3*t)*t)); ph=2*np.pi*np.cumsum(fr)/SR; put(fx,x,flt(sum(np.sin(ph*h)/h for h in(1,2,3,4))*(.75+.25*np.sin(2*np.pi*12*t))+.35*nz(1.05),[500,5000],"band")*env(len(t),.05,.35)*.17); put(fx,x+1.0,flt(nz(.35),[150,900],"band")*(.5+.5*np.sign(np.sin(2*np.pi*24*tt(.35))))*env(int(.35*SR),.02,.15)*.5)
    elif n=="zisch": put(fx,x,flt(nz(1.3),[5000,12000],"band")*env(int(1.3*SR),.2,.3)*.05,.7)
    elif n=="rakete": t=tt(.6); put(fx,x,np.sin(2*np.pi*np.cumsum(900+2600*t)/SR)*env(len(t),.05,.1)*.035,.3); put(fx,x+.6,thud(.5),.3); put(fx,x+.62,flt(nz(.9),[2500,9000],"band")*(r.random(int(.9*SR))>.82)*np.exp(-tt(.9)*3)*.5,.3)
exec(z+ende)
