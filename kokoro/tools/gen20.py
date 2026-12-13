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
# ---------- 082 フォローアップ質問 ----------
p82=page(82,TOPQ('会話で、つい<br>［質問しそびれて］ない？','Why follow-up questions make you likable'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">質問が少ない</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">「それでどうなったの？」</div>',
'''<div class="l">today's word</div><h1>質問の効果</h1><div class="r">The power of follow-up questions</div>
<div class="d">質問を多くする人ほど、<br>相手からつい<br>好かれやすい。</div>
<div class="box">相手の話に<br><b>「それで？」</b>と<br>1つ聞き返す</div>
<div class="s">つい自分ばかり話す人に送って</div>''',
TAGJS+TWO+'''
const qs=[];for(let i=0;i<6;i++){const q=mesh(new THREE.TorusGeometry(0.1,0.03,8,24,Math.PI*1.5),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0.3);S.add(q);qs.push(q);}
const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.085,14,10),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'初対面の会話で、<br>［質問の数］を変えて比べた',''],
 [7.6,12.4,'質問が多い人ほど、<br>相手から［好かれた］','Huang ほか（2017）ハーバード大学'],
 [12.4,16.6,'特に効くのは、話を深める<br>［聞き返し］の質問','']];
function render(t){base(t);t_=t;
  qs.forEach((q,i)=>{const s0=7.8+i*0.4;const r=((t-s0)/1.4)%1;q.visible=t>s0;q.position.set(-0.4+r*0.8,2.0+0.3*Math.sin(Math.PI*r),0.3);q.rotation.z=t*2;});
  hs.forEach((h,i)=>{const s0=8.4+i*0.35;const r=((t-s0)/1.6)%1;h.visible=t>s0;h.position.set(0.75+Math.sin(i*1.6)*0.35,1.9+r*1.0,0.3);h.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));});
  A.rotation.z=t>3.2&&t<7.6?0.03*Math.sin(t*6):0;
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.6);tagAt('t1',-0.75,2.3,0.3,8.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'082_question.html','w').write(p82)

# ---------- 083 4秒の沈黙 ----------
p83=page(83,TOPQ('会話の沈黙、<br>つい［怖く］ない？','Why a 4-second silence feels so long'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">……（4秒）</div><div class="tag" id="t1" style="background:#E8735F;color:#fff">「嫌われた？」</div>',
'''<div class="l">today's word</div><h1>4秒の沈黙</h1><div class="r">Awkward silence</div>
<div class="d">たった4秒の沈黙で、<br>人はつい<br>「受け入れられてない」と感じる。</div>
<div class="box">沈黙は<br><b>相手も同じ</b>。<br>一言目は軽くていい</div>
<div class="s">つい沈黙が怖い人に送って</div>''',
TAGJS+TWO+'''
const dots=[0,1,2].map(i=>{const d=mesh(new THREE.SphereGeometry(0.07,14,10),std(0x8A7F76,{roughness:.5}),-0.2+i*0.2,2.25,0.3);S.add(d);return d;});
const ring=mesh(new THREE.TorusGeometry(0.35,0.03,8,48),std(0xE8735F,{emissive:0xE8735F,emissiveIntensity:0.5}),0,2.25,0.3);S.add(ring);
const CAPS=[[3.0,7.6,'会話の途中に、<br>［4秒の沈黙］をはさんでみた',''],
 [7.6,12.4,'それだけで、［居心地の悪さ］や<br>「拒まれた」気持ちが強まった','Koudenburg ほか（2011）フローニンゲン大学'],
 [12.4,16.6,'流れが止まると、<br>つい［悪い意味］に受け取る','']];
function render(t){base(t);t_=t;
  dots.forEach((d,i)=>{d.visible=t>3.4&&t<12.4;d.scale.setScalar(1+0.4*Math.max(0,Math.sin(t*4-i)));});
  const rg=t>3.6&&t<7.6?cl((t-3.6)/4):0;ring.visible=rg>0;ring.scale.setScalar(Math.max(.001,rg));
  A.position.x=-0.75-0.15*ease(cl((t-7.8)/1.5))*(t<12.4?1:1-ease(cl((t-12.4)/1)));B.position.x=0.75+0.15*ease(cl((t-7.8)/1.5))*(t<12.4?1:1-ease(cl((t-12.4)/1)));
  A.rotation.x=t>7.8&&t<12.4?0.1:0;B.rotation.x=t>7.8&&t<12.4?0.1:0;
  '''+CAMR+'''
  tagAt('t0',0,2.6,0.3,3.6,7.6);tagAt('t1',-0.9,2.3,0.3,8.0,12.4);
  caps(t,CAPS);}
''')
open(D2+'083_silence.html','w').write(p83)

# ---------- 084 会話の終わりのズレ ----------
p84=page(84,TOPQ('会話、つい<br>［やめ時］を逃してない？','Why conversations rarely end when we want'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">もっと短くていい</div><div class="tag" id="t1" style="background:#F2B33D;color:#fff">もっと話したい</div>',
'''<div class="l">today's word</div><h1>会話の終わりのズレ</h1><div class="r">Conversations end at the wrong time</div>
<div class="d">会話が、2人とも<br>望んだ時間に終わることは<br>ほとんどない。</div>
<div class="box">迷ったら<br><b>「今日楽しかった、またね」</b><br>で切り上げる</div>
<div class="s">つい長電話しちゃう人に送って</div>''',
TAGJS+TWO+'''
const clk=new THREE.Group();clk.add(mesh(new THREE.CylinderGeometry(0.28,0.28,0.06,32),std(0xFBF8F4,{roughness:.4}),0,0,0));
const hand=mesh(new RoundedBoxGeometry(0.03,0.22,0.03,2,0.01),std(0x333333),0,0.11,0.05);const hp=new THREE.Group();hp.add(hand);clk.add(hp);clk.rotation.x=Math.PI/2;clk.position.set(0,2.55,0.3);S.add(clk);
const g1=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0x5B7BE0,{roughness:.4}),-0.25,0,-0.9);S.add(g1);
const g2=mesh(new RoundedBoxGeometry(0.22,1,0.22,3,0.05),std(0xF2B33D,{roughness:.4}),0.25,0,-0.9);S.add(g2);
function bar(m,h){h=Math.max(.001,h);m.scale.y=h;m.position.y=h/2;}
const CAPS=[[3.0,7.6,'会話のあとで、<br>［どのくらい話したかったか］を聞いた',''],
 [7.6,12.4,'2人とも「ちょうどいい」で<br>終わった会話は［約2%］だけ','Mastroianni ほか（2021）ハーバード大学'],
 [12.4,16.6,'相手の本音が分からず、<br>つい［やめ時を逃す］','']];
