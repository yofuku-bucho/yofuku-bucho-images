exec(open('/tmp/claude-0/-home-user/fd64fd27-c3bb-5cb5-b26e-ee2121bbc3b1/scratchpad/common.py').read())
TAGJS='''
let t_=0;
function tagAt(id,x,y,z,s0,s1){const e=$(id);place(e,x,y,z);{const hw=e.offsetWidth/2+28;e.style.left=Math.min(W-hw,Math.max(hw,parseFloat(e.style.left)))+'px';}const o=cl((t_-s0)/0.3)*(1-cl((t_-s1)/0.3));e.style.opacity=o;e.style.transform='translate(-50%,-50%) scale('+(0.8+0.2*o)+')';}
function chart(t,V,k,fmt){$('chart').style.opacity=cl((t-7.7)/0.3)*(1-cl((t-12.2)/0.3));
  V.forEach(([vv,s0],i)=>{const p=vv*ease(cl((t-s0)/0.8));$('v'+i).innerHTML=fmt(p);$('x'+i).style.height=Math.max(6,p*k)+'px';});
  $('topl').style.opacity=1-cl((t-7.6)/0.3)*(1-cl((t-12.2)/0.3));}
function walk(P,t,on){const st=Math.sin(t*9)*0.4*(on?1:0);P.userData.legs[0].rotation.x=st;P.userData.legs[1].rotation.x=-st;}
'''
CH2='''<div id="chart"><div class="col hi"><div class="v" id="v0">0</div><div class="bx" id="x0"></div><div class="n">{a}</div></div>
<div class="col"><div class="v" id="v1">0</div><div class="bx" id="x1"></div><div class="n">{b}</div></div></div>'''
TOPQ=lambda q,en:f'<div class="k">今日の心理学</div><h1 style="font-size:80px">{q}</h1><div class="en">{en}</div>'
TOPQ=lambda q,en:f'<div class="k">今日の心理学</div><h1 style="font-size:80px">{q}</h1><div class="en">{en}</div>'
CAN='''function can(col){const G=new THREE.Group();G.add(mesh(new THREE.CylinderGeometry(0.07,0.07,0.22,24),std(col,{roughness:.3,metalness:.3}),0,0.11,0));G.add(mesh(new THREE.CylinderGeometry(0.06,0.07,0.02,24),std(0xDDDDDD,{metalness:.6,roughness:.3}),0,0.23,0));S.add(G);return G;}'''
D2='/tmp/k3d/orig/'
# ---------- 074 ライキング・ギャップ ----------
p74=page(74,TOPQ('会話のあと、つい<br>［反省会］してない？','Why they like you more than you think'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">予想：まあまあ</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">実際：かなり好感</div>',
'''<div class="l">today's word</div><h1>ライキング・ギャップ</h1><div class="r">The liking gap</div>
<div class="d">会話の相手は、<br>あなたが思うより<br>あなたを好き。</div>
<div class="box">反省会より<br><b>「楽しかった」</b>と<br>送ってみる</div>
<div class="s">つい反省会しちゃう人に送って</div>''',
TAGJS+'''
const A=person(0x5B7BE0,-0.75,0.3),B=person(0xF2B33D,0.75,0.3);A.rotation.y=0.7;B.rotation.y=-0.7;
const bb=[];for(let i=0;i<4;i++){const b=mesh(new RoundedBoxGeometry(0.34,0.2,0.05,3,0.07),std(0xFBF8F4,{roughness:.4}),0,0,0.3);S.add(b);bb.push(b);}
const g1=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0xB9AEA4,{roughness:.4}),-0.18,0,-0.9);S.add(g1);
const g2=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0xF08AA8,{roughness:.35,emissive:0xF08AA8,emissiveIntensity:0.25}),0.18,0,-0.9);S.add(g2);
const CAPS=[[3.0,7.6,'初対面で5分話したあと、<br>［相手にどう思われたか］予想した',''],
 [7.6,12.4,'相手は、予想より<br>［ずっと好感］をもっていた','Boothby ほか（2018）イェール大学など'],
 [12.4,16.6,'自分のミスばかり思い出して、<br>つい［低く見積もる］','']];
function bar(m,h){h=Math.max(.001,h);m.scale.y=h;m.position.y=h/2;}
function render(t){base(t);t_=t;
  bb.forEach((b,i)=>{const s0=3.3+i*1.0;const on=t>s0&&t<7.7;const side=i%2?1:-1;b.visible=on;b.position.set(side*0.45,2.05+0.12*Math.sin(t*2+i),0.3);b.scale.setScalar(on?ease(cl((t-s0)/0.25)):0.001);});
  bar(g1,1.0*ease(cl((t-7.8)/0.8)));bar(g2,1.9*ease(cl((t-9.0)/1.0)));
  A.rotation.z=t>12.4?0.06*Math.sin(t*3):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-0.18,1.25,-0.9,8.0,16.3);tagAt('t1',0.18,2.15,-0.9,9.6,16.3);
  caps(t,CAPS);}
''')
open(D2+'074_liking.html','w').write(p74)

# ---------- 075 透明性の錯覚 ----------
p75=page(75,TOPQ('緊張、つい<br>［バレてる］と思ってない？','Why your nerves are less visible than you think'),
'<div class="tag" id="t0" style="background:#E8735F;color:#fff">「絶対バレてる…」</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">実際：ほとんど気づかない</div>',
'''<div class="l">today's word</div><h1>透明性の錯覚</h1><div class="r">Illusion of transparency</div>
<div class="d">自分の緊張や本音は、<br>人につい<br>伝わっていると思いがち。</div>
<div class="box">緊張しても<br><b>「意外とバレてない」</b><br>と思って話す</div>
<div class="s">つい緊張しちゃう人に送って</div>''',
TAGJS+'''
const P=person(0xE8735F,0,0.6);
const ht=mesh(new THREE.SphereGeometry(0.13,18,12),std(0xE84A5F,{emissive:0xE84A5F,emissiveIntensity:0.7}),0,1.35,0.85);S.add(ht);
const obs=[-1.5,-0.5,0.5,1.5].map(x=>{const q=person(0xB9AEA4,x,-1.0);q.scale.setScalar(0.62);q.rotation.y=0;return q;});
const marks=obs.map(q=>{const m=mesh(new THREE.SphereGeometry(0.08,14,10),std(0xBFB6AE,{roughness:.5}),q.position.x,1.35,-1.0);S.add(m);return m;});
const CAPS=[[3.0,7.6,'ウソをつく役の人に、<br>［何人に見抜かれるか］予想させた',''],
 [7.6,12.4,'実際に見抜かれたのは、<br>予想より［ずっと少なかった］','Gilovich ほか（1998）コーネル大学'],
 [12.4,16.6,'心の中は、思っているほど<br>つい［顔に出ていない］','']];
function render(t){base(t);t_=t;
  const beat=t>3.2?1+0.25*Math.max(0,Math.sin(t*9)):1;ht.scale.setScalar(beat*(t>12.4?1-0.4*ease(cl((t-12.4)/1.5)):1));
  marks.forEach((m,i)=>{const on=t>3.6+i*0.3;m.visible=on;const hit=t>8.0&&i==2;m.material.color.setHex(t>8.0?(hit?0xE8735F:0xDCD6D0):0xBFB6AE);m.scale.setScalar(on?(t>8.0&&!hit?0.7:1.1):0.001);});
  P.rotation.z=t<12.4&&t>3.2?0.03*Math.sin(t*14):0;
  const a=0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',0,2.35,0.6,3.6,12.4);tagAt('t1',0,1.75,-1.0,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'075_transparency.html','w').write(p75)

# ---------- 076 連絡の過小評価 ----------
p76=page(76,TOPQ('久しぶりの連絡、つい<br>［遠慮して］ない？','Why reaching out matters more than you think'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「今さら迷惑かも…」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">相手：すごくうれしい</div>',
'''<div class="l">today's word</div><h1>連絡の過小評価</h1><div class="r">Underestimating reaching out</div>
<div class="d">久しぶりの連絡は、<br>思っているより<br>ずっと喜ばれる。</div>
<div class="box">今日<br><b>「元気？」の一言</b>だけ<br>送ってみる</div>
<div class="s">つい連絡を後回しにする人に送って</div>''',
TAGJS+'''
const A=person(0x3FA7A0,-1.1,0.4),B=person(0xF2B33D,1.1,0.0);A.rotation.y=0.9;B.rotation.y=-0.9;
const env=new THREE.Group();env.add(mesh(new RoundedBoxGeometry(0.4,0.26,0.04,3,0.03),std(0xFBF8F4,{roughness:.4}),0,0,0));
const flap=mesh(new THREE.ConeGeometry(0.2,0.12,4),std(0xF08AA8,{roughness:.4}),0,0.04,0.03);flap.rotation.z=Math.PI;flap.rotation.y=Math.PI/4;flap.scale.set(1,1,0.15);env.add(flap);S.add(env);
const hs=[];for(let i=0;i<8;i++){const h=mesh(new THREE.SphereGeometry(0.085,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'しばらく会っていない友だちに、<br>［短いメッセージ］を送ってもらった',''],
 [7.6,12.4,'受け取った側は、予想より<br>［ずっとうれしかった］','Liu ほか（2023）ピッツバーグ大学'],
 [12.4,16.6,'「今さら迷惑かも」と、<br>つい［送らずに終わる］','']];
function render(t){base(t);t_=t;
  const q=ease(cl((t-4.4)/2.4));env.visible=t>3.6&&t<7.9;env.position.set(-0.8+1.6*q,1.95+0.6*Math.sin(Math.PI*q),0.2);env.rotation.z=0.3*Math.sin(t*3);env.scale.setScalar(env.visible?ease(cl((t-3.6)/0.3)):0.001);
  hs.forEach((h,i)=>{const s0=8.0+i*0.25;const r=((t-s0)/1.6)%1;h.visible=t>s0;h.position.set(1.1+Math.sin(i*1.7)*0.4,1.9+r*1.1,0.0);h.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));});
  B.position.y=t>7.8&&t<12.4?0.12*Math.max(0,Math.sin(t*7)):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-1.1,2.35,0.4,3.6,7.8);tagAt('t1',1.1,2.35,0.0,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'076_reachout.html','w').write(p76)

# ---------- 077 ビューティフル・メス効果 ----------
p77=page(77,TOPQ('弱いところ、つい<br>［隠して］ない？','Why showing weakness looks like courage'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">自分：「かっこ悪い」</div><div class="tag" id="t1" style="background:#F2B33D;color:#fff">まわり：「勇気がある」</div>',
'''<div class="l">today's word</div><h1>ビューティフル・メス効果</h1><div class="r">The beautiful mess effect</div>
<div class="d">弱さを見せることは、<br>まわりからは<br>勇気に見える。</div>
<div class="box">失敗したら<br><b>「ごめん、ミスった」</b><br>と先に言う</div>
<div class="s">つい強がっちゃう人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,0.5);
const cloud=new THREE.Group();[[-0.18,0,0.16],[0.05,0.05,0.2],[0.25,-0.02,0.15]].forEach(([x,y,r])=>cloud.add(mesh(new THREE.SphereGeometry(r,16,12),std(0x8F8A86,{roughness:.6}),x,y,0)));cloud.position.set(0,2.35,0.5);S.add(cloud);
const star=mesh(new THREE.OctahedronGeometry(0.22,0),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.7,metalness:.3,roughness:.3}),0,2.35,0.5);S.add(star);
const obs=[-1.3,1.3].map((x,i)=>{const q=person(0xB9AEA4,x,-0.4);q.scale.setScalar(0.7);q.rotation.y=i?-0.6:0.6;return q;});
const CAPS=[[3.0,7.6,'「失敗を認める」などの場面で、<br>［自分と他人の見え方］を比べた',''],
 [7.6,12.4,'まわりから見ると、<br>弱さより［勇気］に見えた','Bruk ほか（2018）マンハイム大学'],
 [12.4,16.6,'自分の弱さだけ、<br>つい［悪く見える］','']];
function render(t){base(t);t_=t;
  const c=ease(cl((t-3.4)/0.5))*(1-ease(cl((t-7.8)/0.4)));cloud.visible=c>0.01;cloud.scale.setScalar(Math.max(.001,c));cloud.position.x=0.05*Math.sin(t*2);
  const s=ease(cl((t-8.0)/0.5));star.visible=s>0.01;star.scale.setScalar(Math.max(.001,s*(1+0.1*Math.sin(t*5))));star.rotation.y=t*1.5;
  P.rotation.x=t>3.4&&t<7.8?0.12:0;
  obs.forEach((q,i)=>{q.position.y=t>8.0&&t<12.4?0.08*Math.max(0,Math.sin(t*6+i)):0;});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);
  tagAt('t0',0,2.8,0.5,3.8,7.8);tagAt('t1',0,2.8,0.5,8.3,16.3);
  caps(t,CAPS);}
''')
open(D2+'077_beautifulmess.html','w').write(p77)
print('ok')
