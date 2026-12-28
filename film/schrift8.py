# zeichnet schlecht lesbare Zeichen neu: px7.ttf -> px8.ttf
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
D=os.path.dirname(os.path.abspath(__file__))+"/"; f=TTFont(D+"px7.ttf"); c=f.getBestCmap(); g=f["glyf"]
L,R,B,T=61,542,-11,638; v=127
o=lambda a,b:(a,T-v,b,T); u=lambda a,b:(a,B,b,B+v); m=lambda a,b:(a,250,b,377); l=lambda a,b:(L,a,L+v,b); r=lambda a,b:(R-v,a,R,b)
dia=[(370,390,R,T-v),(270,300,440,400),(165,205,340,310),(L,B+v,250,215)]
Q={"3":[o(L,470),m(190,470),u(L,470),r(345,567),r(60,282)],"Z":[o(L,R),u(L,R)]+dia,"2":[o(130,470),l(430,567),r(390,567),u(L,R)]+dia[1:]+[(370,360,R,420)],
"C":[o(130,R),l(60,567),u(130,R)],"G":[o(130,R),l(60,567),u(130,470),r(60,350),(300,230,R,350)],"T":[o(L,R),(238,B,365,T)],
"S":[o(130,R),l(345,567),m(130,470),r(60,282),u(L,470)],"5":[o(L,R),l(250,T),m(L,470),r(60,282),u(L,470)],"E":[l(B,T),o(L,R),m(L,470),u(L,R)],"J":[r(60,T),u(130,470),l(60,200)]}
for x,q in Q.items():
    p=TTGlyphPen(None)
    for a,b,e,h in q: p.moveTo((a,b)); p.lineTo((a,h)); p.lineTo((e,h)); p.lineTo((e,b)); p.closePath()
    n=c[ord(x)]; g[n]=p.glyph(); f["hmtx"][n]=(603,61)
f.save(D+"px8.ttf")
