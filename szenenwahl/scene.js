const PI=Math.PI,S=Math.sin,C=Math.cos,INK='#22191a';let g;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,ez=k=>{k=cl(k);return k*k*(3-2*k)},back=k=>{k=cl(k);const c=1.9;return 1+(c+1)*(k-1)**3+c*(k-1)**2},rnd=i=>{const x=S(i*127.1+11.7)*43758.5;return x-Math.floor(x)};
function lin(a,b,c,d,...s){const q=g.createLinearGradient(a,b,c,d);s.forEach((x,i)=>q.addColorStop(i/(s.length-1),x));return q}
function path(d,f=0,s=INK,w=8){const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s&&w){g.strokeStyle=s;g.lineWidth=w;g.lineJoin=g.lineCap='round';g.stroke(p)}}
function circ(x,y,r,f,s=INK,w=6,ry){g.beginPath();g.ellipse(x,y,Math.max(r,.1),Math.max(ry??r,.1),0,0,7);if(f){g.fillStyle=f;g.fill()}if(s&&w){g.strokeStyle=s;g.lineWidth=w;g.stroke()}}
function box(x,y,w,h,r,f,s=INK,lw=7){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function at(x,y,s,r,f){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()}
function limb(d,c,w){path(d,0,INK,w+14);path(d,0,c,w)}
function glow(x,y,r,c,o){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${c},${o})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)}
const blink=(t,s)=>{const p=(t*.31+s)%1;return p>.96?1:0};
// ---------- Figuren ----------
const KR={skin:['#f6b48e','#dd8a66'],w:1.1,b:360,shirt:'#5c86b8',vest:'#ff7a1c',helm:1,mo:'#8d8a88',brow:'#7d7a78',nose:50,ch:.8};
const MA={skin:['#f4c39c','#df9c74'],w:.96,b:290,shirt:'#d9dde2',over:'#2f5fa8',hair:'#8a5f35',stub:'#8a6a4c',mo2:'#7d542d',brow:'#6d4726',nose:42,ch:.5,pencil:1};
const FS={skin:['#fbd3bb','#eeb092'],w:.86,b:235,coat:'#3f8f7a',bob:'#d8d6dc',brow:'#a9a4ae',nose:26,ch:.6,specs:1,fem:1};
function mouth(P,m,o){const y=P.fem?112:122;if(m>.07){const w=P.fem?30:44,h=8+m*56;g.save();g.beginPath();g.ellipse(0,y+h*.25,w*(1-.15*m),h*.62,0,0,7);g.fillStyle='#571a1c';g.fill();g.lineWidth=7;g.strokeStyle=INK;g.stroke();g.clip();g.fillStyle='#fff';g.fillRect(-w,y-h*.5,2*w,h*.28+3);circ(0,y+h*.72,w*.7,'#e0666a',0,0,h*.34);g.restore()}
 else if(o.smile)path(`M-44 ${y-8} Q0 ${y+34} 44 ${y-8}`,0,INK,8);else if(o.frown)path(`M-38 ${y+12} Q0 ${y-14} 38 ${y+12}`,0,INK,8);else path(`M-34 ${y} Q0 ${y+8} 34 ${y}`,0,INK,8)}
