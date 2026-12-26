import json,io,pyarrow.parquet as pq,soundfile as sf,numpy as np
R=json.load(open("i.json")); C={}
def get(f,i):
    t=C.setdefault(f,pq.read_table(f)); a=t.column("audio")[i].as_py(); return sf.read(io.BytesIO(a["bytes"]))
def mk(n,style,T):
    out=[]
    for q in T:
        r=next(r for r in R if r[2].startswith(style) and r[4].startswith(q)); x,sr=get(r[0],r[1]); x=x if x.ndim==1 else x.mean(1); out+=[x/np.abs(x).max()*.8,np.zeros(int(sr*.25))]
    y=np.concatenate(out); sf.write(n+".wav",y,sr); print(n,round(len(y)/sr,1))
mk("wut","angry",["Sie haben ein Auge","Auch der Linksau","Ene mene"])
mk("hess","Hessisch",["Wir sind hier, wir","Es geht um den t"])
mk("lall","drunk",["Wer stellt bei so","Man sollte eher"])
mk("lach","amused",["Sollten Sie Probleme","Was nun die"])
mk("ekel","disgusted",["Ist das eine Anspielung","Gönn mir doch","Es kann doch"])
mk("staun","surprised",["Seinen Prinzipien","Wer ist der bed","Sie können das u"])
