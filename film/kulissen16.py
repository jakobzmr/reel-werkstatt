# Pruefhalle, Pruefer, Rost, Plakette
src=open("kulissen14.py").read(); exec(src[:src.index("# Asphalt mit Flicken")])
i=src.index("def schild("); exec(src[i:src.index('schild("d_bautafel"')])
from scipy import ndimage as nd
# Gesicht: Hintergrund mit der naechsten Hautfarbe fuellen
a=np.asarray(Image.open("pruefer.png").convert("RGB").resize((224,224),1)).astype(float); bg=np.median(a[:20,:20].reshape(-1,3),0); m=np.abs(a-bg).max(-1)>34; m=nd.binary_opening(m,iterations=2); m=nd.binary_fill_holes(m); m=nd.binary_erosion(m,iterations=2); idx=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); Image.fromarray(a[tuple(idx)].astype("uint8")).save("pruefer_lo.png")
# Kittel
GR=(70,88,104)
im=grund(GR,g=4,fl=((40,8),)); d=ImageDraw.Draw(im); d.polygon([(100,0),(156,0),(128,64)],fill=(206,216,228)); d.polygon([(120,8),(136,8),(134,70),(128,80),(122,70)],fill=(150,28,34)); d.line((128,64,128,256),fill=(44,56,68),width=3); d.line([(100,0),(128,66),(156,0)],fill=(44,56,68),width=4)
[d.ellipse((132,y,139,y+7),fill=(30,36,44)) for y in range(88,250,34)]; d.rectangle((146,92,222,132),fill=(60,76,92),outline=(44,56,68),width=2); d.rectangle((146,74,222,94),fill=W_,outline=K,width=2); d.text((184,84),"PRÜFER",font=F(17),fill=K,anchor="mm"); [d.line((x,98,x,120),fill=c,width=4) for x,c in((206,Ro),(213,Bl))]; sp(im,"torsoP")
sp(grund(GR,64,64,4,((20,8),)),"sleeveP"); sp(grund((44,48,56),64,64,4,((20,8),)),"pantsP")
# Schilder
schild("d_hu",(512,160),[(256,56,"HU - AU - AUA",62,W_),(256,118,"Prüfstelle Gnadenlos",36,Ge)],(20,70,130),W_)
schild("d_ruhe",(256,256),[(128,40,"Letzte Ruhe",34,W_),(128,86,"Opel 1994",28,Ge),(128,126,"Ford 1998",28,Ge),(128,166,"Golf 2001",28,Ge),(128,216,"Als nächstes: DU",26,Ro)],(30,32,40),W_)
schild("d_regel",(256,256),[(128,40,"Bestechung",36,Ro),(128,90,"nur mit",30,K),(128,140,"KUCHEN",50,Bl),(128,206,"Die Prüfstelle",24,K)],W_,Ro)
schild("d_warten",(256,128),[(128,40,"Wartezimmer",34,K),(128,90,"Taschentücher 2 Euro",19,Ro)],Ge)
schild("d_klima",(256,128),[(128,42,"KLIMA",62,W_),(128,98,"Stufe: Herbst",28,Ge)],Bl,W_)
schild("d_bier",(256,128),[(128,40,"ERSTE HILFE",36,Ro),(128,94,"20 x 0,5 Liter",28,K)],W_,Ro)
schild("d_block",(192,256),[(96,30,"MÄNGEL",38,Ro),(96,66,"[x] Auto",26,K),(96,98,"[x] Fahrer",26,K),(96,130,"[x] Chef",26,K),(96,162,"[x] Geruch",26,K),(96,210,"OH JE",44,Ro)],W_,K,5)
# Plakette
im=Image.new("RGB",(160,160),(246,146,30)); d=ImageDraw.Draw(im); d.ellipse((4,4,155,155),fill=(246,146,30),outline=K,width=6); d.ellipse((46,46,114,114),fill=(255,190,70),outline=K,width=3); d.text((80,80),"KUR",font=F(28),fill=K,anchor="mm")
for i_ in range(12): an=i_*.5236; d.text((80+54*np.sin(an),80-54*np.cos(an)),str(12 if i_==0 else i_),font=F(18),fill=K,anchor="mm")
sp(im,"d_plakette")
# Hallenboden, Wand, Tor
im=grund((132,136,140),g=6,fl=((50,16),(14,10))); d=ImageDraw.Draw(im); [riss(d,r.randint(0,255),r.randint(0,255),12,(96,98,104),2) for _ in range(5)]; d.ellipse((40,60,110,96),fill=(84,84,92)); d.ellipse((160,170,214,200),fill=(74,72,82)); [d.line((0,y,255,y),fill=(104,108,112),width=2) for y in(0,128)]; [d.line((x,0,x,255),fill=(104,108,112),width=2) for x in(0,128)]; sp(im,"d_halle")
im=grund((214,216,210),g=4,fl=((60,10),)); d=ImageDraw.Draw(im); d.rectangle((0,140,256,256),fill=(56,98,140)); d.rectangle((0,132,256,142),fill=Ge); [d.line((x,142,x,256),fill=(44,82,122),width=2) for x in range(0,256,32)]; [d.line((0,y,256,y),fill=(44,82,122),width=2) for y in(170,200,230)]; sp(im,"d_hallwand")
im=Image.new("RGB",(128,128),K); d=ImageDraw.Draw(im); [d.polygon([(x,0),(x+32,0),(x-96,128),(x-128,128)],fill=Ge) for x in range(0,320,64)]; sp(im,"d_warn")
# rostige Seite
im=Image.open("t/p_seite.png").convert("RGB"); w,h=im.size; x=np.asarray(im).astype(float); n1_=wolk(h,w,34,1.0); n2_=wolk(h,w,9,.5); q=n1_+n2_+np.linspace(-.9,.75,h)[:,None,None]*1.0; q=(q-q.mean())/q.std(); g=np.clip((q-.55)*3,0,1); ro_=np.array((150,74,28))+38*wolk(h,w,5,1.0)+R.normal(0,10,(h,w,1)); x=x*(1-g)+ro_*g; g2=np.clip((q-1.9)*6,0,1); x=x*(1-g2)+np.array((24,14,10))*g2
im=Image.fromarray(np.clip(x,0,255).astype("uint8")); d=ImageDraw.Draw(im); [(d.line((cx-26,cy-12,cx+26,cy+12),fill=(232,206,170),width=16),d.line((cx-26,cy+12,cx+26,cy-12),fill=(240,216,180),width=16)) for cx,cy in((560,250),(900,300))]; sp(im,"p_seiter")
c=Image.new("RGB",(1200,520)); X_=0
for i_,n in enumerate(("torsoP","d_hu","d_ruhe","d_regel","d_bier","d_block","d_plakette","d_hallwand","d_halle","d_warn","p_seiter")): q=Image.open("t/"+n+".png").convert("RGB"); q.thumbnail((195,250)); c.paste(q,(200*(i_%6),255*(i_//6)))
c.paste(Image.open("pruefer_lo.png"),(970,260)); c.save("../m/w14/_v.png")
