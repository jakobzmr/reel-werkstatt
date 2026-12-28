# aelter.py EIN AUS.mp3 [TIEFER=.86] [TEMPO=.92] : Stimme aelter machen (tiefer, langsamer, leichtes Zittern, etwas Rauheit)
import sys,subprocess,os,numpy as np,soundfile as sf
i,o=sys.argv[1:3]; p=sys.argv[3] if len(sys.argv)>3 else ".86"; q=sys.argv[4] if len(sys.argv)>4 else ".92"; t=o+".tmp.wav"; R=np.random.default_rng(3)
subprocess.run(["ffmpeg","-v","error","-y","-i",i,"-af",f"rubberband=tempo={q}:pitch={p}:formant=preserved","-ac","1","-ar","48000","-c:a","pcm_f32le",t],check=True)
x,sr=sf.read(t); x=np.nan_to_num(x); n=len(x); T=np.arange(n)/sr
rau=np.interp(T,np.arange(0,T[-1]+.05,.02),R.normal(0,1,len(np.arange(0,T[-1]+.05,.02))))   # langsames Rauschen steuert Zittern
d=.00016*np.sin(2*np.pi*5.2*T+.5*rau)+.00005*rau; y=np.interp(T+d,T,x)*(1+.07*np.sin(2*np.pi*5.9*T)+.04*rau)
s=np.sign(y)*np.abs(y)**.9; y=.8*y+.2*s*np.abs(y).max()**.1   # leichte Saettigung
sf.write(t,(y/np.abs(y).max()*.9).astype("float32"),sr)
subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af","equalizer=f=300:t=q:w=1:g=2,highshelf=f=7500:g=-3,loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","160k",o],check=True); os.remove(t)
