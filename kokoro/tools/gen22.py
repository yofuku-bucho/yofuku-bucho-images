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
# ---------- 090 見つめ合う効果 ----------
p90=page(90,TOPQ('目を見て話すの、<br>つい［避けて］ない？','Why eye contact brings people closer'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">目をそらす</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">2分見つめ合う</div>',
'''<div class="l">today's word</div><h1>見つめ合う効果</h1><div class="r">The power of mutual gaze</div>
<div class="d">目を合わせるだけで、<br>相手への親しみは<br>つい強くなる。</div>
<div class="box">話すときは<br><b>相づちのたびに</b><br>目を合わせる</div>
<div class="s">つい目をそらしちゃう人に送って</div>''',
TAGJS+TWO+'''
const beam=mesh(new THREE.CylinderGeometry(0.02,0.02,1.2,8),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.7}),0,1.62,0.3);beam.rotation.z=Math.PI/2;S.add(beam);
const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.08,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'初対面の2人に、［2分間］<br>相手の目を見つめてもらった',''],
 [7.6,12.4,'見つめ合ったペアは、相手への<br>［好意］が強くなった','Kellerman ほか（1989）'],
 [12.4,16.6,'目が合うと、つい<br>［心の距離］も縮まる','']];
function render(t){base(t);t_=t;
  const look=t>7.6;A.rotation.y=look?0.7+0.3:0.7-0.9*ease(cl((t-3.2)/0.4))*(t<7.6?1:0);B.rotation.y=-0.7;
  if(look){A.rotation.y=1.2;B.rotation.y=-1.2;}
  beam.visible=look;beam.scale.setScalar(look?1:0.001);beam.material.emissiveIntensity=0.5+0.3*Math.sin(t*6);
  hs.forEach((h,i)=>{const s0=8.4+i*0.4;const r=((t-s0)/1.6)%1;h.visible=t>s0;h.position.set(Math.sin(i*1.7)*0.4,1.9+r*0.9,0.3);h.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));});
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.6);tagAt('t1',0,2.35,0.3,8.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'090_gaze.html','w').write(p90)

# ---------- 091 次は自分効果 ----------
p91=page(91,TOPQ('自己紹介の直前、<br>つい［上の空］になってない？','Why we forget what was said just before our turn'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">前の人の話…</div><div class="tag" id="t1" style="background:#E8735F;color:#fff">次は自分！</div>',
'''<div class="l">today's word</div><h1>次は自分効果</h1><div class="r">The next-in-line effect</div>
<div class="d">自分の番の直前に聞いた話は、<br>人はつい<br>ほとんど覚えていない。</div>
<div class="box">名前を覚えたいなら<br><b>自分の番のあと</b>に<br>もう一度聞く</div>
<div class="s">つい人の名前を忘れる人に送って</div>''',
TAGJS+'''
const xs=[-1.5,-0.5,0.5,1.5];const ppl=xs.map((x,i)=>{const q=person([0xB9AEA4,0xF2B33D,0x5B7BE0,0xB9AEA4][i],x,0.2);q.scale.setScalar(0.85);return q;});
const spot=mesh(new THREE.CylinderGeometry(0.45,0.45,0.02,32),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.5,transparent:true,opacity:0.7}),-0.5,0.02,0.2);S.add(spot);
const fog=mesh(new THREE.SphereGeometry(0.18,16,12),std(0xBFB6AE,{transparent:true,opacity:0.8,roughness:.6}),0.5,2.0,0.2);S.add(fog);
const CAPS=[[3.0,7.6,'輪になって、1人ずつ順番に<br>［言葉を読み上げ］てもらった',''],
 [7.6,12.4,'自分の［直前の人］の言葉だけ、<br>とくに覚えていなかった','Brenner（1973）'],
 [12.4,16.6,'自分の番の準備で、<br>つい［頭がいっぱい］になる','']];
function render(t){base(t);t_=t;
  spot.position.x=t<12.4?-0.5:0.5;
  ppl[1].position.y=t>3.4&&t<12.4?0.04*Math.max(0,Math.sin(t*8)):0;
  const f=t>7.8?0.8+0.2*Math.sin(t*4):0;fog.visible=f>0;fog.scale.setScalar(Math.max(.001,f*1.6));
  ppl[2].rotation.z=t>7.8&&t<12.4?0.04*Math.sin(t*10):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-0.5,2.0,0.2,3.6,12.4);tagAt('t1',0.5,2.45,0.2,8.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'091_nextinline.html','w').write(p91)

