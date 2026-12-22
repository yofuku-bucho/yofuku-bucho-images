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
# ---------- 098 感謝の過小評価 ----------
p98=page(98,TOPQ('「ありがとう」、つい<br>［言わずに］済ませてない？','Why we underestimate a thank-you'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">自分：「重いかな…」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">相手：「すごくうれしい！」</div>',
'''<div class="l">today's word</div><h1>感謝の過小評価</h1><div class="r">Undervaluing gratitude</div>
<div class="d">感謝を伝えると、<br>相手は思っているより<br>ずっと喜んでいる。</div>
<div class="box">今日1人に<br><b>「ありがとう」を一言</b><br>送ってみる</div>
<div class="s">つい照れて言えない人に送って</div>''',
TAGJS+TWO+'''
const env=new THREE.Group();env.add(mesh(new RoundedBoxGeometry(0.42,0.28,0.04,2,0.02),std(0xFBF8F4,{roughness:.4}),0,0,0));env.add(mesh(new THREE.CylinderGeometry(0.05,0.05,0.02,20),std(0xE8735F,{roughness:.4}),0,0,0.03));env.children[1].rotation.x=Math.PI/2;S.add(env);
const hs=[];for(let i=0;i<7;i++){const h=mesh(new THREE.SphereGeometry(0.08,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const blush=mesh(new THREE.SphereGeometry(0.12,14,10),std(0x8A7F76,{roughness:.6}),-0.75,2.15,0.5);S.add(blush);
const CAPS=[[3.0,7.6,'感謝の手紙を書いてもらい、<br>受け取った人の［気持ち］を予想させた',''],
 [7.6,12.4,'相手は予想より［ずっとうれしく］、<br>気まずさも少なかった','Kumar & Epley（2018）シカゴ大学'],
 [12.4,16.6,'伝えるほうだけが、つい<br>［照れ］を大きく見積もる','']];
function render(t){base(t);t_=t;
  const f=ease(cl((t-4.2)/2.2));env.visible=t>3.4&&t<7.4;env.position.set(-0.75+1.5*f,1.6+0.5*Math.sin(Math.PI*f),0.4);env.rotation.z=0.3*Math.sin(t*3);
  blush.visible=t>3.6&&t<7.8;blush.scale.setScalar(0.8+0.1*Math.sin(t*6));
  hs.forEach((h,i)=>{const s0=7.8+i*0.15;const q=ease(cl((t-s0)/0.5));h.visible=q>0.01;const ang=i/7*Math.PI*2+t*0.6;h.position.set(0.75+0.55*Math.cos(ang),1.6+0.5*Math.sin(ang)+0.1*Math.sin(t*4+i),0.3);h.scale.setScalar(Math.max(.001,q*(1+0.15*Math.sin(t*6+i))));});
  B.position.y=t>7.8?0.06*Math.abs(Math.sin(t*5)):0;
  '''+CAMR+'''
  tagAt('t0',-0.75,2.6,0.3,3.6,7.8);tagAt('t1',0.75,2.75,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'098_gratitude.html','w').write(p98)

# ---------- 099 自己中心性バイアス ----------
p99=page(99,TOPQ('家事、つい［自分のほうが］<br>やってると思ってない？','Why we overestimate our share'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「私が60%」</div><div class="tag" id="t1" style="background:#E0A21F;color:#fff">「私が60%」</div><div class="tag" id="t2" style="background:#E8735F;color:#fff">合計120%</div>',
'''<div class="l">today's word</div><h1>自己中心性バイアス</h1><div class="r">The egocentric bias</div>
<div class="d">自分のがんばりは<br>よく見えるので、<br>つい多めに数えてしまう。</div>
<div class="box">不満が出たら<br><b>相手がしてくれたこと</b>を<br>3つ挙げてみる</div>
<div class="s">つい「私ばっかり」と思う人に送って</div>''',
TAGJS+TWO+'''
const sa=[],sb=[];for(let i=0;i<6;i++){const a=mesh(new RoundedBoxGeometry(0.42,0.16,0.32,2,0.04),std(0x5B7BE0,{roughness:.4}),-0.32,0.08+i*0.17,-0.5);S.add(a);sa.push(a);const b=mesh(new RoundedBoxGeometry(0.42,0.16,0.32,2,0.04),std(0xF2B33D,{roughness:.4}),0.32,0.08+i*0.17,-0.5);S.add(b);sb.push(b);}
const CAPS=[[3.0,7.6,'夫婦に、家事などを<br>［自分がした割合］で答えてもらった',''],
 [7.6,12.4,'2人の答えを足すと、<br>多くが［100%を超えて］いた','Ross & Sicoly（1979）ウォータールー大学'],
 [12.4,16.6,'自分の苦労は見えやすく、<br>つい［相手の分］を小さく見る','']];
function render(t){base(t);t_=t;
  sa.forEach((m,i)=>{const q=ease(cl((t-3.5-i*0.35)/0.3));m.visible=q>0.01;m.scale.setScalar(Math.max(.001,q));});
  sb.forEach((m,i)=>{const q=ease(cl((t-5.2-i*0.35)/0.3));m.visible=q>0.01;m.scale.setScalar(Math.max(.001,q));});
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,4.2,16.3);tagAt('t1',0.75,2.3,0.3,6.0,16.3);tagAt('t2',0,1.35,-0.5,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'099_egocentric.html','w').write(p99)

# ---------- 100 確証バイアス ----------
p100=page(100,TOPQ('苦手な人の、つい<br>［悪いところ］ばかり見てない？','Why we only see what we expect'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「この人、苦手かも」</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">いいところは見えない</div>',
'''<div class="l">today's word</div><h1>確証バイアス</h1><div class="r">The confirmation bias</div>
<div class="d">一度思いこむと、<br>それに合う証拠ばかり<br>つい集めてしまう。</div>
<div class="box">苦手な人の<br><b>いいところを1つ</b><br>探してみる</div>
<div class="s">つい決めつけちゃう人に送って</div>''',
TAGJS+TWO+'''
const lens=new THREE.Group();lens.add(mesh(new THREE.TorusGeometry(0.2,0.035,10,36),std(0x333333,{metalness:.4,roughness:.3}),0,0,0));lens.add(mesh(new THREE.CircleGeometry(0.19,32),std(0xDDEEF5,{transparent:true,opacity:0.45,roughness:.1}),0,0,0));const hd=mesh(new RoundedBoxGeometry(0.06,0.3,0.06,2,0.02),std(0x333333),0,-0.33,0);lens.add(hd);lens.position.set(-0.3,1.7,0.6);S.add(lens);
const dots=[];for(let i=0;i<6;i++){const red=i%2==0;const d=mesh(new THREE.SphereGeometry(0.09,14,10),std(red?0xE8735F:0x3FA7A0,{emissive:red?0xE8735F:0x3FA7A0,emissiveIntensity:0.4,transparent:true,opacity:1}),0,0,0);d.userData.red=red;S.add(d);dots.push(d);}
const CAPS=[[3.0,7.6,'相手が［外向的か］確かめるため、<br>質問を選ばせた',''],
 [7.6,12.4,'［外向的だと示す質問］ばかり<br>選んでいた','Snyder & Swann（1978）ミネソタ大学'],
 [12.4,16.6,'一度思いこむと、つい<br>［合う証拠］ばかり集める','']];
function render(t){base(t);t_=t;
  dots.forEach((d,i)=>{const ang=i/6*Math.PI*2+t*0.5;const q=ease(cl((t-3.6-i*0.12)/0.4));d.visible=q>0.01;d.position.set(0.75+0.5*Math.cos(ang),1.5+0.55*Math.sin(ang),0.3);
    const fade=d.userData.red?1:1-0.85*ease(cl((t-8.0)/0.8));const big=d.userData.red?1+0.4*ease(cl((t-8.0)/0.8)):1;d.material.opacity=fade;d.scale.setScalar(Math.max(.001,q*big));});
  const red=dots.filter(d=>d.userData.red);const k=Math.floor(t*0.8)%3;const tg=red[k].position;lens.position.x+=(tg.x-0.35-lens.position.x)*0.12;lens.position.y+=(tg.y-lens.position.y)*0.12;lens.visible=t>4.2;
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.8);tagAt('t1',0.75,2.3,0.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'100_confirmation.html','w').write(p100)

# ---------- 101 メンタル・アカウンティング ----------
p101=page(101,TOPQ('ボーナス、つい<br>［気が大きく］なってない？','Why bonus money slips away'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">給料：大事に</div><div class="tag" id="t1" style="background:#E0A21F;color:#fff">ボーナス：パーッと</div>',
'''<div class="l">today's word</div><h1>メンタル・アカウンティング</h1><div class="r">Mental accounting</div>
<div class="d">同じお金でも、<br>心の中のラベルで<br>使い方が変わる。</div>
<div class="box">ボーナスも<br><b>「給料と同じお金」</b><br>と考えてみる</div>
<div class="s">年末につい使いすぎる人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,1.0);
function jar(x){const G=new THREE.Group();G.add(mesh(new THREE.CylinderGeometry(0.42,0.42,0.9,32,1,true),std(0xDDEEF5,{transparent:true,opacity:0.35,roughness:.1,side:THREE.DoubleSide}),0,0.45,0));G.add(mesh(new THREE.CylinderGeometry(0.44,0.44,0.05,32),std(0xCFC6BC,{roughness:.5}),0,0.02,0));G.position.set(x,0,-0.1);S.add(G);return G;}
jar(-0.85);jar(0.85);
const coinG=new THREE.CylinderGeometry(0.2,0.2,0.05,24),coinM=std(0xF2B33D,{metalness:.5,roughness:.3});
const cl_=[],cr=[];for(let i=0;i<10;i++){const a=mesh(coinG,coinM,-0.85,0.07+i*0.06,-0.1);S.add(a);cl_.push(a);const b=mesh(coinG,coinM,0.85,0.07+i*0.06,-0.1);S.add(b);cr.push(b);}
const CAPS=[[3.0,7.6,'同じ額でも［思いがけない］お金と<br>予定どおりのお金で比べた',''],
 [7.6,12.4,'思いがけないお金のほうが、<br>［使われやすかった］','Arkes ほか（1994）オハイオ大学'],
 [12.4,16.6,'お金に心の［ラベル］を貼り、<br>つい使い方を変える','']];
function render(t){base(t);t_=t;
  cr.forEach((c,i)=>{const j=9-i;const s0=8.0+j*0.35;const q=cl((t-s0)/0.9);if(q<=0){c.visible=true;c.position.set(0.85,0.07+i*0.06,-0.1);c.rotation.set(0,0,0);}else if(q<1){c.visible=true;c.position.set(0.85+1.2*q,0.07+i*0.06+1.6*Math.sin(Math.PI*q*0.8)+0.6*q,-0.1+0.5*q);c.rotation.x=q*6;c.rotation.z=q*3;}else c.visible=false;});
  P.rotation.y=t>8?0.5*Math.sin(t*2):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.0,0);R.render(S,cam);
  tagAt('t0',-0.85,1.35,-0.1,3.8,16.3);tagAt('t1',0.85,1.35,-0.1,4.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'101_bonus.html','w').write(p101)
print('ok')
