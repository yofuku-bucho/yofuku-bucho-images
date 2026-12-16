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
TWO='''const A=person(0x5B7BE0,-0.75,0.3),B=person(0xF2B33D,0.75,0.3);A.rotation.y=0.7;B.rotation.y=-0.7;'''
CAMR='''const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);'''
# ---------- 086 カクテルパーティー効果 ----------
p86=page(86,TOPQ('ざわざわの中でも、<br>つい［自分の名前］だけ聞こえない？','Why your name cuts through the noise'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">ざわざわ…</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">「〇〇さん！」</div>',
'''<div class="l">today's word</div><h1>カクテルパーティー効果</h1><div class="r">The cocktail party effect</div>
<div class="d">聞いていないはずの会話でも、<br>自分の名前だけは<br>つい耳に入る。</div>
<div class="box">話しかけるときは<br><b>まず名前</b>を<br>呼んでみる</div>
<div class="s">つい名前を呼ばれると振り向く人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,0.6);
const crowd=[[-1.4,-0.6,0xB9AEA4],[-0.8,-1.2,0xC9BEB4],[0.9,-1.1,0xB9AEA4],[1.5,-0.5,0xC9BEB4],[0.3,-1.6,0xB9AEA4]].map(([x,z,c])=>{const q=person(c,x,z);q.scale.setScalar(0.75);return q;});
const caller=crowd[3];
const bub=[];for(let i=0;i<8;i++){const b=mesh(new THREE.SphereGeometry(0.06,12,8),std(0xBFB6AE,{roughness:.6}),0,0,0);S.add(b);bub.push(b);}
const wave=mesh(new THREE.TorusGeometry(0.3,0.03,8,40),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,0,0);S.add(wave);
const CAPS=[[3.0,7.6,'左右の耳に別の話を流し、<br>［片方だけ］に集中してもらった',''],
 [7.6,12.4,'聞いていない側でも、<br>［自分の名前］には気づいた','Moray（1959）オックスフォード大学'],
 [12.4,16.6,'自分に関係ある言葉は、<br>つい［脳が拾ってしまう］','']];
function render(t){base(t);t_=t;
  bub.forEach((b,i)=>{const q=crowd[i%5];const r=((t*0.8+i*0.37)%1);b.position.set(q.position.x+0.2,1.5+r*0.6,q.position.z);b.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));});
  const w=t>7.8?((t-7.8)*0.9)%1:0;wave.visible=t>7.8;wave.position.set(1.5-1.5*w,1.6,-0.5+1.1*w);wave.scale.setScalar(Math.max(.001,0.6+w));
  P.rotation.y=t>8.4?0.6*ease(cl((t-8.4)/0.5)):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-0.8,1.95,-1.2,3.6,7.6);tagAt('t1',1.5,1.95,-0.5,8.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'086_cocktail.html','w').write(p86)

# ---------- 087 幸せの伝染 ----------
p87=page(87,TOPQ('機嫌がいい人のそばで、<br>つい［機嫌よく］なってない？','Why happiness spreads'),
'<div class="tag" id="t0" style="background:#F2B33D;color:#fff">幸せな人</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">友だちの友だちまで</div>',
'''<div class="l">today's word</div><h1>幸せの伝染</h1><div class="r">Happiness contagion</div>
<div class="d">幸せは、<br>友だちの友だちの友だちまで<br>つい伝わっていく。</div>
<div class="box">まず自分が<br><b>機嫌よく</b>いることが<br>まわりへのプレゼント</div>
<div class="s">つい人の機嫌にうつされる人に送って</div>''',
TAGJS+'''
const pos=[[0,0.4],[-1.0,-0.1],[1.0,-0.1],[-1.7,-0.9],[1.7,-0.9],[0,-1.2]];
const ppl=pos.map(([x,z],i)=>{const q=person(0xB9AEA4,x,z);q.scale.setScalar(i==0?1:0.8);return q;});
const cols=[0xF2B33D,0xF08AA8,0x3FA7A0,0x5B7BE0,0xE8735F,0xF2B33D];
ppl.forEach(q=>q.traverse(o=>{if(o.material)o.material=o.material.clone();}));
const base0=new THREE.Color(0xB9AEA4);
const lit=pos.map(([x,z],i)=>{const m=mesh(new THREE.SphereGeometry(0.1,14,10),std(cols[i],{emissive:cols[i],emissiveIntensity:0.6}),x,i==0?2.2:1.85,z);S.add(m);return m;});
const CAPS=[[3.0,7.6,'約5,000人のつながりを、<br>［20年分］追いかけた',''],
 [7.6,12.4,'幸せな人の近くにいると、<br>［自分も幸せ］になりやすかった','Fowler & Christakis（2008）ハーバード大学ほか'],
 [12.4,16.6,'その影響は、友だちの友だちの<br>［友だち］まで届いた','']];
const ord=[0,1,2,5,3,4],st=[3.4,8.0,8.5,9.4,12.6,13.0];
function render(t){base(t);t_=t;
  ord.forEach((k,j)=>{const on=ease(cl((t-st[j])/0.4));lit[k].visible=on>0.01;lit[k].scale.setScalar(Math.max(.001,on*(1+0.15*Math.sin(t*5+k))));{const c=base0.clone().lerp(new THREE.Color(cols[k]),on);ppl[k].traverse(o=>{if(o.material&&o.material.color)o.material.color.copy(c);});}ppl[k].position.y=on>0.9?0.05*Math.max(0,Math.sin(t*6+k)):0;});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.7,Math.cos(a)*dist);cam.lookAt(0,1.0,-0.3);R.render(S,cam);
  tagAt('t0',0,2.55,0.4,3.6,7.6);tagAt('t1',0,2.2,-1.2,12.8,16.3);
  caps(t,CAPS);}
''')
open(D2+'087_happy.html','w').write(p87)

# ---------- 088 余計な謝罪 ----------
p88=page(88,TOPQ('「雨の中ごめんね」に、<br>つい［心を開いて］ない？','Why a needless apology builds trust'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「スマホ貸して」→ 9%</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">「雨の中ごめんね」→ 47%</div>',
'''<div class="l">today's word</div><h1>余計な謝罪の効果</h1><div class="r">The superfluous apology</div>
<div class="d">自分のせいではないことへの<br>「ごめんね」で、<br>人はつい心を開く。</div>
<div class="box">頼みごとの前に<br><b>「寒い中ごめんね」</b><br>と一言そえる</div>
<div class="s">つい「ごめんね」が言えない人に送って</div>''',
TAGJS+TWO+'''
const drops=[];for(let i=0;i<26;i++){const d=mesh(new THREE.CylinderGeometry(0.012,0.012,0.16,6),std(0x7FA8D8,{roughness:.3}),0,0,0);S.add(d);drops.push(d);}
const umb=new THREE.Group();const top=mesh(new THREE.SphereGeometry(0.5,24,12,0,Math.PI*2,0,Math.PI/2),std(0xE8735F,{roughness:.4}),0,0,0);umb.add(top);umb.add(mesh(new THREE.CylinderGeometry(0.015,0.015,0.6,8),std(0x555555),0,-0.3,0));umb.position.set(-0.75,2.4,0.3);S.add(umb);
const phone=mesh(new RoundedBoxGeometry(0.12,0.22,0.02,2,0.02),std(0x333333,{roughness:.3}),0.55,1.2,0.4);S.add(phone);
const g1=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0xB9AEA4,{roughness:.4}),-0.25,0,-1.0);S.add(g1);
const g2=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0x3FA7A0,{roughness:.4}),0.25,0,-1.0);S.add(g2);
function bar(m,h){h=Math.max(.001,h);m.scale.y=h;m.position.y=h/2;}
const CAPS=[[3.0,7.6,'雨の日の駅で、知らない人に<br>［スマホを貸して］と頼んだ',''],
 [7.6,12.4,'「雨の中ごめんね」を足すと、<br>貸してくれる人が［約5倍］に','Brooks ほか（2014）ハーバード大学'],
 [12.4,16.6,'「気づかってくれる人」と感じて、<br>つい［信頼してしまう］','']];
