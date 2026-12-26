const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));const f=x=>fs.readFileSync(x).toString('base64');
await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/woff2;base64,${f('A.woff2')})}@font-face{font-family:B;src:url(data:font/woff2;base64,${f('B.woff2')})}@font-face{font-family:B2;src:url(data:font/woff2;base64,${f('B2.woff2')})}</style><canvas id=c width=1080 height=1920></canvas>`);
await p.addScriptTag({content:'window.TT='+fs.readFileSync('timing.json')});await p.addScriptTag({content:fs.readFileSync('scene.js','utf8')});await p.evaluate(()=>init());
const [m,...a]=process.argv.slice(2);
if(m=='still')for(const t of a)fs.writeFileSync(`s_${(+t).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(await p.evaluate(t=>shot(t),+t),'base64'));
else{const [i,n]=a.map(Number),N=Math.round(JSON.parse(fs.readFileSync('timing.json')).dur*30),A=Math.floor(N*i/n),B=Math.floor(N*(i+1)/n);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-r','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','1',`seg${i}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let q=A;q<B;q++){const d=Buffer.from(await p.evaluate(t=>shot(t),q/30),'base64');if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('seg',i,A,B)}
await b.close()})();
