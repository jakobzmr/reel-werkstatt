# musik_f8.py (im Ordner mit timing.json und vo.wav): Schunkelwalzer und Geraeusche fuer "Der Schluessel steckt". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); z='v=sf.read("vo.wav")[0]'; assert z in q; mitte,ende=q.split(z); exec(mitte)
for n,x in T["sfx"]:
    if n=="krach":
        put(fx,x,thud(1.1)); put(fx,x,flt(nz(.5),[300,5000],"band")*np.exp(-tt(.5)*9)*.75); put(fx,x,ring(190,.9,.22,((1,1),(2.3,.6),(3.7,.4))))
        for q_ in range(9): y=x+.04+r.uniform(0,.45); put(fx,y,flt(nz(.06),[900+300*q_,5000],"band")*np.exp(-tt(.06)*60)*.45,r.uniform(.2,.8))   # Splitter
    elif n=="knirsch": put(fx,x,creak(.55,.34)); put(fx,x,flt(nz(.5),200)*env(int(.5*SR),.2,.05)*.9)
    elif n=="riesel": d=1.6; put(fx,x,flt(nz(d),[2500,9000],"band")*env(int(d*SR),.3,.6)*(.4+.6*(r.random(int(d*SR))>.6))*.05,.6)
    elif n=="pfeif": t=tt(.55); put(fx,x,np.sin(2*np.pi*np.cumsum(1500-1500*t)/SR)*env(len(t),.03,.12)*.10)
    elif n=="platsch": d=.8; put(fx,x,flt(nz(d),[400,5000],"band")*np.exp(-tt(d)*6)*.45)
    elif n=="welle": d=1.5; [put(fx,x,flt(nz(d),[250,6000],"band")*env(int(d*SR),.06,.9)*np.exp(-tt(d)*1.4)*.40,w) for w in(.25,.75)]; put(fx,x,flt(nz(d),300)*env(int(d*SR),.05,.8)*.8)
    elif n=="hupe": d=.24; t=tt(d); put(fx,x,np.tanh(2.2*(np.sin(2*np.pi*415*t)+np.sin(2*np.pi*523*t)+.4*np.sin(2*np.pi*830*t)))*env(len(t),.01,.03)*.13)   # Alarmanlage
    elif n=="rumms": put(fx,x,thud(.9)); put(fx,x+.03,flt(nz(.08),[700,4000],"band")*np.exp(-tt(.08)*50)*.5); put(fx,x+.34,flt(nz(.04),[1800,7000],"band")*np.exp(-tt(.04)*90)*.6)   # Tuer faellt zu, Schloss klickt
    elif n=="tropfen": [put(fx,x+q_*.27,np.sin(2*np.pi*np.cumsum(700+130*(q_%3)+2600*tt(.07))/SR)*env(int(.07*SR),.003,.05)*.09,.25+.12*q_) for q_ in range(5)]
exec(z+ende)
