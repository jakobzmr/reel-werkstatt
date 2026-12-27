# einzig.py EIN.wav AUS.wav FORMANT TONHOEHE(Halbtoene) MELODIE TEMPO RAU : macht aus einer Katalogstimme eine eigene
import sys,numpy as np,parselmouth as pm
from parselmouth.praat import call
i,o=sys.argv[1:3]; f,st,mel,dur,rau=map(float,sys.argv[3:8])
s=pm.Sound(i); p=s.to_pitch(None,70,350).selected_array["frequency"]; m=np.median(p[p>0])
r=call(s,"Change gender",70,350,f,m*2**(st/12),mel,dur)
x=r.values[0].copy()
if rau:   # Rauheit: leichte unregelmaessige Lautstaerke-Schwankung bei halber Stimmfrequenz + Saettigung
    t=np.arange(len(x))/r.sampling_frequency; g=np.random.default_rng(3); n=np.interp(t,np.arange(0,t[-1]+.05,.02),g.normal(0,1,int(t[-1]/.02)+4)[:len(np.arange(0,t[-1]+.05,.02))])
    e=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,"same")); e/=e.max()
    x=x*(1-rau*e*(.5+.5*np.sin(2*np.pi*(m*2**(st/12)/2)*t+1.5*n))); k=2.2; x=np.tanh(k*x/abs(x).max())/k
x/=abs(x).max()/.9; pm.Sound(x,r.sampling_frequency).save(o,"WAV"); print(o,round(m),"->",round(m*2**(st/12)))
