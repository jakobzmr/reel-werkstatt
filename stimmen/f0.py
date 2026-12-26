import sys,numpy as np,soundfile as sf
for o in sys.argv[1:]:
    x,sr=sf.read(o+".wav"); f=[]
    for i in range(0,len(x)-2048,1024):
        w=x[i:i+2048]
        if w.std()<.5*x.std(): continue
        c=np.correlate(w,w,"full")[2047:]; k=60+c[60:400].argmax()
        if c[k]>.45*c[0]: f.append(sr/k)
    print(o,np.percentile(f,[10,50,90]).round())
