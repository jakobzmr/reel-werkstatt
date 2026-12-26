import pyarrow.parquet as pq,glob,collections,json
R=[]
for f in sorted(glob.glob("*.parquet")):
    t=pq.read_table(f,columns=["id","style","text","durationSeconds"]).to_pylist()
    for i,r in enumerate(t): R.append((f,i,r["style"],round(float(r["durationSeconds"]),1),r["text"]))
print(collections.Counter(r[2] for r in R)); json.dump(R,open("i.json","w"))
import random; random.seed(1)
for s in sorted({r[2] for r in R}): print("##",s); [print(r[3],r[4]) for r in random.sample([q for q in R if q[2]==s and q[3]>(3.2 if s!="Hessisch" else 6)] or [q for q in R if q[2]==s],5)]