function head(P,o){const t=o.t,m=o.m||0;g.save();g.scale(P.w,1);
 if(P.bob)path('M-190 130 Q-226 -196 0 -216 Q226 -196 190 130 Q150 150 116 126 V-60 H-116 V126 Q-150 150 -190 130Z',P.bob);
 else for(const k of[-1,1]){circ(k*176,14,34,P.skin[0]);path(`M${k*180} 0 q${k*12} 14 0 28`,0,INK,5)}
 path('M-170 -60 Q-188 96 -122 164 Q0 234 122 164 Q188 96 170 -60 Q146 -176 0 -176 Q-146 -176 -170 -60Z',lin(-120,-170,140,200,...P.skin));
 for(const k of[-1,1])glow(k*108,66,66,'222,60,46',.6*P.ch);
 if(P.stub)for(let i=0;i<80;i++){const a=.3+rnd(i)*2.5,R=.7+.27*rnd(i+90);path(`M${C(a)*156*R} ${36+S(a)*158*R} v8`,0,P.stub,4)}
 const op=o.sleep?0:(o.wide?1.25:o.squint?.36:o.droop??.8)*(1-(o.wide?0:blink(t,rnd(P.nose))));
 for(const k of[-1,1]){const x=k*66,y=-18,r=o.wide?38:33;if(op<.12){path(`M${x-32} ${y+2} Q${x} ${y+24} ${x+32} ${y+2}`,0,INK,9);if(o.sleep)path(`M${x-24} ${y+34} q24 12 48 0`,0,'rgba(120,60,40,.35)',6)}
  else{g.save();g.beginPath();g.ellipse(x,y,r,r*Math.min(1.2,op*1.05),0,0,7);g.fillStyle='#fff';g.fill();g.clip();circ(x+(o.lx||0)*13,y+(o.ly||0)*11,r*(o.wide?.3:.46),'#2c1b14',0);circ(x+(o.lx||0)*13-5,y-6+(o.ly||0)*11,5,'#fff',0);g.restore();g.beginPath();g.ellipse(x,y,r,r*Math.min(1.2,op*1.05),0,0,7);g.lineWidth=7;g.strokeStyle=INK;g.stroke();if(op<.7)path(`M${x-r-2} ${y-r*op} H${x+r+2}`,0,INK,9)}}
 const by=(o.wide?-34:0)+(o.sleep?10:0),a=o.a||0;for(const k of[-1,1])path(`M${k*112} ${-66+by-a*14} Q${k*70} ${-94+by} ${k*24} ${-64+by+a*26}`,0,P.brow,P.fem?12:P.helm?26:20);
 if(P.specs){for(const k of[-1,1])circ(k*66,-14,54,'rgba(210,235,255,.2)','#7a3f8f',9);path('M-14 -20 Q0 -28 14 -20',0,'#7a3f8f',8)}
 if(P.mo){mouth(P,m,o);path(`M0 ${74-m*6} Q-52 52 -104 98 Q-118 128 -128 134 Q-70 150 -30 122 Q0 108 30 122 Q70 150 128 134 Q118 128 104 98 Q52 52 0 ${74-m*6}Z`,P.mo)}else{mouth(P,m,o);if(P.mo2)path('M0 80 Q-34 64 -70 100 Q-34 108 0 98 Q34 108 70 100 Q34 64 0 80Z',P.mo2,INK,6)}
 const n=P.nose;path(`M${-n*.55} -12 Q${-n*1.2} 56 ${-n*.5} ${44+n*.5} Q0 ${56+n*.6} ${n*.5} ${44+n*.5} Q${n*1.2} 56 ${n*.55} -12`,P.fem?P.skin[1]:'#e98d68');circ(-n*.3,34,n*.16,'rgba(255,255,255,.6)',0);
 if(P.hair){path('M-176 -20 Q-204 -190 -60 -214 Q20 -240 100 -204 Q206 -170 176 -20 Q160 -70 140 -104 Q90 -92 60 -124 Q20 -92 -30 -122 Q-70 -86 -136 -104 Q-160 -70 -176 -20Z',P.hair);path('M-40 -206 q-10 -34 22 -44 M0 -212 q8 -30 36 -30',0,P.hair,14)}
 if(P.pencil&&!o.nopen)at(172,-44,1,.5,()=>{box(-9,-86,18,120,3,'#f4b92e',INK,5);path('M-9 -86 L0 -112 L9 -86Z','#f0d9b0',INK,5)});
 if(P.helm){path('M-196 -86 Q-188 -276 0 -286 Q188 -276 196 -86Z',lin(-190,0,190,0,'#ffffff','#f4f4f1','#cfd3d8'));path('M-36 -284 Q0 -306 36 -284 L42 -92 H-42Z','#f7f7f4');path('M-226 -84 Q0 -148 226 -84 Q236 -56 206 -56 Q0 -108 -206 -56 Q-236 -56 -226 -84Z','#e9ebee');g.fillStyle='#d8452e';g.font='44px A';g.textAlign='center';g.fillText('BOSS',0,-150)}
 if(P.bob)path('M-172 30 Q-196 -190 10 -204 Q196 -186 172 30 Q166 -60 120 -110 Q20 -60 -90 -120 Q-160 -70 -172 30Z',P.bob);
 g.restore()}
function drill(x,y,s,r,on,t){at(x+(on?S(t*170)*4:0),y+(on?C(t*150)*4:0),s,r,()=>{path('M-34 20 L-54 150 H22 L30 20Z','#2b2f36');box(-74,146,124,58,12,'#2b2f36');box(-74,176,124,28,8,'#e8b41f');box(-120,-56,210,88,26,'#1fa3a0');box(-120,-30,60,34,8,'#2b2f36');box(90,-40,54,56,8,'#40464f');for(let i=0;i<3;i++){const y0=-34+((i*18+(on?t*400:0))%50);path(`M96 ${y0} h42`,0,'#8b929c',4)}path('M144 -12 H214',0,INK,20);path('M144 -12 H214',0,'#c9ced4',10);path('M10 34 q26 12 14 36',0,INK,8);
 if(on)for(let i=0;i<3;i++)path(`M${226+i*20} ${-44+i*4} q18 32 0 ${64-i*8}`,0,'rgba(255,255,255,.75)',6)})}
