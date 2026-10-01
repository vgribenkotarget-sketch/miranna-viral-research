const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/carousel.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.pdf({path:__dirname+'/carousel.pdf',width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true});
const n=await p.$$('.s');for(let i=0;i<n.length;i++){await n[i].screenshot({path:__dirname+`/prev_${i+1}.png`})}
await b.close()})();
