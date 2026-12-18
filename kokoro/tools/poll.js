// 2択カード: Whyカード(why_a.png)の下に「あなたはどっち？A/B コメントで」を重ねる。node poll.js /tmp/k3d/why2 posts.json
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const W=process.argv[2],P=JSON.parse(fs.readFileSync(process.argv[3]));
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const p of P){ if(!p.poll&&!p.follow) continue;
 const h=`<html><head><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700;900&display=block" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:'Noto Sans JP',sans-serif}
.w{position:absolute;left:90px;right:90px;top:1330px;background:#141414;color:#fff;border-radius:36px;padding:44px 50px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.q{font-size:52px;font-weight:900;margin-bottom:22px}.o{font-size:46px;font-weight:700;margin:10px 0}.o b{display:inline-block;width:70px;height:70px;line-height:70px;text-align:center;border-radius:50%;background:#F7E6B5;color:#141414;margin-right:20px}
.c{margin-top:22px;font-size:40px;color:#F7E6B5;font-weight:900}</style></head><body><div class="w">${p.follow?`<div class="q">${p.follow[0]}</div><div class="o">${p.follow[1]}</div><div class="c">@tsui.lab をフォロー👆</div>`:`<div class="q">あなたはどっち？</div>
<div class="o"><b>A</b>${p.poll[0]}</div><div class="o"><b>B</b>${p.poll[1]}</div><div class="c">コメントで「A」「B」だけでも👇</div>`}</div></body></html>`;
 await pg.setContent(h);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
 const o=`${W}/${p.slug}_poll.png`;await pg.screenshot({path:o,omitBackground:true});
 execSync(`python3 -c "from PIL import Image;a=Image.open('${W}/${p.slug}_why_a.png').convert('RGBA');b=Image.open('${o}').convert('RGBA').resize(a.size);a.alpha_composite(b);a.convert('RGB').save('${W}/${p.slug}_why_a.png')"`);
 console.log(p.slug);}
await b.close();})();