function person(P,x,y,s,o){const t=o.t,m=o.m||0,b=P.b,sk=P.skin[0],sl=P.coat||P.shirt;at(x,y+S(t*2+x)*4-m*7,s,0,()=>{
 const L=o.full?560:940;
 if(o.full){const w=o.walk?S(t*11)*34:0;for(const k of[-1,1]){limb(`M${k*b*.42} 520 L${k*b*.40+k*w} 860`,P.over||(P.fem?'#5b5470':'#4a4f5a'),P.fem?66:110);path(`M${k*b*.4+k*w-64} 930 Q${k*b*.4+k*w-70} 850 ${k*b*.4+k*w} 850 Q${k*b*.4+k*w+70} 850 ${k*b*.4+k*w+64} 930Z`,P.fem?'#6d2f45':'#7a5230')}}
 const B=`M${-b} ${L} Q${-b-40} 350 ${-b*.6} 252 Q0 200 ${b*.6} 252 Q${b+40} 350 ${b} ${L} Q0 ${L+40} ${-b} ${L}Z`;path(B,sl);
 g.save();g.clip(new Path2D(B));
 if(P.vest){for(let i=-6;i<7;i++)path(`M${i*62} 200 V950`,0,'rgba(20,40,90,.28)',10);path(`M${-b-60} 960 V330 L${-b*.5} 236 L-40 480 V960Z M${b+60} 960 V330 L${b*.5} 236 L40 480 V960Z`,P.vest);for(const k of[-1,1]){path(`M${k*46} 560 H${k*(b+60)}`,0,'#f5f2d0',46);path(`M${k*b*.62} 250 V560`,0,'#f5f2d0',34)}}
 if(P.over){path(`M-150 420 H150 V600 H${b+60} V960 H${-b-60} V600 H-150Z`,P.over);path('M-130 430 L-170 200 M130 430 L170 200',0,INK,52);path('M-130 430 L-170 200 M130 430 L170 200',0,P.over,38);circ(-128,446,16,'#e8c23f');circ(128,446,16,'#e8c23f');box(-70,470,140,110,12,'#28528f');path('M20 470 v-34',0,'#f4b92e',14)}
 if(P.coat){path('M0 300 V950',0,INK,7);path('M-90 215 L-30 420 L0 300 L30 420 L90 215',"#2f7563");for(let i=0;i<9;i++)circ(-72+i*18,250+S(i/8*PI)*46,11,'#fbf6ea',INK,4)}
 g.restore();path(B);
 path('M-66 120 H66 V226 Q0 276 -66 226Z',P.skin[1],0);if(P.vest)path('M-84 238 L0 312 L84 238 L58 200 H-58Z',P.shirt);
 at(0,150,1,(o.tilt||0)+S(t*1.3+x)*.02+S(t*17)*.02*m,()=>{g.translate(0,-150);head(P,o)});
 const H=(x,y)=>circ(x,y,46,sk),A=(k,qx,qy,hx,hy)=>{limb(`M${k*b*.9} 400 Q${qx} ${qy} ${hx} ${hy}`,sl,o.full?72:82);H(hx,hy)};
 if(o.g=='phone'){A(-1,-b-90,640,-b*.5,600);limb(`M${b*.9} 400 Q${b+170} 420 ${b*.72} 120`,sl,82);at(b*.62,40,1,-.15,()=>box(-30,-90,60,170,14,'#23252b'));H(b*.7,70)}
 else if(o.g=='point'){A(-1,-b-90,640,-b*.5,600);const j=S(t*13)*16*(m>.05);limb(`M${b*.9} 400 Q${b+130} 470 ${b+20} ${230+j}`,sl,82);at(b+14,190+j,1,.1,()=>{limb('M0 0 V-84',sk,28);circ(0,10,48,sk)})}
 else if(o.g=='hips')for(const k of[-1,1])A(k,k*(b+170),520,k*b*.86,650);
 else if(o.g=='fists')for(const k of[-1,1])A(k,k*(b+150),500+S(t*60)*4,k*(b+10),250+S(t*50+k)*8);
 else if(o.g=='coffee'){A(-1,-b-60,640,-b*.45,560);at(-b*.36,520,1,0,()=>{path('M46 -40 Q100 -40 90 10 Q80 40 46 36',0,INK,24);path('M46 -40 Q100 -40 90 10 Q80 40 46 36',0,'#d8452e',12);box(-54,-66,104,130,12,'#d8452e');for(let i=0;i<3;i++){const v=(t*.6+i*.33)%1;path(`M${-28+i*26} ${-84-v*70} q14 -18 0 -36`,0,`rgba(255,255,255,${.7*(1-v)})`,8)}});H(-b*.5,540);limb(`M${b*.9} 400 Q${b+120} 560 ${b*.86} 520`,sl,82);drill(b*.8,430,.95,.12,o.on,t);H(b*.84,520)}
 else if(o.g=='heart')for(const k of[-1,1])A(k,k*(b+90),560,k*44,400);
 else for(const k of[-1,1])A(k,k*(b+60),560,k*b*.95,o.full?600:760);
 })}
