# final.py OUT VAR.. : gewaehlte Szenen zu einem Zeitplan verbinden
import sys,json,glob,os,numpy as np,soundfile as sf
WD=os.environ.get("WD","w14"); O=sys.argv[1]; V=sys.argv[2:]; os.makedirs(O+"/f/f",exist_ok=True); [os.remove(x) for x in glob.glob(O+"/f/*/*.png")+glob.glob(O+"/f/*.png")]
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); n=0; vo=[]; SR=48000; sc=[]
for v in V:
    T=json.load(open(f"{WD}/{v}/timing.json")); F=sorted(glob.glob(f"{WD}/{v}/f/f????.png")); o=n/12
    for i,p in enumerate(F): os.symlink(os.path.abspath(p),f"{O}/f/f{n+i:04d}.png")
    for k in("drill","snore","shots","lines","txt"): D[k]+=[[x[0]+o,x[1]+o]+x[2:] for x in T[k]]
    D["sfx"]+=[[a,t+o] for a,t in T["sfx"]]
    if T.get("povs"): D.setdefault("povs",[]).extend([x[0]+o,min(x[1],len(F)/12)+o-.02,x[2]] for x in T["povs"])
    elif T["pov"]: D.setdefault("povs",[]).append([T["pov"][0]+o,min(T["pov"][1],len(F)/12)+o-.02,T["pov"][2]])
    x=sf.read(f"{WD}/{v}/vo.wav")[0]; L=len(F)*SR//12; vo.append(np.pad(x,(0,max(0,L-len(x))))[:L]); n+=len(F); sc.append((v,round(o,2)))
d=n/12; D["dur"]=d; s=dict(sc); g=[t for v,t in sc]
b,e=[(q[0],q[1]) for q in D["shots"] if q[3].get("zoom") and q[3].get("motor")==0][-1]; D["mus"]=[["g",0,b,1,.5],["g",e,d,1,.5]]   # Stille vor dem letzten Kurwa
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); sf.write(O+"/vo.wav",np.concatenate(vo),SR); print(sc,round(d,2),n)
