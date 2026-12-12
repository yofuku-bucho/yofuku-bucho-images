// 新フック型: 動画の上に重ねる問いの帯（透過PNG）を作る。node hook.js /tmp/k3d/why2 posts.json
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const W=process.argv[2],P=JSON.parse(fs.readFileSync(process.argv[3]));
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const p of P){
 const fsz=Math.min(108,Math.floor(980/Math.max(...p.band.split('<br>').map(l=>[...l].length))));
 const h=`<html><head><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@900&display=block" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:'Noto Serif JP',serif}
.w{position:absolute;left:0;right:0;top:120px;text-align:center}
.band{display:block;background:#F7E6B5;padding:60px 40px;font-size:${fsz}px;font-weight:900;line-height:1.28;color:#141414;box-shadow:0 18px 40px rgba(0,0,0,.18)}
</style></head><body><div class="w"><div class="band">${p.band}</div></div></body></html>`;
 await pg.setContent(h);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
 await pg.screenshot({path:`${W}/${p.slug}_hook.png`,omitBackground:true});console.log(p.slug);}
await b.close();})();