// ---------- Küche ----------
function door(x,y,w,h,c='#f3efe6'){box(x,y,w,h,8,c);box(x+20,y+20,w-40,h-40,6,0,'rgba(60,40,30,.25)',5);box(x+w/2-34,y+26,68,12,6,'#b48a4a',INK,4)}
function room(){ // 1300 breit ab x=-110
 g.fillStyle=lin(0,0,0,1300,'#ffe7b8','#ffd79a');g.fillRect(-110,0,1300,1920);
 path('M-110 0 H1190 V210 L900 250 L700 214 L420 262 L160 222 L-110 260Z','#e9dcc6','rgba(120,90,60,.4)',5);for(let i=0;i<26;i++)path(`M${rnd(i)*1200-60} ${300+rnd(i+30)*600} l${20+rnd(i)*40} ${rnd(i+4)*20-10}`,0,'rgba(180,130,70,.22)',8);
 // Fenster mit Kran
 box(60,330,340,430,6,lin(0,330,0,760,'#79c4f0','#d5f0fb'),INK,10);g.save();g.beginPath();g.rect(66,336,328,418);g.clip();circ(130,400,34,'#fff3b0',0);path('M300 760 V430 M150 440 H390 M300 380 L160 440 M300 380 L386 440 M300 380 V440',0,'#e8a01f',14);path('M190 440 V560',0,INK,5);box(160,560,60,36,3,'#c4573c',INK,5);box(40,660,170,120,0,'#c98a63',INK,6);for(let i=0;i<3;i++)box(62+i*48,684,28,34,0,'#5d7f95',INK,4);g.restore();path('M230 330 V760',0,INK,22);path('M230 330 V760',0,'#fff',10);box(60,330,340,430,6,0,INK,22);box(60,330,340,430,6,0,'#fff',11);box(36,756,388,26,5,'#fff');
 // Fliesen
 for(let r=0;r<3;r++)for(let i=0;i<14;i++)if(!(r==0&&i>10)&&!(r==1&&i==12))box(-104+i*94,850+r*70,88,64,5,(i*3+r*5)%7==0?'#8fd0c9':'#d8f0ec','rgba(40,90,90,.45)',4);
 // Oberschränke
 door(500,360,220,330);at(740,360,1,.075,()=>{door(0,0,220,330);path('M10 -8 v-40 M210 -8 v-26',0,INK,6)});box(980,372,220,330,8,'#d7b98c');path('M990 540 H1200',0,INK,7);
 path('M612 0 V120',0,INK,7);
 // Boden
 g.fillStyle=lin(0,1420,0,1920,'#c98f5a','#a56a3a');g.fillRect(-110,1420,1300,500);path('M-110 1420 H1190',0,INK,8);for(let i=0;i<6;i++)path(`M-110 ${1470+i*i*14+i*24} H1190`,0,'rgba(60,30,10,.35)',5);for(let i=0;i<11;i++)path(`M${540+(i-5)*110} 1420 L${540+(i-5)*260} 1920`,0,'rgba(60,30,10,.25)',5)}
function bulb(t){const a=S(t*1.2)*.05;at(612,100,1,a,()=>{path('M0 0 V120',0,INK,7);box(-18,110,36,40,6,'#333');circ(0,184,40,'#fff6c8');glow(0,184,260,'255,220,130',.4)})}
function carcass(x,w,c='#b88d5c'){box(x,1090,w,330,4,'#5e4229');g.fillStyle=lin(x,0,x+w,0,'#3b2817','#6b4a2c','#3b2817');g.fillRect(x+12,1102,w-24,306);path(`M${x} 1090 V1420 M${x+w} 1090 V1420`,0,c,16)}
function counter(o={}){ // Unterschränke: 3 Module à 300 ab x=60; Spüle in der Mitte
 door(-110,1090,180,330);
 for(const [i,x] of [[0,80],[1,390],[2,700]]){const op=o['d'+i]||0;if(op){carcass(x,300);if(i==1){path(`M${x+150} 1096 V1190 Q${x+150} 1240 ${x+200} 1240 Q${x+244} 1240 ${x+244} 1190 H${x+290}`,0,INK,36);path(`M${x+150} 1096 V1190 Q${x+150} 1240 ${x+200} 1240 Q${x+244} 1240 ${x+244} 1190 H${x+290}`,0,'#dfe5ea',22)}
   const w=mix(150,34,op);for(const k of[0,1]){const X=k?x+300-(1-op)*150:x-(op)*34;box(k?mix(x+150,x+296,op):mix(x,x-30,op),1090-8*op,w,330+22*op,6,'#e6e0d2')}}
  else{door(x,1090,148,330);door(x+152,1090,148,330)}}
 box(1010,1090,190,330,8,'#d7b98c');path('M1030 1150 H1190 M1030 1250 H1190',0,INK,6);
 box(-120,1040,1320,56,8,lin(0,1040,0,1096,'#8d5b36','#6d4225'));
 // Spüle + Hahn
 path('M436 1040 Q440 1016 470 1016 H620 Q650 1016 654 1040Z','#cfd8de');path('M545 1020 V900 Q545 856 590 856 Q632 856 632 906',0,INK,34);path('M545 1020 V900 Q545 856 590 856 Q632 856 632 906',0,'#dfe6ea',20);
 // Kram auf der Platte
 box(120,986,150,54,6,'#e8c23f');g.fillStyle=INK;g.font='30px A';g.textAlign='center';g.fillText('SILIKON',195,1024);box(760,1012,280,28,5,'#f3d22b');circ(900,1026,10,'#8fe08a',INK,4);box(300,930,60,110,10,'#3d7a57');box(308,906,44,28,6,'#ddd')}
function clutter(){ // Vordergrund
 at(60,1640,1,0,()=>{path('M-70 -120 L-54 60 H54 L70 -120Z','#eef1f3');circ(0,-120,70,'#ffd36b',INK,7,18);path('M-70 -110 Q0 -210 70 -110',0,INK,6)});
 at(985,1700,1,0,()=>{box(-120,-90,240,130,10,'#d8452e');box(-130,-120,260,40,8,'#b93522');path('M-50 -120 V-160 H50 V-120',0,INK,16);box(-22,-96,44,30,4,'#e8c23f')})}
