# hol.py ergebnis.txt name=session.. : ElevenLabs-Aufnahmen laden (Google-Ablage)
import sys,json,re,subprocess
t=open(sys.argv[1]).read(); t=t[t.index("{"):]; J=json.JSONDecoder().raw_decode(t)[0]
U={}
for g in J["generation_links"]:
    s=re.search(r"content_generation/([^/]+)/",g["download_url"]).group(1); U.setdefault(s,[]).append(g["fallback_download_url"])
print({k:v for k,v in J.items() if k in("all_completed","has_failures")})
for a in sys.argv[2:]:
    n,s=a.split("="); 
    for i,u in enumerate(U.get(s,[])):
        o=f"{n}{'' if i==0 else '_'+str(i)}.mp3"; r=subprocess.run(["curl","-sS","-f","-m","30","-o",o,u]); print(o,r.returncode)
