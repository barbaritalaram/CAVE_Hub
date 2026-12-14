const {chromium}=require(process.argv[2]+'/playwright');
const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file:///tmp/vid/comp.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
const fps=+process.argv[3]||30,dur=52.5,only=process.argv[4];
if(only){for(const t of only.split(',')){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`/tmp/vid/prev_${t}.png`})}await b.close();return}
fs.mkdirSync('/tmp/vid/frames',{recursive:true});
for(let i=0;i<Math.round(dur*fps);i++){await p.evaluate(t=>render(t),i/fps);await p.screenshot({path:`/tmp/vid/frames/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90})}
console.log(await p.evaluate(()=>document.fonts.check('700 20px Montserrat')));await b.close()})();
