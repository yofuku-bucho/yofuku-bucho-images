const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const S=process.argv[2], R=process.argv[3], P=process.argv[4];
const posts=JSON.parse(fs.readFileSync(P));
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const p of posts){
 const fr=`${S}/${p.slug}_frame2.png`;
 execSync(`ffmpeg -nostdin -v error -y -ss ${p.t} -i ${R}/${p.slug}.mp4 -frames:v 1 -vf crop=1080:970:0:380 ${fr}`);
 const lines=p.band.split('<br>');const mx=Math.max(...lines.map(l=>[...l].length));
 const qs=Math.min(112,Math.floor(940/mx));
 let h=fs.readFileSync(S+'/tpl2.html','utf8').replace('__QSIZE__',qs).replace('__BAND__',p.band).replace('__LAW__',[...p.law].length>13?`<span style="font-size:${Math.floor(64*13/[...p.law].length)}px">${p.law}</span>`:p.law)/*LAWFIT*/.replace('__EN__',p.en).replace('__NO__',p.no).replace('__IMGTOP__',840).replace('__IMGH__',740).replace('__IMG__','file://'+fr);
 fs.writeFileSync(`${S}/${p.slug}_c2.html`,h);
 await pg.goto('file://'+S+'/'+p.slug+'_c2.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
 await pg.screenshot({path:`${S}/${p.slug}_card2.png`});
}
await b.close();})();
