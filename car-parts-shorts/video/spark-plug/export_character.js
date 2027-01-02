// Saves ../../character/character-9gg.png (transparent, with logo)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+__dirname+'/scene.html');
const d=await p.evaluate(async()=>{await document.fonts.load('italic 900 60px "Inter Display"');await ready;const i=ENV.findIndex((e,j)=>j>5&&e>.8&&ENV[j-1]>.8);g.clearRect(0,0,1080,1920);guy(i/30,520,1500,1400,{});const o=document.createElement('canvas');o.width=1080;o.height=1480;o.getContext('2d').drawImage(c,0,-60);return o.toDataURL()});
fs.writeFileSync(__dirname+'/../../character/character-9gg.png',Buffer.from(d.split(',')[1],'base64'));await b.close()})()
