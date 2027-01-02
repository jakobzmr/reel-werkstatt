# comp.py DIR OUT.mp4 OUT.jpg : Bilder + Schrift + Ton
import sys,json,glob,subprocess,random,math,os
from PIL import Image,ImageDraw,ImageFont
d,o,j=sys.argv[1:4]; W,H=720,1280; T=json.load(open(d+"/timing.json")); F=sorted(glob.glob(d+"/f/f????.png") or glob.glob(d+"/f/f/f????.png")); G=os.environ["GAME"]
def font(z): f=ImageFont.truetype(G+"/px.ttf",z); f.set_variation_by_axes([700]); return f
def wrap(D,s,f,w):
    L=[""]
    for q in s.split(): n=(L[-1]+" "+q).strip(); L=L[:-1]+[n] if D.textlength(n,font=f)<=w else L+[q]
    return "\n".join(L)
def put(im,s,y,z,ang=0,x=W/2,fill=(255,255,255)):
    f=font(z) if "2" not in s else ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",int(z*.8)); D=ImageDraw.Draw(im)   # die 2 der Pixelschrift sieht wie eine 8 aus
    if not ang: D.multiline_text((x,y),wrap(D,s,f,W*.86),font=f,fill=fill,stroke_width=max(4,z//9),stroke_fill=(0,0,0),anchor="mm",align="center",spacing=6); return
    l=Image.new("RGBA",(W,300),(0,0,0,0)); ImageDraw.Draw(l).text((W/2,150),s,font=f,fill=fill,stroke_width=max(5,z//8),stroke_fill=(0,0,0),anchor="mm"); l=l.rotate(ang,resample=0); im.paste(l,(int(x-W/2),int(y-150)),l)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","12","-i","-","-i",d+"/mix.wav","-r","24","-c:v","libx264","-preset","medium","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-af","loudnorm=I=-14:TP=-1.2","-ar","48000","-t",str(T["dur"]),"-movflags","+faststart",o],stdin=subprocess.PIPE)
def pov(im,s):   # Jahreszahl als eigenes Pixelschild, weil die 2 der Pixelschrift wie eine 8 aussieht
    if not (s[:4].isdigit() and s[4:5]=="|"): return put(im,s,150,46)
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",15); l=Image.new("L",(40,15),0); ImageDraw.Draw(l).text((20,7),s[:4],font=f,fill=255,anchor="mm"); l=l.point(lambda v:255 if v>110 else 0).resize((240,90),0)
    ImageDraw.Draw(im).rounded_rectangle((40,36,W-40,276),22,fill=(24,18,30),outline=(255,122,28),width=6)
    ImageDraw.Draw(im).rounded_rectangle((W//2-135,52,W//2+135,150),14,fill=(255,122,28),outline=(0,0,0),width=6); im.paste((255,255,255),(W//2-120,56),l); put(im,s[5:],210,42)
best=None
for i,q in enumerate(F):
    t=i/12; im=Image.open(q).convert("RGB").resize((W,H),Image.LANCZOS)
    if any(a_<=t<b_ for a_,b_ in T.get("sepia",[])): g_=im.convert("L"); im=Image.blend(im,Image.merge("RGB",[g_.point(lambda v,f_=f_:int(min(255,v*f_+c_))) for f_,c_ in((1.04,16),(.90,8),(.68,0))]),.62)
    for a_ in T.get("blitz",[]):   # weisser Blitz beim Zeitsprung, Mitte bei a_
        w_=1-abs(t-a_)/(.12 if t<a_ else .42)
        if w_>0: im=Image.blend(im,Image.new("RGB",im.size,(255,252,240)),min(1,w_*1.15))
    sh=next((q for q in T["shots"] if q[0]<=t+1e-6<q[1]),T["shots"][-1])
    for a_,b_,s_ in T["pov"]:
        if a_<=t<b_: pov(im,s_)
    for a,b,s in T["txt"]:
        if a<=t<b: r=random.Random(i); big=s[0]=="B" and s[1]=="O"; put(im,s,(380 if not big else 330)+r.randint(-9,9),104 if big else int(min(88,88*12.5/len(s))),r.choice([5,7,9]) ,W/2+r.randint(-10,10),(255,214,40))
    ce=lambda x:next((q[1] for q in T["shots"] if q[0]<=x<q[1]),1e9); c=next((l for l in T["lines"] if l[0]-.05<=t<=l[1]+.15 and t<ce(l[1]-.05)-.01),None)
    if c: put(im,c[3],int(H*.735),74 if c[2]=="X" else 50,0,W/2,{"W":(255,255,255),"M":(255,206,226),"O":(226,200,255),"J":(255,214,150),"K":(255,186,130),"R":(255,140,130),"S":(214,236,255),"D":(170,240,170),"C":(150,220,255),"H":(255,190,170),"L":(200,240,225),"N":(255,200,130),"X":(255,214,40),"B":(255,210,235),"G":(200,224,255),"P":(222,214,255)}.get(c[2],(240,240,240))); 
    if c and (best is None or abs(t-(c[0]+.4))<.06): best=im.copy()
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); (best or im).resize((360,640)).save(j,quality=82); print("ok",o,len(F))
