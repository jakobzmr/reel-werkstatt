import sys; sys.argv=["x"]; src=open("schnitt.py").read().split("for f in(")[0]; exec(src)
T={"K1B":("K2.mp3",0,2.97),"K2B":("K2.mp3",4.3,6.5),"K5C":("K2.mp3",7.7,11.05),"K6A":("K2.mp3",12.3,16.1),"M3C":("X1.wav",0,1.925),"F1":("F1.mp3",.03,1.47),"F3":("F1.mp3",2.35,4.5)}
for n,(f,a,b) in T.items():
    x=lade(f)[int(a*SR):int(b*SR)].copy(); k=int(.02*SR); x[-k:]*=np.linspace(1,0,k); x*=.8/abs(x).max(); sf.write(f"r3/{n}.wav",x,SR)