function render(t){base(t);t_=t;
  drops.forEach((d,i)=>{const x=-2+((i*0.37)%4),z=-1.5+((i*0.53)%2.5);const y=3.2-((t*2.2+i*0.31)%3.2);d.position.set(x,y,z);});
  bar(g1,0.25*ease(cl((t-7.8)/0.6)));bar(g2,1.3*ease(cl((t-8.6)/0.8)));
  phone.visible=t>3.6;phone.position.x=0.55-0.9*ease(cl((t-9.0)/1.0));
  '''+CAMR+'''
  tagAt('t0',-0.25,0.75,-1.0,8.0,16.3);tagAt('t1',0.25,1.8,-1.0,8.8,16.3);
  caps(t,CAPS);}
''')
open(D2+'088_apology.html','w').write(p88)

# ---------- 089 特性転移 ----------
p89=page(89,TOPQ('人の悪口を言うと、つい<br>［自分の印象］まで下がってない？','Why what you say about others sticks to you'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「あの人、意地悪だよね」</div><div class="tag" id="t1" style="background:#E8735F;color:#fff">聞いた人：この人が意地悪？</div>',
'''<div class="l">today's word</div><h1>特性転移</h1><div class="r">Spontaneous trait transference</div>
<div class="d">人について話した特徴は、<br>話した本人のイメージに<br>つい重なってしまう。</div>
<div class="box">人をほめると<br><b>自分の印象</b>も<br>上がる</div>
<div class="s">つい人のうわさ話をしちゃう人に送って</div>''',
TAGJS+TWO+'''
const third=person(0xB9AEA4,0,-1.3);third.scale.setScalar(0.65);
const cloud=new THREE.Group();[[-0.15,0,0.13],[0.05,0.04,0.17],[0.22,-0.02,0.12]].forEach(([x,y,r])=>cloud.add(mesh(new THREE.SphereGeometry(r,14,10),std(0x8F8A86,{roughness:.6}),x,y,0)));S.add(cloud);
const CAPS=[[3.0,7.6,'ある人が［他人について］話す<br>動画を見せた',''],
 [7.6,12.4,'話された特徴が、［話した本人］の<br>印象になっていた','Skowronski ほか（1998）オハイオ州立大学'],
 [12.4,16.6,'言葉と話し手を、脳は<br>つい［セットで覚える］','']];
function render(t){base(t);t_=t;
  const q=ease(cl((t-3.6)/1.2));const back=ease(cl((t-8.0)/1.2));
  cloud.visible=t>3.4;cloud.position.set(t<8.0?-0.5+1.3*q:0.8-1.55*back,t<8.0?2.2:2.2+0.2*back,0.3);
  cloud.scale.setScalar(t>3.4?1:0.001);
  B.rotation.x=t>8.6&&t<12.4?-0.08:0;
  '''+CAMR+'''
  tagAt('t0',-0.75,2.75,0.3,3.6,7.8);tagAt('t1',0.75,2.75,0.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'089_transfer.html','w').write(p89)
print('ok')