# ---------- 092 上方比較 ----------
p92=page(92,TOPQ('SNSを見て、つい<br>［落ちこんで］ない？','Why scrolling makes us feel worse'),
'<div class="tag" id="t0" style="background:#F2B33D;color:#fff">キラキラ投稿</div><div class="tag" id="t1" style="background:#8A7F76;color:#fff">自分はダメかも…</div>',
'''<div class="l">today's word</div><h1>上方比較</h1><div class="r">Upward social comparison</div>
<div class="d">SNSで自分より上の人を見ると、<br>自己評価は<br>つい下がってしまう。</div>
<div class="box">投稿は<br><b>「いちばんいい瞬間」</b><br>だけだと思い出す</div>
<div class="s">ついSNSで落ちこむ人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,-0.6,0.6);P.rotation.y=0.5;
const ph=mesh(new RoundedBoxGeometry(0.9,1.5,0.06,3,0.08),std(0x222222,{roughness:.3}),0.7,1.5,0.0);ph.rotation.y=-0.3;S.add(ph);
const scr=mesh(new RoundedBoxGeometry(0.8,1.35,0.02,3,0.06),std(0xFBF8F4,{emissive:0xFBF8F4,emissiveIntensity:0.2}),0.72,1.5,0.04);scr.rotation.y=-0.3;S.add(scr);
const stars=[];for(let i=0;i<5;i++){const s=mesh(new THREE.OctahedronGeometry(0.08,0),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.8}),0,0,0);S.add(s);stars.push(s);}
const cloud=new THREE.Group();[[-0.15,0,0.13],[0.05,0.04,0.17],[0.22,-0.02,0.12]].forEach(([x,y,r])=>cloud.add(mesh(new THREE.SphereGeometry(r,14,10),std(0x8F8A86,{roughness:.6}),x,y,0)));cloud.position.set(-0.6,2.35,0.6);S.add(cloud);
const CAPS=[[3.0,7.6,'SNSの［使い方］と<br>［自己評価］の関係を調べた',''],
 [7.6,12.4,'自分より上の人を見るほど、<br>［自己評価が低く］なった','Vogel ほか（2014）トレド大学'],
 [12.4,16.6,'他人の「いちばんいい瞬間」と、<br>つい［ふだんの自分］を比べる','']];
function render(t){base(t);t_=t;
  stars.forEach((s,i)=>{s.visible=t>3.4;s.position.set(0.72+Math.sin(t*2+i*1.3)*0.3,1.5+Math.cos(t*1.5+i)*0.5,0.12);s.rotation.y=t*3;});
  const c=ease(cl((t-8.0)/0.5));cloud.visible=c>0.01;cloud.scale.setScalar(Math.max(.001,c));
  P.rotation.x=t>8.0?0.12:0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);
  tagAt('t0',0.72,2.45,0.0,3.6,16.3);tagAt('t1',-0.6,2.8,0.6,8.3,16.3);
  caps(t,CAPS);}
''')
open(D2+'092_sns.html','w').write(p92)

# ---------- 093 近接の効果 ----------
p93=page(93,TOPQ('席が近い人と、つい<br>［仲良く］なってない？','Why closeness creates friendship'),
'<div class="tag" id="t0" style="background:#3FA7A0;color:#fff">となりの部屋</div><div class="tag" id="t1" style="background:#8A7F76;color:#fff">遠い部屋</div>',
'''<div class="l">today's word</div><h1>近接の効果</h1><div class="r">The proximity effect</div>
<div class="d">物理的に近い人ほど、<br>人はつい<br>仲良くなる。</div>
<div class="box">仲良くなりたい人の<br><b>近くの席</b>に<br>座ってみる</div>
<div class="s">つい席がとなりの人と仲良くなる人に送って</div>''',
TAGJS+'''
const doors=[-1.6,-0.8,0,0.8,1.6].map((x,i)=>{const d=mesh(new RoundedBoxGeometry(0.5,0.9,0.06,2,0.03),std([0xC98E5E,0xD9A070][i%2],{roughness:.5}),x,0.45,-1.4);S.add(d);return d;});
const A=person(0x5B7BE0,-0.8,-0.6),B=person(0xF2B33D,0,-0.6),C=person(0xB9AEA4,1.6,-0.6);A.scale.setScalar(0.8);B.scale.setScalar(0.8);C.scale.setScalar(0.8);
const link=mesh(new THREE.TorusGeometry(0.4,0.03,8,40,Math.PI),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),-0.4,1.55,-0.6);S.add(link);
const CAPS=[[3.0,7.6,'学生寮で、［誰と友だちになったか］を<br>部屋の位置と比べた',''],
 [7.6,12.4,'となりの部屋の人と、<br>［いちばん友だち］になっていた','Festinger ほか（1950）MIT'],
 [12.4,16.6,'よく顔を合わせるだけで、<br>つい［親しみ］がわく','']];
function render(t){base(t);t_=t;
  const lk=ease(cl((t-8.0)/0.8));link.visible=lk>0.01;link.scale.setScalar(Math.max(.001,lk));
  A.position.x=-0.8+0.15*ease(cl((t-8.0)/1));B.position.x=-0.15*ease(cl((t-8.0)/1));
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,0.9,-0.6);R.render(S,cam);
  tagAt('t0',-0.4,2.0,-0.6,3.6,16.3);tagAt('t1',1.6,1.7,-0.6,4.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'093_proximity.html','w').write(p93)
print('ok')
