// node render.js [t1 t2 ...] -> test stills in $OUT; no args -> all frames
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const O=process.env.OUT,ts=process.argv.slice(2).map(Number),FPS=30,b=await chromium.launch(),q=await b.newPage();await q.goto('file://'+__dirname+'/scene.html');const N=Math.round(await q.evaluate(()=>END)*FPS);await q.close();
const all=ts.length?ts.map((t,i)=>[i,t]):[...Array(N)].map((_,i)=>[i,i/FPS]),K=ts.length?1:4;
await Promise.all([...Array(K)].map(async(_,k)=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/scene.html');await p.evaluate(()=>Promise.all([document.fonts.ready,ready]).then(()=>1));
for(const[i,t]of all.filter((_,j)=>j%K==k)){const d=await p.evaluate(t=>{draw(t);return c.toDataURL('image/jpeg',.93)},t);fs.writeFileSync(`${O}/${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})()
