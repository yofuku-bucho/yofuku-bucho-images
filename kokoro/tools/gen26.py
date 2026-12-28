exec(open('/mnt/project-files/kokoro/cg/common.py').read())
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
# ---------- 106 楽観バイアス ----------
p106=page(106,TOPQ('来年こそ、つい<br>［うまくいく］と思ってない？','Why we always believe next year will be better'),
'<div class="tag" id="t0" style="background:#3FA7A0;color:#fff">良い知らせ：信じる</div><div class="tag" id="t1" style="background:#6B6460;color:#fff">悪い知らせ：聞き流す</div>',
'''<div class="l">today's word</div><h1>楽観バイアス</h1><div class="r">The optimism bias</div>
<div class="d">自分の未来は、<br>実際より<br>つい明るく見積もる。</div>
<div class="box">来年の目標は<br><b>「うまくいかない日」</b><br>の作戦も決めておく</div>
<div class="s">毎年「来年こそ」と言う人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,0.6);
const cal=new THREE.Group();cal.add(mesh(new RoundedBoxGeometry(0.7,0.55,0.05,2,0.03),std(0xFBF8F4,{roughness:.4}),0,0,0));cal.add(mesh(new RoundedBoxGeometry(0.7,0.14,0.06,2,0.03),std(0xE8735F,{roughness:.4}),0,0.21,0.005));cal.position.set(1.25,1.5,-1.0);S.add(cal);
const orbs=[];for(let i=0;i<8;i++){const g=i%2==0;const o=mesh(new THREE.SphereGeometry(0.09,14,10),std(g?0x3FA7A0:0x4A4542,{emissive:g?0x3FA7A0:0x000000,emissiveIntensity:0.4}),0,0,0);o.userData.g=g;o.userData.side=(i%4<2)?-1:1;S.add(o);orbs.push(o);}
const glow=mesh(new THREE.SphereGeometry(0.32,20,14),std(0x3FA7A0,{emissive:0x3FA7A0,emissiveIntensity:0.6,transparent:true,opacity:0.25}),0,1.88,0.6);S.add(glow);
const CAPS=[[3.0,7.6,'病気などの［悪いことが起きる確率］を<br>予想させ、本当の数字を見せた',''],
 [7.6,12.4,'良い知らせでは予想を直したが、<br>［悪い知らせ］はあまり直さなかった','Sharot ほか（2011）ロンドン大学'],
 [12.4,16.6,'だから、つい<br>［来年こそ］と信じてしまう','']];
function render(t){base(t);t_=t;
  orbs.forEach((o,i)=>{const s0=3.6+i*0.55;const q=cl((t-s0)/1.2);o.visible=q>0&&q<1;const sd=o.userData.side;
    if(o.userData.g){o.position.set(sd*(1.3-1.3*q),1.9+0.4*Math.sin(Math.PI*q),0.6);o.scale.setScalar(Math.max(.001,1-0.7*q));}
    else{const qq=q<0.5?q*2:1-(q-0.5)*2;o.position.set(sd*(1.3-0.95*qq),1.9+0.3*Math.sin(Math.PI*q),0.6);o.scale.setScalar(1);}});
  const gl=0.25+0.25*ease(cl((t-5)/6));glow.material.opacity=t>4?gl:0;glow.scale.setScalar(1+0.08*Math.sin(t*4));
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);
  tagAt('t0',-1.0,2.3,0.6,4.0,16.3);tagAt('t1',1.0,2.3,0.6,4.6,16.3);
  caps(t,CAPS);}
''')
open(D2+'106_optimism.html','w').write(p106)

# ---------- 107 ゲイン・ロス効果 ----------
p107=page(107,TOPQ('最初そっけない人に、つい<br>［ハマって］ない？','Why a cold start can win you over'),
'<div class="tag" id="t0" style="background:#6B6460;color:#fff">はじめ：そっけない</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">あとから：やさしい</div>',
'''<div class="l">today's word</div><h1>ゲイン・ロス効果</h1><div class="r">The gain-loss effect</div>
<div class="d">評価が下から上に変わると、<br>ずっと良い人より<br>つい好きになる。</div>
<div class="box">ほめるなら<br><b>「前より良くなった」</b><br>と変化を伝える</div>
<div class="s">ギャップに弱い人に送って</div>''',
TAGJS+TWO+'''
const bars=[];for(let i=0;i<5;i++){const v=[0.25,0.3,0.55,0.85,1.0][i];const b=mesh(new RoundedBoxGeometry(0.16,1,0.16,2,0.04),std(i<2?0x8A7F76:0xF08AA8,{roughness:.4}),-0.4+i*0.2,0,-0.6);b.userData.v=v;S.add(b);bars.push(b);}
const hs=[];for(let i=0;i<5;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'相手から聞こえる［自分への評価］を、<br>途中で変えてみた',''],
 [7.6,12.4,'悪い評価から［良い評価］に変わった<br>相手を、一番好きになった','Aronson & Linder（1965）ミネソタ大学'],
 [12.4,16.6,'上がった差のぶん、つい<br>［うれしさ］が大きくなる','']];
function render(t){base(t);t_=t;
  bars.forEach((b,i)=>{const q=ease(cl((t-3.6-i*0.8)/0.5));const h=Math.max(.001,b.userData.v*1.3*q);b.visible=q>0.01;b.scale.set(1,h,1);b.position.y=h/2;});
  hs.forEach((h,i)=>{const s0=8.2+i*0.3;const r=((t-s0)*0.5)%1;h.visible=t>s0;h.position.set(-0.75+0.08*i,2.0+0.5*r,0.3);h.scale.setScalar(Math.max(.001,(1-r)));});
  B.rotation.y=t<7.4?-1.6:-0.7;
  '''+CAMR+'''
  tagAt('t0',0.75,2.3,0.3,3.6,7.6);tagAt('t1',0.75,2.3,0.3,7.6,16.3);
  caps(t,CAPS);}
''')
open(D2+'107_gainloss2.html','w').write(p107)

