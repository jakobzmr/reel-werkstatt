import subprocess,numpy as np,soundfile as sf
SR=24000
def lade(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,"f4")
def teile(x,luecke):
    e=np.sqrt(np.convolve(x**2,np.ones(720)/720,"same")); on=np.where(e>.02*e.max())[0]; b=np.where(np.diff(on)>luecke*SR)[0]
    return [(int(a),int(z)) for a,z in zip([on[0],*on[b+1]],[*on[b],on[-1]])]
for f in("K2.mp3","F1.mp3","X1.wav"):
    x=lade(f); print(f,[(round(a/SR,2),round(z/SR,2)) for a,z in teile(x,.35)])
x=lade("X1.wav"); e=[round(float(np.sqrt((x[i:i+1200]**2).mean())),3) for i in range(int(1.2*SR),int(3.4*SR),1200)]; print([(round(1.2+i*.05,2),v) for i,v in enumerate(e)])
