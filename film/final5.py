# final.py OUT VAR.. : gewaehlte Szenen zu einem Zeitplan verbinden
import sys,json,glob,os,numpy as np,soundfile as sf
WD=os.environ.get("WD","w"); O=sys.argv[1]; V=sys.argv[2:]; os.makedirs(O+"/f/f",exist_ok=True); [os.remove(x) for x in glob.glob(O+"/f/*/*.png")+glob.glob(O+"/f/*.png")]
D=dict(mus=[],drill=[],snore=[],sfx=[],shots=[],lines=[],pov=None,txt=[]); n=0; vo=[]; SR=48000; sc=[]
for v in V:
    T=json.load(open(f"{WD}/{v}/timing.json")); F=sorted(glob.glob(f"{WD}/{v}/f/f????.png")); o=n/12
    for i,p in enumerate(F): os.symlink(os.path.abspath(p),f"{O}/f/f{n+i:04d}.png")
    for k in("drill","snore","shots","lines","txt"): D[k]+=[[x[0]+o,x[1]+o]+x[2:] for x in T[k]]
    D["sfx"]+=[[a,t+o] for a,t in T["sfx"]]
    if T["pov"]: D.setdefault("povs",[]).append([T["pov"][0]+o,min(T["pov"][1],99 if v=="1B" else len(F)/12)+o,T["pov"][2]])
    x=sf.read(f"{WD}/{v}/vo.wav")[0]; L=len(F)*SR//12; vo.append(np.pad(x,(0,max(0,L-len(x))))[:L]); n+=len(F); sc.append((v,round(o,2)))
d=n/12; D["dur"]=d; s=dict(sc); g=[t for v,t in sc]
i,j=map(int,os.environ.get("STILL","4,6").split(",")); D["mus"]=[["g",0,g[i],1,.5],["g",g[j]+.1,d,1,.5]]   # STILL=i,j: Stille von Szene i bis j (ab 0)
json.dump(D,open(O+"/timing.json","w"),ensure_ascii=False); sf.write(O+"/vo.wav",np.concatenate(vo),SR); print(sc,round(d,2),n)