function legs(x,y,s,t,shake=0,c='#2f5fa8',boot='#7a5230'){at(x+(shake?S(t*150)*5:0),y,s,0,()=>{for(const k of[-1,1]){const w=S(t*1.7+k)*.03+(shake?S(t*90+k)*.05:0);at(k*62,0,1,k*-.10+w,()=>{limb('M0 -160 Q8 0 0 190',c,96);path('M-40 60 q40 18 80 0 M-38 90 q38 14 76 0',0,'rgba(0,0,0,.25)',6);path('M-62 262 Q-76 150 -34 130 Q0 116 34 130 Q76 150 62 262 Q0 300 -62 262Z',boot);path('M-50 236 Q0 262 50 236',0,'#3d2817',9);for(let i=0;i<3;i++)path(`M-22 ${152+i*22} L22 ${160+i*22}`,0,'#e8d9b0',6)})}})}
function zzz(x,y,t,n=3,c='#fff'){for(let i=0;i<n;i++){const v=(t*.45+i/n)%1;g.save();g.globalAlpha=Math.min(1,v*5)*(1-v);word('Z',x+v*150+S(v*7)*20,y-v*330,50+v*70,c,.2);g.restore()}}
function word(tx,x,y,f,col,rot=0,sc=1){at(x,y,sc,rot,()=>{g.font=f+'px A';g.textAlign='center';g.lineJoin='round';g.strokeStyle=INK;g.lineWidth=f*.2;g.strokeText(tx,0,0);g.fillStyle=col;g.fillText(tx,0,0)})}
function pop(tx,x,y,k,f,col,rot=-.07){if(k<0)return;word(tx,x,y,f,col,rot,back(k/.16))}
// Schrank von innen / vorne, groß
function cabin(t,o){ // o: sleep, m, awake look, door 0..1 zu, drill
 g.fillStyle=lin(0,300,0,1500,'#6b4a2c','#3f2a18');g.fillRect(-200,-100,1500,2100);
 for(let i=0;i<9;i++)path(`M-100 ${420+i*110} q300 ${rnd(i)*30-15} 640 0 t640 0`,0,'rgba(30,14,6,.28)',7);
 box(-200,-60,1500,260,0,'#8d5b36');path('M-200 200 H1300',0,INK,10);
 path('M300 200 V330 Q300 420 390 420 Q470 420 470 340 V300 H1200',0,INK,74);path('M300 200 V330 Q300 420 390 420 Q470 420 470 340 V300 H1200',0,'#dfe5ea',54);for(const [x,y] of[[300,240],[640,300]])box(x-40,y-36,80,72,8,'#b9c4cc');
 if(o.bonk>0&&o.bonk<1.6)for(let i=0;i<5;i++)path(`M${300+i*60-120} 212 l${(i-2)*22} 46`,0,'#ffe27a',9);
 box(-200,1420,1500,500,0,'#a87c4d');path('M-200 1420 H1300',0,INK,10);
 // Dämmwolle als Kissen
 path('M-60 1120 Q-120 860 90 800 Q330 760 470 880 Q560 1000 500 1160Z','#ffd95c');for(let i=0;i<16;i++)path(`M${rnd(i)*470} ${860+rnd(i+9)*250} q20 -26 44 0`,0,'#d9a92c',6);
 const jig=o.on?S(t*160)*4:0,br=S(t*2.1)*8;
 // Körper
 path(`M120 1430 Q90 1120 330 ${1050-br} Q640 ${1000-br} 760 1180 L860 1430Z`,MA.shirt);path(`M240 1430 Q230 1180 420 ${1130-br} L760 1130 L860 1430Z`,MA.over);
 path(`M700 1440 Q620 1040 800 ${960+jig} Q930 940 960 1080 L1010 1440Z`,MA.over);path('M840 1000 q70 40 90 130',0,'rgba(0,0,0,.25)',8);
 box(280,1130,90,24,8,'#e8c23f',INK,5);
 // Rohrisolierung als Kuscheltier
 path(`M560 1400 Q500 1150 610 940`,0,INK,116);path(`M560 1400 Q500 1150 610 940`,0,'#6f7780',100);circ(612,934,50,'#8c949d',INK,7,30);circ(612,934,20,'#2b2f36',0,0,12);
 if(!o.awake){g.save();circ(590,1010,8,INK,0);circ(636,1016,8,INK,0);path('M596 1040 q14 14 28 2',0,INK,6);g.restore()}
 limb(`M250 1210 Q420 1330 610 1180`,MA.shirt,92);circ(620,1170,54,MA.skin[0]);
 // Kopf
 const by=o.awake?-150*Math.exp(-(o.bonk||9)*4):0;at(o.awake?400:330,(o.awake?800:850)-br+by,1.22,o.awake?(-.05+(o.tilt||0)):-.42,()=>{head(MA,{t,m:o.m,sleep:!o.awake&&!o.half,droop:o.half?.3:undefined,wide:o.wide,smile:o.smile,lx:o.lx,ly:o.ly,nopen:1});
  if(o.awake&&o.beule)circ(40,-190,46*back(o.beule/.3),'#ff8d7a',INK,7,40);
  if(!o.awake){const v=(S(t*2.1)+1)/2;path('M60 146 q22 30 10 64',0,'#9fdcff',12);if(!o.m)circ(46,72,14+v*38,'rgba(190,232,255,.7)','#fff',5)}});
 // Bohrer-Arm
 limb(`M640 1290 Q800 1330 ${810+jig} 860`,MA.shirt,86);drill(850,740,1.35,-.35,o.on,t);circ(818+jig,830,56,MA.skin[0]);
 if(o.awake&&o.bonk<2.4)for(let i=0;i<5;i++){const a=t*4+i*1.256;word('★',400+C(a)*230,560+S(a)*50,60,'#ffe27a',a)}
 const L=g.createRadialGradient(480,850,300,540,900,1150);L.addColorStop(0,'rgba(20,8,0,0)');L.addColorStop(1,`rgba(20,8,0,${o.dark??.62})`);g.fillStyle=L;g.fillRect(-200,-100,1500,2100);
 if(o.door>0){const d=o.door;for(const k of[0,1]){const w=560*d,x=k?1090-w:-10;box(x,205,w,1210,10,lin(x,0,x+w,0,'#f7f3ea','#e4decf'));if(w>90)box(x+40*d,250,w-80*d,1120,8,0,'rgba(60,40,30,.25)',8);if(d>.3)box(k?x+30:x+w-60,640,30,250,14,'#b48a4a')}}}
