// node thumbnail.js -> thumbnail.png (1080x1920)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/scene.html');
const d=await p.evaluate(async()=>{await document.fonts.load('900 60px "Inter Display"');await ready;
 g.fillStyle='#fff';g.fillRect(0,0,1080,1920);g.save();g.translate(790,1230);for(let i=0;i<18;i++){g.rotate(P/9);g.beginPath();g.moveTo(0,0);g.lineTo(-170,-2000);g.lineTo(170,-2000);g.closePath();fl('#FFD9DB')}g.restore();
 g.fillStyle=RED;g.fillRect(0,0,1080,600);g.fillStyle='#000';g.fillRect(0,600,1080,16);
 const word=(s,y,z,c)=>{g.font=`900 ${z}px ${F}`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=z*.2;g.strokeStyle='#000';g.strokeText(s,540,y);g.fillStyle=c;g.fillText(s,540,y)};
 word('YOUR CAR RUNS ON',300,98,'#fff');word('TINY FIRES',448,172,'#FFD23F');
 let q=g.createRadialGradient(800,1240,10,800,1240,380);q.addColorStop(0,'rgba(255,214,50,1)');q.addColorStop(1,'rgba(255,214,50,0)');ci(800,1240,380,q,0);
 plug(800,1225,2.05);
 for(let i=0;i<12;i++){const a=i*P/6+.26;if(Math.sin(a)<-.55)continue;const A=i%2?85:95,B=i%2?170:215;for(const[w,c]of[[34,'#000'],[18,'#FFC400']])ln([[800+Math.cos(a)*A,1232+Math.sin(a)*A],[800+Math.cos(a)*B,1232+Math.sin(a)*B]],w,c)}
 g.save();g.translate(796,1236);g.rotate(.15);bolt(0,0,1.15);g.restore();
 flame(985,800,1.5,0,1);flame(640,1560,1.7,0,2);flame(820,1640,2.1,0,3);flame(985,1530,1.6,0,4);
 guy(.5,375,1800,1130,{wow:1});
 return c.toDataURL()});fs.writeFileSync(__dirname+'/thumbnail.png',Buffer.from(d.split(',')[1],'base64'));await b.close()})()
