# musik_x1.py (im Ordner mit timing.json und vo.wav): Schunkelwalzer und Geraeusche fuer "Koelsch us dem Hahn". Werkzeug aus folge1/musik_f1.py
import os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../folge1/musik_f1.py").read(); z='v=sf.read("vo.wav")[0]'; assert z in q; mitte,ende=q.split(z); exec(mitte)
def fluss(d,v): t=tt(d); return (flt(nz(d),[500,3500],"band")*(.7+.3*np.sin(2*np.pi*9*t+2*np.sin(2*np.pi*2.3*t)))+flt(nz(d),[180,500],"band")*.6)*env(len(t),.05,.08)*v
for n,x in T["sfx"]:
    if n=="zapf": put(fx,x,fluss(1.0,.16)); [put(fx,x+.1+q_*.09,np.sin(2*np.pi*np.cumsum(380+90*q_+700*tt(.05)/.05)/SR)*env(int(.05*SR),.004,.02)*.05) for q_ in range(9)]
    elif n=="ratsche": [put(fx,x+q_*.05,flt(nz(.05),[900,4500],"band")*np.exp(-tt(.05)*70)*.4) for q_ in range(6)]
    elif n=="sprueh": d=1.1; put(fx,x,flt(nz(d),[900,8000],"band")*env(int(d*SR),.015,.5)*.34); put(fx,x+.12,flt(nz(.3),[2500,9000],"band")*np.exp(-tt(.3)*11)*.3)
    elif n=="stoss": [put(fx,x+q_*.13,ring(2100+q_*330,.7,.09,((1,1),(1.52,.6),(2.7,.3))),.25+.17*q_) for q_ in range(4)]
for a,b,s,k in T["shots"]:   # Hahn laeuft leise weiter
    if s in("schmitz","party","zapfen","koebes","ende"): put(fx,a,fluss(b-a,.022),.65)
exec(z+ende)