let RM,RMB;
function mk(b){const k=document.createElement('canvas');k.width=1300;k.height=1920;const G=g;g=k.getContext('2d');g.translate(110,0);room();counter({});g=G;if(!b)return k;const q=document.createElement('canvas');q.width=1300;q.height=1920;const h=q.getContext('2d');h.filter=`blur(${b}px)`;h.drawImage(k,0,0);return q}
function hall(t,sh){ // Flur, Tür zur Küche links
 g.fillStyle=lin(0,0,0,1500,'#cfe3e6','#a9c9cf');g.fillRect(-110,-60,1300,2100);for(let i=0;i<8;i++)path(`M${i*170-90} 0 V1500`,0,'rgba(60,100,110,.18)',8);
 box(-110,1470,1300,520,0,'#b9b3a8');path('M-110 1470 H1190',0,INK,8);
 at(sh?S(t*120)*6:0,0,1,0,()=>{box(20,430,440,1050,6,'#8d5b36');box(56,466,368,1014,4,'#d9a76a');box(100,530,280,340,6,0,'rgba(80,40,10,.4)',7);box(100,940,280,400,6,0,'rgba(80,40,10,.4)',7);circ(380,930,24,'#e8c23f');box(140,600,200,120,8,'#fff');g.fillStyle='#d8452e';g.font='52px A';g.textAlign='center';g.fillText('KÜCHE',240,680)});
 path('M760 0 q30 160 -20 240 q-40 60 10 130',0,'#d8452e',12);path('M800 0 q10 120 20 330',0,'#2f5fa8',12);
 at(960,1640,1,0,()=>{box(-120,-160,250,170,4,'#d2a56d');path('M-120 -110 H130',0,'#b98a52',22);g.fillStyle=INK;g.font='40px A';g.textAlign='center';g.fillText('OBEN ↓',0,-30)})}
