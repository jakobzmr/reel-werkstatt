# grobe Spieltexturen malen
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, os
R=np.random.default_rng(3); B="../b/tex/"
def noise(im,a=14,b=3):
    x=np.asarray(im.convert("RGB")).astype(float); h,w=x.shape[:2]; n=R.normal(0,a,(h,w,1)); l=np.asarray(Image.fromarray((R.random((max(2,h//16),max(2,w//16)))*255).astype("uint8")).resize((w,h),3)).astype(float)[...,None]-128
    return Image.fromarray(np.clip(x+n+l*b/14,0,255).astype("uint8"))
def sv(im,n): im.convert("RGB").save("t/"+n+".png")
def ph(src,n,s=128,tint=None,g=1,crop=None):
    im=Image.open(B+src+"_diff.jpg").convert("RGB")
    if crop: im=im.crop(crop)
    im=im.resize((s,s),1); x=np.asarray(im).astype(float)
    if tint: l=x.mean(2,keepdims=True); l=l/l.mean(); x=l**g*np.array(tint)
    sv(Image.fromarray(np.clip(x,0,255).astype("uint8")),n)
ph("denim_fabric","denim",128,(54,92,62),1.3); ph("cotton_jersey","grey",128,(196,192,180),1.2); ph("oak_wood_planks","oak"); ph("kitchen_wood","floor",256); ph("plywood","ply"); ph("long_white_tiles","tiles",128,(150,196,190),1.2); ph("painted_plaster_wall","wall",128,(214,186,132),1.5); ph("painted_plaster_wall","ceil",64,(190,184,172),1.2); ph("metal_plate","steel",64); ph("denim_fabric","pantsK",128,(74,76,82),1.3)
def plaid(w,h,c,d,l):
    x=np.zeros((h,w,3))+c; yy,xx=np.mgrid[:h,:w]; x[(xx%16)<6]=d; m=(yy%16)<6; x[m]=(x[m]+np.array(d))/2; x[(xx%16)==11]=l; x[(yy%16)==11]=(x[(yy%16)==11]+np.array(l))/2; return Image.fromarray(x.astype("uint8"))
sv(noise(plaid(64,64,(140,38,32),(78,20,22),(206,170,140)),8),"shirtK")
def torsoK():
    w,h=256,256; im=noise(Image.new("RGB",(w,h),(206,224,30)),13,4); d=ImageDraw.Draw(im); pl=Image.open("t/shirtK.png").resize((64,64)); T=Image.new("RGB",(w,h)); [T.paste(pl,(a,b)) for a in range(0,w,64) for b in range(0,h,64)]
    m=Image.new("L",(w,h)); ImageDraw.Draw(m).polygon([(98,0),(158,0),(131,96),(131,256),(125,256),(125,96)],fill=255); im.paste(T,(0,0),m); d.line([(98,0),(125,96),(125,256)],fill=(90,96,10),width=2); d.line([(158,0),(131,96),(131,256)],fill=(90,96,10),width=2)
    for y in (130,186):
        for a,b in((0,124),(133,256)): d.rectangle([a,y,b,y+17],fill=(226,228,222)); d.line([(a,y),(b,y)],fill=(96,100,20)); d.line([(a,y+17),(b,y+17)],fill=(96,100,20)); [d.line([(k,y+1),(k,y+16)],fill=(182,184,166)) for k in range(a,b,5)]
    for x in(70,180): d.rectangle([x,0,x+13,130],fill=(226,228,222)); d.rectangle([x,0,x+13,130],outline=(96,100,20))
    d.rectangle([164,96,206,124],outline=(100,106,14),width=2); d.rectangle([168,82,172,110],fill=(230,200,40)); d.ellipse([60,205,86,222],fill=(168,176,40)); return im
sv(torsoK(),"torsoK")
def torsoM():
    w,h=256,256; g=Image.open("t/grey.png").resize((256,256),0); im=noise(g,6,3); d=ImageDraw.Draw(im); de=Image.open("t/denim.png"); T=Image.new("RGB",(w,h)); [T.paste(de,(a,b)) for a in(0,128) for b in(0,128)]
    m=Image.new("L",(w,h)); e=ImageDraw.Draw(m); e.rectangle([0,176,w,h],fill=255); e.rectangle([92,92,164,h],fill=255); e.rectangle([92,0,105,95],fill=255); e.rectangle([151,0,164,95],fill=255); e.rectangle([14,0,26,180],fill=255); e.rectangle([230,0,242,180],fill=255); im.paste(T,(0,0),m)
    s=(214,160,60); d.rectangle([94,94,162,254],outline=s); d.rectangle([110,116,146,152],outline=s); d.line([(0,178),(92,178)],fill=s); d.line([(164,178),(256,178)],fill=s); [d.rectangle([x,88,x+9,97],fill=(200,190,150)) for x in(94,153)]; d.rectangle([134,100,138,126],fill=(224,70,30))
    for x,y,r in((120,200,14),(150,225,9),(60,120,10),(180,60,8),(118,60,9)): d.ellipse([x-r,y-r*.6,x+r,y+r*.6],fill=(176,170,158))
    return noise(im,6,2)
sv(torsoM(),"torsoM")
def front():
    im=noise(Image.new("RGB",(64,96),(222,216,200)),5,2); d=ImageDraw.Draw(im); d.rectangle([0,0,63,95],outline=(96,88,76)); d.rectangle([10,12,53,83],outline=(168,160,144)); d.rectangle([11,13,54,84],outline=(240,236,224)); d.rectangle([24,4,40,7],fill=(120,100,66)); return im
sv(front(),"front")
sv(noise(Image.new("RGB",(64,64),(92,56,34)),16,4),"boot"); sv(noise(Image.new("RGB",(64,64),(232,232,226)),6,2),"helm"); sv(noise(Image.new("RGB",(32,32),(26,24,22)),10,2),"dark"); sv(noise(Image.new("RGB",(64,64),(176,36,26)),10,2),"red"); sv(noise(Image.new("RGB",(32,32),(226,226,220)),6),"white"); sv(noise(Image.new("RGB",(32,32),(20,118,116)),9),"teal"); sv(noise(Image.new("RGB",(32,32),(232,178,30)),9),"yel")
def win():
    im=Image.new("RGB",(128,128),(150,190,214)); d=ImageDraw.Draw(im)
    for y in range(128): d.line([(0,y),(128,y)],fill=(140+y//2,176+y//3,206))
    d.rectangle([8,84,54,128],fill=(128,112,102)); [d.rectangle([x,y,x+7,y+9],fill=(60,66,78)) for x in(14,28,42) for y in(90,108)]; o=(214,150,30); d.line([(88,128),(88,22)],fill=o,width=4); d.line([(30,30),(122,30)],fill=o,width=3); d.line([(88,14),(40,30)],fill=o); d.line([(88,14),(118,30)],fill=o); d.line([(48,30),(48,62)],fill=(50,50,50)); d.rectangle([41,62,55,72],fill=(166,70,50))
    d.rectangle([0,0,127,127],outline=(236,236,230),width=7); d.rectangle([61,0,66,127],fill=(236,236,230)); return noise(im,5,2)
sv(win(),"win")
def door():
    im=Image.open("t/oak.png").resize((64,128),0); d=ImageDraw.Draw(im); [d.rectangle(r,outline=(70,42,22),width=2) for r in((10,10,53,56),(10,68,53,118))]; d.rectangle([54,62,59,66],fill=(214,190,90)); return im
sv(door(),"door")
def hand(c): return noise(Image.new("RGB",(32,32),c),9,3)
sv(hand((206,146,116)),"handK"); sv(hand((196,142,112)),"handM")
def torsoF():
    w,h=256,256; im=noise(Image.new("RGB",(w,h),(112,66,138)),12,4); d=ImageDraw.Draw(im); [d.line([(x,0),(x,h)],fill=(96,54,120)) for x in range(0,w,6)]; d.polygon([(100,0),(156,0),(128,60)],fill=(236,226,210)); d.line([(128,60),(128,h)],fill=(70,36,90),width=3); [d.ellipse([124,y,132,y+8],fill=(230,200,120)) for y in range(76,250,34)]
    for k in range(9): a=np.pi*k/8; x=128+22*np.cos(a); y=10+22*np.sin(a); d.ellipse([x-4,y-4,x+4,y+4],fill=(244,240,228),outline=(180,170,150))
    return im
sv(torsoF(),"torsoF"); sv(noise(Image.new("RGB",(64,64),(112,66,138)),12,4),"sleeveF"); sv(noise(Image.new("RGB",(64,64),(86,78,74)),9,3),"skirtF"); sv(hand((222,176,152)),"handF"); sv(noise(Image.new("RGB",(32,32),(214,60,48)),6),"beule")
def tuer():
    im=Image.open("t/door.png").copy(); d=ImageDraw.Draw(im); d.rectangle([17,24,46,38],fill=(240,240,232),outline=(40,40,40)); 
    from PIL import ImageFont
    d.text((20,26),"KÜCHE",fill=(200,30,20),font=ImageFont.truetype("px.ttf",9)); return im
sv(tuer(),"tuer"); ph("painted_plaster_wall","hallw",128,(150,180,186),1.4)
def buero():
    im=Image.open("t/door.png").copy(); d=ImageDraw.Draw(im); from PIL import ImageFont
    d.rectangle([17,24,46,38],fill=(240,240,232),outline=(40,40,40)); d.text((21,26),"BÜRO",fill=(30,30,40),font=ImageFont.truetype("px.ttf",9)); return im
sv(buero(),"buero"); sv(noise(Image.new("RGB",(32,32),(150,62,44)),10,3),"wurst"); sv(noise(Image.new("RGB",(32,32),(226,196,150)),6),"brot")
def muetze():
    im=Image.new("RGB",(64,64),(236,232,222)); d=ImageDraw.Draw(im); [d.rectangle([0,y,64,y+7],fill=(60,96,170)) for y in range(0,64,16)]; return noise(im,8,2)
sv(muetze(),"muetze"); sv(noise(Image.new("RGB",(64,64),(214,220,236)),6,4),"kissen")
def foto_():
    im=Image.new("RGB",(48,48),(240,238,230)); m=Image.open("krause.png").convert("RGB").resize((40,40)); im.paste(m,(4,3)); return im
sv(foto_(),"foto")
def hoch():
    im=noise(Image.new("RGB",(64,192),(222,216,200)),5,2); d=ImageDraw.Draw(im); d.rectangle([0,0,63,191],outline=(96,88,76)); d.rectangle([9,10,54,181],outline=(168,160,144)); d.rectangle([10,11,55,182],outline=(240,236,224)); return im
sv(hoch(),"hoch")
sv(noise(Image.new("RGB",(32,32),(150,152,158)),8,2),"band"); sv(noise(Image.new("RGB",(32,32),(232,190,84)),16,3),"schaum")
def schild():
    from PIL import ImageFont
    im=Image.new("RGB",(128,64),(250,214,40)); d=ImageDraw.Draw(im); d.rectangle([1,1,126,62],outline=(30,26,20),width=2); im.paste(Image.open("krause.png").convert("RGB").resize((34,40)),(6,12)); f=lambda z:ImageFont.truetype("px.ttf",z)
    d.text((46,10),"KRAUSE",fill=(30,26,20),font=f(19)); d.text((46,31),"KÜCHENBAU",fill=(190,30,20),font=f(13)); d.text((46,46),"mit Garantie",fill=(30,26,20),font=f(11)); return im
sv(schild(),"schild")
