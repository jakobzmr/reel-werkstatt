# Gesichtspunkte aus Bild: lm.py bild.png -> bild.json
import sys,json
import mediapipe as mp
from mediapipe.tasks.python import vision as V
from mediapipe.tasks import python as P
D=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path="fl.task")))
t=[(c.start,c.end) for c in V.FaceLandmarksConnections.FACE_LANDMARKS_TESSELATION]
for f in sys.argv[1:]:
    im=mp.Image.create_from_file(f); r=D.detect(im)
    if not r.face_landmarks: print(f,"KEIN GESICHT"); continue
    p=[(l.x,l.y,l.z) for l in r.face_landmarks[0]]; json.dump({"w":im.width,"h":im.height,"p":p,"e":t},open(f[:-4]+".json","w")); xs=[q[0] for q in p]; ys=[q[1] for q in p]; print(f,len(p),[round(v,2) for v in(min(xs),max(xs),min(ys),max(ys))])
