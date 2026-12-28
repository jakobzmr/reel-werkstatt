# natuerlich.py EIN AUS.mp3 [HOEHE=.95] [TEMPO=.95] [RAU=0] : Stimme aelter und tiefer, ohne Rechenklang. Die Hoehe wird wie bei einem langsamer laufenden Tonband gesenkt
# (Klang und Tonhoehe zusammen, keine Phasentricks), der Rest des Tempos per atempo. RAU = leichte, unregelmaessige Uebersteuerung statt gleichmaessigem Knarren
import sys,subprocess,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
i,o=sys.argv[1:3]; p,q,g=[float(sys.argv[k]) if len(sys.argv)>k else d for k,d in((3,.95),(4,.95),(5,0.))]; t=o+".tmp.wav"; A=f"aresample=48000,asetrate={int(48000*p)},aresample=48000:resampler=soxr" if 0 else f"aresample=48000,asetrate={int(48000*p)},aresample=48000"
if abs(q/p-1)>.002: A+=f",atempo={q/p:.5f}"
subprocess.run(["ffmpeg","-v","error","-y","-i",i,"-af",A,"-ac","1","-c:a","pcm_f32le",t],check=True); x,sr=sf.read(t); x=x/np.abs(x).max()
if g:
    R=np.random.default_rng(5); n=len(x); u=np.interp(np.arange(n),np.arange(0,n+sr//7,sr//7),np.clip(R.normal(.6,.35,len(np.arange(0,n+sr//7,sr//7))),0,1.2)); b=sosfiltfilt(butter(2,[250,2600],"band",fs=sr,output="sos"),x); e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,"same"))+1e-3
    d=np.tanh(b/e*2.2)*e*.7; d=sosfilt(butter(2,[500,4200],"band",fs=sr,output="sos"),d); x=x*(1-.25*g)+d*g*u
sf.write(t,(x/np.abs(x).max()*.9).astype("float32"),sr)
subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af","highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=1,highshelf=f=8000:g=-2,loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","192k",o],check=True); os.remove(t)