function clockTag(tx,k,len){const a=Math.min(cl(k*5),cl((len-k)*5));g.save();g.globalAlpha=a;g.font='92px A';const w=g.measureText(tx).width+90;box(540-w/2,190,w,150,30,'#22191a','#ffd23c',9);g.textAlign='center';g.fillStyle='#ffd23c';g.fillText(tx,540,300);g.restore()}
// ---------- Regie ----------
let T;const near=(a,t)=>a.find(q=>t>=q[0]&&t<q[1]);
function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,1080,1920);
 const env=T.env,F=t*30,m0=mix(env[Math.floor(F)]||0,env[Math.min(env.length-1,Math.floor(F)+1)]||0,F%1),ln=T.lines.find(l=>t>=l.s-.03&&t<l.e+.05),sp=ln?ln.id[0]:'',mB=sp=='B'?m0:0,mM=sp=='M'?m0:0,mK=sp=='K'?m0:0;
 const i=T.shots.findLastIndex(q=>t>=q.t),s=T.shots[i],n=T.shots[i+1],k=t-s.t,len=(n?n.t:T.dur)-s.t,u=k/len,o=s.o||{},on=near(T.drill,t),sn=near(T.snore,t),cut=.06*Math.exp(-k*12);
 g.save();const zoom=(z,cx=540,cy=900)=>{g.translate(cx,cy);g.scale(z,z);g.translate(-cx,-cy)},shake=(k0,a=26,d=7)=>{if(k>k0)g.translate(S(k*80)*a*Math.exp(-(k-k0)*d),C(k*95)*a*Math.exp(-(k-k0)*d))};
 if(s.k=='hook'){shake(.12,30);zoom(1.03+.06*u+cut);g.drawImage(RMB,-110,0);const e=back(k/.28);person(KR,540,mix(1500,850,e),1.22,{t,m:mB,a:.8,wide:k<.9,g:'point'});if(k<.8)pop('RUMMS!',300,380,k-.05,150,'#ffd23c',-.15)}
 else if(s.k=='marek'){zoom(1.02+.07*u+cut);g.drawImage(RMB,-120-S(t*.4)*10,0);const yk=k-o.yawn,y=yk>0?ez(yk/.25)*(1-ez((yk-.85)/.25)):0;person(MA,540,850+(o.sip?S(k*3)*14:0),1.3,{t,m:Math.max(mM,y*1.1),droop:y>.3?.05:.55,smile:1,g:'coffee',tilt:y*-.12,on:t>s.t+.15&&t<s.t+.45});if(y>.1)pop('UAAAH!',790,400,yk-.1,110,'#9fdcff',.1)}
 else if(s.k=='crawl'){zoom(1.12+.10*u+cut,540,1250);g.drawImage(RM,-110,0);counter({d1:1});const e=ez(k/.8);if(mM>.1)g.translate(S(t*40)*3,0);g.save();g.beginPath();g.rect(-200,1100,1500,900);g.clip();legs(540,mix(1640,1420,e),1,t,k<.9?1:0);g.restore();bulb(t);clutter();if(k>o.zz)zzz(560,1130,t-s.t)}
 else if(s.k=='inside'){if(on)g.translate(S(t*140)*5,C(t*120)*5);zoom(1.02+.08*u+cut);cabin(t,{on:!!on});zzz(560,700,t);if(sn)pop('CHRRR…',330,470,t-sn[0],120,'#9fdcff',-.1);if(on)pop('BRRRMM!',760,470,t-on[0],120,'#ffd23c',.08)}
 else if(s.k=='hall'){zoom(1.03+.06*u+cut);hall(t,!!on);person(KR,700,930,1.02,{t,m:mB,smile:1,g:'phone',lx:-.8,tilt:-.04});if(on)pop('BRRRMM!',270,400,t-on[0],116,'#ffd23c',-.1)}
 else if(s.k=='quiz'){if(on)g.translate(S(t*140)*4,C(t*120)*4);zoom((o.z||1.02)+.04*u+cut,460,1200);g.drawImage(RM,-110,0);counter({d1:1});bulb(t);legs(540,1420,1,t,!!on);person(KR,880,870,.6,{t,m:mB,full:1,g:o.g||'hips',lx:-1,ly:1,smile:!o.sus,wide:o.wide,squint:o.sus,tilt:-.08});clutter();
  if(on)pop(o.money?'BRRRMMMM!!!':'BRRM!',o.money?430:400,o.money?800:860,t-on[0],o.money?150:130,'#ffd23c',-.08);
  if(o.crick){for(let j=0;j<3;j++)if(k>o.crick+j*.42)circ(300+j*90,880,24*back((k-o.crick-j*.42)/.15),'#fff',INK,9)}
  if(on&&o.money==2)for(let j=0;j<46;j++){const v=(t*.7+rnd(j))%1;at(rnd(j+7)*1080,300+v*1100,1,t*6+j,()=>box(-14,-8,28,16,2,['#ff5a7a','#ffd23c','#1fa3a0','#7a5af0'][j%4],0))}
  if(on&&o.money==1)for(let j=0;j<14;j++){const v=(t*1.3+rnd(j))%1;at(430+(rnd(j+3)-.5)*760*v,1150-v*620,1,t*3+j,()=>{box(-50,-26,100,52,6,'#9ad08a',INK,5);g.fillStyle=INK;g.font='38px A';g.textAlign='center';g.fillText('€',0,13)})}
  if(sn&&!on)pop('CHRRR…',400,860,t-sn[0],120,'#9fdcff',-.08)}
 else if(s.k=='boss'){if(o.yell&&sp=='B')g.translate(S(t*75)*16,C(t*88)*14);zoom((o.z||1.04)+(o.creep??.08)*u+cut,540,800);g.drawImage(RMB,-110+S(t*.5)*10,0);if(o.yell){g.fillStyle='rgba(220,30,20,.28)';g.fillRect(-200,-200,1500,2400);for(let j=0;j<18;j++){const a=j*.35+t*.4;path(`M${540+C(a)*620} ${850+S(a)*800} L${540+C(a)*1300} ${850+S(a)*1500}`,0,'rgba(255,255,255,.55)',16)}}
  const look=o.look?(k<.55?-1:k<1.1?1:0):o.lx||0;person(KR,540,850,1.3,{t,m:mB*(o.yell?1.35:1),a:o.a||0,wide:o.wide||o.yell,squint:o.sus,droop:o.droop,frown:o.frown,smile:o.smile,g:o.g,lx:look,ly:o.ly||0,tilt:o.tilt||0});
  if(sn)pop('CHRRR…',300,400,t-sn[0],120,'#9fdcff',-.12);if(on)pop('brrr… rr… r',760,400,t-on[0],80,'#ffd23c',.08);if(o.yell)pop('MAREK!!!',540,340,k-.03,190,'#ff5a3c',-.05)}
 else if(s.k=='found'){zoom(1.0+.1*u+cut,420,850);cabin(t,{m:mM,door:o.open?1-ez(k/.45):0,on:0});zzz(560,700,t)}
 else if(s.k=='bonk'){const b=k-.18;shake(.18,40);zoom(1.02+.05*u+cut);cabin(t,{awake:1,m:mM,wide:1,bonk:Math.max(0,b),beule:b,lx:S(t*7)*.6});if(o.amen&&mM<.3&&k>1.9){at(560,1150,1,0,()=>{for(const q of[-1,1])circ(q*22,0,50,MA.skin[0])})}if(b>0&&b<.9)pop('BONK!',650,560,b,190,'#ff5a3c',.12)}
 else if(s.k=='cool'){zoom(1.04+.05*u+cut,420,850);const d=ez((k-o.close)/1.7);cabin(t,{awake:1,m:mM,smile:1,droop:1,bonk:9,beule:9,lx:.5,ly:-.2,tilt:.06,door:d});if(k>o.klick)pop('klick.',540,560,k-o.klick,120,'#fff',-.04)}
 else if(s.k=='crack'){zoom(1.02+cut);cabin(t,{awake:1,m:mM,smile:1,half:0,bonk:9,beule:9,lx:.5,door:1-.62*ez(k/.4),dark:.5})}
 else if(s.k=='end2'){if(on)g.translate(S(t*140)*3,C(t*120)*3);zoom((o.z||1)+.05*u+cut,520,1200);g.drawImage(RM,-110,0);counter({d1:1});legs(545,1420,.98,t,!!on);bulb(t);const e=o.late?1:ez(k/.9);person(KR,190,870,.6,{t,m:mB,full:1,g:'hips',lx:.8,ly:.4,droop:.6});person(FS,mix(1400,880,e),880,.6,{t,m:mK,full:1,walk:e<1,wide:o.late,lx:-1,ly:o.late?.8:.9,tilt:-.08});clutter();zzz(600,1100,t,2);if(on)pop('BRRM!',540,800,t-on[0],116,'#ffd23c',.06);if(sn&&!on)pop('CHRRR…',540,800,t-sn[0],110,'#9fdcff',-.06)}
 else if(s.k=='end'){if(on)g.translate(S(t*140)*3,C(t*120)*3);zoom(1.0+.05*u+cut,520,1200);g.drawImage(RM,-110,0);counter({d0:1,d1:1});const a=on&&on[2]==0,b=on&&on[2]==1;legs(545,1420,.98,t,a);legs(235,1420,1.06,t,b,'#4a4f5a','#5d4a3a');at(180,1040,.62,.05,()=>{g.translate(0,66);path('M-196 -86 Q-188 -276 0 -286 Q188 -276 196 -86Z','#fafaf7');path('M-226 -84 Q0 -148 226 -84 Q236 -56 206 -56 Q0 -100 -206 -56 Q-236 -56 -226 -84Z','#e9ebee');g.fillStyle='#d8452e';g.font='54px A';g.textAlign='center';g.fillText('BOSS',0,-150)});bulb(t);const e=ez(k/.9);person(FS,mix(1400,850,e),880,.6,{t,m:mK,full:1,walk:e<1,smile:1,wide:0,lx:-1,ly:.7,g:k>o.awe?'heart':0,tilt:k>o.awe?-.12:0});clutter();
  if(a)pop('BRRM!',600,820,t-on[0],116,'#ffd23c',.06);if(b)pop('BRRM!',250,900,t-on[0],116,'#ff9a3c',-.1);zzz(300,1120,t,2);zzz(600,1100,t+.6,2);if(k>o.awe)for(let j=0;j<5;j++){const v=((k-o.awe)*.7+j*.2)%1;at(820+S(j*2+v*5)*90,760-v*330,.5+v*.5,0,()=>{g.globalAlpha=1-v;path('M0 40 C-90 -20 -50 -80 0 -36 C50 -80 90 -20 0 40Z','#ff5a7a',INK,8);g.globalAlpha=1})}}
 g.restore();
 for(const q of T.tags)if(t>=q[1]&&t<q[2])clockTag(q[0],t-q[1],q[2]-q[1]);
 const c=T.caps.find(q=>t>=q.s&&t<q.e);if(c)cap(c,t)}
