# comp.py DIR OUT.mp4 OUT.jpg : Bilder + Schrift + Ton
import sys,json,glob,subprocess,random,math,os
from PIL import Image,ImageDraw,ImageFont
d,o,j=sys.argv[1:4]; W,H=1080,1920; T=json.load(open(d+"/timing.json")); F=sorted(glob.glob(d+"/f/f????.png") or glob.glob(d+"/f/f/f????.png")); G=os.environ["GAME"]
def font(z): return ImageFont.truetype(G+"/px8.ttf",z)
def wrap(D,s,f,w):
    L=[""]
    for q in s.split(): n=(L[-1]+" "+q).strip(); L=L[:-1]+[n] if D.textlength(n,font=f)<=w else L+[q]
    return "\n".join(L)
def put(im,s,y,z,ang=0,x=W/2,fill=(255,255,255)):
    f=font(z); D=ImageDraw.Draw(im)
    if not ang: D.multiline_text((x,y),wrap(D,s,f,W*.86),font=f,fill=fill,stroke_width=max(4,z//9),stroke_fill=(0,0,0),anchor="mm",align="center",spacing=9); return
    l=Image.new("RGBA",(W,300),(0,0,0,0)); ImageDraw.Draw(l).text((W/2,150),s,font=f,fill=fill,stroke_width=max(5,z//8),stroke_fill=(0,0,0),anchor="mm"); l=l.rotate(ang,resample=0); im.paste(l,(int(x-W/2),int(y-150)),l)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","12","-i","-","-i",d+"/mix.wav","-r","24","-c:v","libx264","-preset","medium","-crf",os.environ.get("CRF","24"),"-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-af","loudnorm=I=-14:TP=-1.2","-ar","48000","-t",str(T["dur"]),"-movflags","+faststart",o],stdin=subprocess.PIPE)
from papier import zeichne
def pov(im,s):   # Jahreszahl als eigenes Pixelschild, weil die 2 der Pixelschrift wie eine 8 aussieht
    if not s.startswith("2003|"): return put(im,s,225,66)
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",15); l=Image.new("L",(40,15),0); ImageDraw.Draw(l).text((20,7),"2003",font=f,fill=255,anchor="mm"); l=l.point(lambda v:255 if v>110 else 0).resize((240,90),0)
    ImageDraw.Draw(im).rounded_rectangle((W//2-135,52,W//2+135,150),14,fill=(255,122,28),outline=(0,0,0),width=6); im.paste((255,255,255),(W//2-120,56),l); put(im,s[5:],210,42)
best=None
for i,q in enumerate(F):
    t=i/12; im=Image.open(q).convert("RGB").resize((W,H),Image.NEAREST)
    sh=next((q for q in T["shots"] if q[0]<=t+1e-6<q[1]),T["shots"][-1])
    if sh[2] in("blatt","zeitung","bogen","rechnung"): im=zeichne(im,sh[2],t-sh[0],sh[3])
    for a_,b_,s_ in T.get("povs") or ([T["pov"]] if T["pov"] else []):
        if a_<=t<b_: pov(im,s_)
    for a,b,s in T["txt"]:
        if a<=t<b: r=random.Random(i); big=s[0]=="B" and s[1]=="O"; put(im,s,(380 if not big else 330)+r.randint(-9,9),104 if big else 88,r.choice([5,7,9]) ,W/2+r.randint(-10,10),(255,214,40))
    for a,b in T["snore"]:
        if a<=t<b+.1:
            for k in range(3):
                y=(t-a)*150-k*45
                if y>0: put(im,"Z",470-y,44+k*14,8+k*4,470+k*52+12*math.sin(t*5+k),(255,255,255))
    ce=lambda x:next((q[1] for q in T["shots"] if q[0]<=x<q[1]),1e9); c=next((l for l in T["lines"] if l[0]-.05<=t<=l[1]+.15 and t<ce(l[1]-.05)-.01),None)
    if c: put(im,c[3],int(H*(.90 if sh[3].get("h")==2 and sh[2]=="lady" else .70)),74,0,W/2,{"K":(255,255,255),"M":(255,236,120),"F":(236,200,255),"Z":(150,220,255),"P":(255,176,110)}[c[2]]); 
    if c and (best is None or abs(t-(c[0]+.4))<.06): best=im.copy()
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); (best or im).resize((540,960),0).save(j,quality=82); print("ok",o,len(F))