function render(t){base(t);t_=t;
  hp.rotation.z=-t*1.2;clk.scale.setScalar(t>3.2?1:0.001);
  bar(g1,0.9*ease(cl((t-7.8)/0.8)));bar(g2,1.6*ease(cl((t-8.6)/0.8)));
  '''+CAMR+'''
  tagAt('t0',-0.25,1.2,-0.9,8.2,16.3);tagAt('t1',0.25,1.9,-0.9,9.0,16.3);
  caps(t,CAPS);}
''')
open(D2+'084_endtalk.html','w').write(p84)

# ---------- 085 深い話の過小評価 ----------
p85=page(85,TOPQ('雑談ばかりで、つい<br>［深い話］を避けてない？','Why deep talk goes better than we expect'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「気まずくなりそう」</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">実際：楽しくて仲良くなる</div>',
'''<div class="l">today's word</div><h1>深い話の過小評価</h1><div class="r">Underestimating deep talk</div>
<div class="d">深い話は、<br>思っているより<br>気まずくならない。</div>
<div class="box">雑談のあとに<br><b>「最近うれしかったことは？」</b><br>と聞いてみる</div>
<div class="s">つい天気の話で終わる人に送って</div>''',
TAGJS+TWO+'''
const ball=mesh(new THREE.SphereGeometry(0.1,16,12),std(0xFBF8F4,{roughness:.4}),0,2.0,0.3);S.add(ball);
const deep=mesh(new THREE.IcosahedronGeometry(0.2,0),std(0x3FA7A0,{emissive:0x3FA7A0,emissiveIntensity:0.5,metalness:.2,roughness:.3}),0,2.1,0.3);S.add(deep);
const link=mesh(new THREE.TorusGeometry(0.75,0.025,8,60,Math.PI),std(0x3FA7A0,{emissive:0x3FA7A0,emissiveIntensity:0.5}),0,1.9,0.3);S.add(link);
const CAPS=[[3.0,7.6,'知らない人同士に、［雑談］か<br>［深い話］をしてもらった',''],
 [7.6,12.4,'深い話の方が、予想より<br>［楽しく、気まずくなかった］','Kardas ほか（2022）シカゴ大学'],
 [12.4,16.6,'相手も深い話に興味がないと、<br>つい［思いこむ］','']];
function render(t){base(t);t_=t;
  ball.visible=t>3.2&&t<7.6;ball.position.x=0.5*Math.sin(t*3);ball.position.y=2.0+0.15*Math.abs(Math.cos(t*3));
  const d=ease(cl((t-7.8)/0.5));deep.visible=d>0.01;deep.scale.setScalar(Math.max(.001,d));deep.rotation.y=t*1.2;
  const lk=ease(cl((t-8.6)/0.8));link.scale.setScalar(Math.max(.001,lk));link.visible=lk>0.01;
  A.position.x=-0.75+0.15*ease(cl((t-12.4)/1.2));B.position.x=0.75-0.15*ease(cl((t-12.4)/1.2));
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.6);tagAt('t1',0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'085_deeptalk.html','w').write(p85)
print('ok')
