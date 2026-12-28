# raucher.py EIN AUS.mp3 [RAU=.5] [TIEFER=.84] [TEMPO=.95] [HAUCH=0] : Raucherstimme (Knarren auf halber Tonhoehe, unruhige Stimmlippen, kaum Zittern; HAUCH=0 rauscht nicht)
import sys,subprocess,os,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
i,o=sys.argv[1:3]; g,p,q,hauch=[float(sys.argv[k]) if len(sys.argv)>k else d for k,d in((3,.5),(4,.84),(5,.95),(6,0.))]; t=o+".tmp.wav"; R=np.random.default_rng(5)
subprocess.run(["ffmpeg","-v","error","-y","-i",i,"-af",f"rubberband=tempo={q}:pitch={p}:formant=preserved,afftdn=nr=18:nf=-45:tn=1","-ac","1","-ar","48000","-c:a","pcm_f32le",t],check=True)
x,sr=sf.read(t); x=np.nan_to_num(x); x/=np.abs(x).max(); T=np.arange(len(x))/sr
f,v,_=librosa.pyin(librosa.resample(x,orig_sr=sr,target_sr=16000),fmin=55,fmax=380,sr=16000,hop_length=256); k=np.arange(len(f))*256/16000; ok=v&~np.isnan(f)
F=np.interp(T,k[ok],f[ok]); V=np.convolve(np.interp(T,k,ok.astype(float)),np.ones(960)/960,"same")
def lang(hz): u=np.arange(0,T[-1]+1/hz,1/hz); return np.interp(T,u,R.normal(0,1,len(u)))
ph=np.cumsum(2*np.pi*F/2*(1+.02*lang(40)))/sr; m=np.clip(.75+.35*lang(6),.2,1.2)   # Rauheit schwankt, klingt sonst nach Maschine
knarr=1-g*.62*V*m*(.5+.5*np.sin(ph))**1.5+g*(.03+.07*hauch)*V*lang(45); y=np.interp(T+g*.00004*V*lang(45),T,x)*knarr
e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same")); h=sosfilt(butter(4,[1200,6500],"band",fs=sr,output="sos"),R.normal(0,1,len(x))); y=y+h/h.std()*e*V*g*.16*hauch
y=np.tanh(1.6*y)/np.tanh(1.6); ru=np.convolve((e>.012).astype(float),np.ones(3600)/3600,'same').clip(0,1); y=y*(.04+.96*np.minimum(1,ru*2))   # Pausen still
sf.write(t,(y/np.abs(y).max()*.9).astype("float32"),sr)
subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af","equalizer=f=220:t=q:w=1:g=2.5,equalizer=f=2600:t=q:w=1.2:g=1.5,highshelf=f=7000:g=-6,loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","160k",o],check=True); os.remove(t)