function cap(c,t){const col={B:'#ffd23c',M:'#ff8d7a',K:'#d9b3ff'}[c.w],Y=c.w=='M'&&c.big?1560:1560;let f=78;g.font=f+'px B,B2';const ws=c.words;let rows=[[]],w=0;for(const q of ws){const a=g.measureText(q.w+' ').width;if(w+a>930&&rows.at(-1).length){rows.push([]);w=0}rows.at(-1).push([q,a]);w+=a}
 const e=.85+.15*back((t-c.s)/.14);at(540,Y,e,0,()=>{rows.forEach((r,j)=>{let x=-r.reduce((p,q)=>p+q[1],0)/2+8;const y=(j-(rows.length-1)/2)*92;g.textAlign='left';for(const[q,a]of r){g.font=f+'px B,B2';g.lineJoin='round';g.strokeStyle=INK;g.lineWidth=22;g.strokeText(q.w,x,y);g.fillStyle=t>=q.t?col:'#fff';g.fillText(q.w,x,y);x+=a}});
 if(c.sub){const y=(rows.length-1)/2*92+74;g.font='50px B,B2';g.textAlign='center';g.lineWidth=16;g.strokeStyle=INK;g.strokeText(c.sub,0,y);g.fillStyle='#fff';g.fillText(c.sub,0,y)}})}
async function init(){T=window.TT;await document.fonts.load('40px A');await document.fonts.load('40px B');await document.fonts.load('40px B2','ęć');const c=document.getElementById('c');g=c.getContext('2d');RM=mk(0);RMB=mk(7)}
window.shot=t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.93).slice(23)};