# ---------- 108 好意の返報性 ----------
p108=page(108,TOPQ('好かれてると知ると、つい<br>［好きに］なってない？','Why we like people who like us'),
'<div class="tag" id="t0" style="background:#E0A21F;color:#fff">「あの人、あなたのこと好きみたい」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">気になってきた…</div>',
'''<div class="l">today's word</div><h1>好意の返報性</h1><div class="r">The reciprocity of liking</div>
<div class="d">好意を向けられると、<br>人は好意を<br>つい返したくなる。</div>
<div class="box">仲良くなりたい人には<br><b>「話せてうれしい」</b><br>と先に伝える</div>
<div class="s">好意をつい隠しちゃう人に送って</div>''',
TAGJS+TWO+'''
const h1=mesh(new THREE.SphereGeometry(0.14,18,12),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,0,0);S.add(h1);
const h2=mesh(new THREE.SphereGeometry(0.14,18,12),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,0,0);S.add(h2);
const CAPS=[[3.0,7.6,'相手が［自分を好きかどうか］を<br>伝えてから、印象を聞いた',''],
 [7.6,12.4,'好かれていると知った人ほど、<br>［相手を好き］になった','Aronson & Worchel（1966）テキサス大学'],
 [12.4,16.6,'好意を向けられると、つい<br>［好意を返したく］なる','']];
function render(t){base(t);t_=t;
  const q1=cl((t-4.0)/1.4);h1.visible=q1>0&&t<8.6;h1.position.set(0.75-1.5*ease(q1),1.9+0.4*Math.sin(Math.PI*q1)+0.35*ease(q1),0.3);
  const q2=cl((t-8.6)/1.4);h2.visible=q2>0;h2.position.set(-0.75+1.5*ease(q2),1.9+0.4*Math.sin(Math.PI*q2)+0.35*ease(q2),0.3);h2.scale.setScalar(q2>=1?1+0.15*Math.sin(t*6):1);
  A.position.y=t>8.4?0.05*Math.abs(Math.sin(t*5)):0;
  '''+CAMR+'''
  tagAt('t0',0,2.3,0.3,3.6,7.8);tagAt('t1',-0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'108_reciprocal.html','w').write(p108)

# ---------- 109 笑顔の効果 ----------
p109=page(109,TOPQ('笑顔の人に、つい<br>［話しかけたく］なってない？','Why a smile makes you more likable'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">真顔</div><div class="tag" id="t1" style="background:#F2B33D;color:#fff">笑顔：感じがいい</div>',
'''<div class="l">today's word</div><h1>笑顔の効果</h1><div class="r">The smile effect</div>
<div class="d">笑顔の人は、<br>魅力的で誠実だと<br>つい思われる。</div>
<div class="box">あいさつのときだけ<br><b>口角を上げる</b><br>ところから</div>
<div class="s">つい真顔になりがちな人に送って</div>''',
TAGJS+'''
const A=person(0x8A9BB8,-0.85,0.3),B=person(0xF2B33D,0.85,0.3);
function face(x){const G=new THREE.Group();G.position.set(x,1.7,0.52);S.add(G);const m=mesh(new THREE.TorusGeometry(0.08,0.018,8,20,Math.PI),std(0x333333,{roughness:.5}),0,-0.03,0);m.rotation.z=Math.PI;G.add(m);const flat=mesh(new RoundedBoxGeometry(0.16,0.025,0.02,2,0.01),std(0x333333),0,-0.05,0);G.add(flat);return {m,flat};}
const fa=face(-0.85),fb=face(0.85);fa.m.visible=false;fb.flat.visible=false;
const sp=[];for(let i=0;i<6;i++){const s=mesh(new THREE.OctahedronGeometry(0.06),std(0xF7E6B5,{emissive:0xF2B33D,emissiveIntensity:0.6}),0,0,0);S.add(s);sp.push(s);}
const CAPS=[[3.0,7.6,'笑顔と真顔の写真を見せて、<br>［その人の印象］を聞いた',''],
 [7.6,12.4,'笑顔の人のほうが、［魅力的］で<br>誠実だと思われた','Reis ほか（1990）ロチェスター大学'],
 [12.4,16.6,'笑顔を見ると、つい<br>［安心］してしまう','']];
function render(t){base(t);t_=t;
  fb.m.visible=t>3.4;fb.flat.visible=t<=3.4;
  sp.forEach((s,i)=>{const ang=i/6*Math.PI*2+t*1.2;const q=ease(cl((t-8.0)/0.5));s.visible=q>0.01;s.position.set(0.85+0.5*Math.cos(ang),1.6+0.45*Math.sin(ang),0.3);s.rotation.y=t*3;s.scale.setScalar(Math.max(.001,q));});
  B.position.y=t>8?0.04*Math.abs(Math.sin(t*4)):0;
  '''+CAMR+'''
  tagAt('t0',-0.85,2.3,0.3,3.6,16.3);tagAt('t1',0.85,2.3,0.3,4.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'109_smile.html','w').write(p109)
print('ok')
