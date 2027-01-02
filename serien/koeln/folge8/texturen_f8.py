# texturen_f8.py ORDNER : Schilder, Himmel und Farben fuer "Der Schluessel steckt", alles selbst gezeichnet
import sys,os
q=open(os.path.dirname(os.path.abspath(__file__))+"/../auto/texturen_auto.py").read(); exec(q[:q.index("def seite(")].replace("sys.path.insert","#"))
for n,c in dict(s_koelsch=(238,184,62),s_schaum=(250,246,232),s_magenta=(206,40,120),s_sitz=(70,84,96),s_teer=(44,46,48),s_kunst=(58,60,64),s_gir1=(206,40,40),s_gir2=(244,206,60),s_gir3=(40,130,90),s_gir4=(60,110,190),s_schirm=(150,40,60)).items(): un(n,c)
def schild(t,n,w=420,h=110,bg=(250,246,232),fg=(190,28,32),rand=(28,84,54)):
    im=Image.new("RGB",(w,h),bg); d=D(im); d.rectangle([5,5,w-6,h-6],outline=rand,width=5); z=80; Z=t.split("\n")
    while max(d.textlength(x,font=FT(z)) for x in Z)>w-44 or z*1.15*len(Z)>h-22: z-=2
    [d.text((w/2,h/2+(i-(len(Z)-1)/2)*z*1.12),x,font=FT(z),fill=fg,anchor="mm") for i,x in enumerate(Z)]; im.save(f"t/{n}.png")
schild("STRASSENFEST","s_fest",640,120); schild("TEILE 1 BIS 47\nNICHT MISCHEN!","s_teile",360,170,(214,178,120),(40,36,30),(120,90,50)); schild("TELEFON","s_tel",360,80,(206,40,120),(255,255,255),(206,40,120)); schild("KIPPEN","s_kipp",200,240,(236,232,220),(190,28,32),(190,28,32)); schild("DOMBLICK\nDUFTBAUM","s_duft",160,150,(40,120,70),(250,246,232),(28,84,54))
im=Image.new("RGB",(16,256)); [im.paste(tuple(int(a+(b-a)*min(1,y/190)) for a,b in zip((58,52,104),(250,156,92))),(0,y,16,y+1)) for y in range(256)]; im.save("t/s_abend.png"); print("ok")
