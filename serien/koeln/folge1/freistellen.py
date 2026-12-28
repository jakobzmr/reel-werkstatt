# freistellen.py SEG.tflite QUELLE ZIEL name.. : Hintergrund einfarbig machen (fuer den Umriss) und die Gesichtstextur nach aussen verlaengern, damit helle Haare nicht abgeschnitten werden
import sys,numpy as np,mediapipe as mp
from PIL import Image
from scipy.ndimage import distance_transform_edt,binary_fill_holes,label,gaussian_filter
from mediapipe.tasks.python import vision as V,BaseOptions
m,q,z=sys.argv[1:4]; S=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=m),output_confidence_masks=True,output_category_mask=False))
for n in sys.argv[4:]:
    r=S.segment(mp.Image.create_from_file(f"{q}/{n}.png")); a=np.asarray(Image.open(f"{q}/{n}.png").convert("RGB")); bg=np.squeeze(r.confidence_masks[0].numpy_view()); f=binary_fill_holes(gaussian_filter(bg,2)<.5); l,k=label(f); f=l==np.argmax(np.bincount(l.ravel())[1:])+1
    i=distance_transform_edt(~f,return_distances=False,return_indices=True); inn=distance_transform_edt(f)>5; j=distance_transform_edt(~inn,return_distances=False,return_indices=True)
    t=np.where(inn[...,None],a,a[j[0],j[1]]); Image.fromarray(t.astype("uint8")).resize((256,256),1).quantize(96,dither=0).convert("RGB").save(f"{z}/{n}_lo.png")
    d=np.where(f[...,None],a,np.array([0,0,255])); Image.fromarray(d.astype("uint8")).save(f"{z}/{n}.png"); print(n,round(f.mean(),2))
