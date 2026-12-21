const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch(); const items=JSON.parse(fs.readFileSync(process.argv[2]+'raster_items.json','utf8'));
for(const [name,html,w,h,alpha] of items){ const p=await b.newPage({viewport:{width:w,height:h}});
 fs.writeFileSync(process.argv[2]+'img/gen/tmp.html',html); await p.goto('file://'+process.argv[2]+'img/gen/tmp.html'); await p.waitForTimeout(120);
 await p.evaluate(([w,h])=>{const el=document.body.firstElementChild; const r=el.getBoundingClientRect(); el.style.transformOrigin='0 0'; el.style.transform=`scale(${w/r.width},${h/r.height})`;},[w,h]);
 if(alpha) await p.screenshot({path:process.argv[2]+'img/gen/'+name+'.png',omitBackground:true,clip:{x:0,y:0,width:w,height:h}});
 else await p.screenshot({path:process.argv[2]+'img/gen/'+name+'.jpg',type:'jpeg',quality:90,clip:{x:0,y:0,width:w,height:h}});
 await p.close();}
await b.close();})();
