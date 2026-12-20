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
# ---------- 094 根本的な帰属の誤り ----------
p94=page(94,TOPQ('遅刻した人を、つい<br>［だらしない人］と思ってない？','Why we blame people, not situations'),
'<div class="tag" id="t0" style="background:#E8735F;color:#fff">「だらしない人だ」</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">実は：電車が止まってた</div>',
'''<div class="l">today's word</div><h1>根本的な帰属の誤り</h1><div class="r">The fundamental attribution error</div>
<div class="d">人の行動を、<br>状況ではなく性格のせいだと<br>つい思いこむ。</div>
<div class="box">イラッとしたら<br><b>「何か事情があるかも」</b><br>と一度考える</div>
<div class="s">ついイラッとしちゃう人に送って</div>''',
TAGJS+'''
const A=person(0x5B7BE0,-0.9,0.4),B=person(0xF2B33D,1.0,-0.2);A.rotation.y=0.5;B.rotation.y=-0.4;
const clk=new THREE.Group();clk.add(mesh(new THREE.CylinderGeometry(0.26,0.26,0.06,32),std(0xFBF8F4,{roughness:.4}),0,0,0));const hp=new THREE.Group();hp.add(mesh(new RoundedBoxGeometry(0.03,0.2,0.03,2,0.01),std(0x333333),0,0.1,0.05));clk.add(hp);clk.rotation.x=Math.PI/2;clk.position.set(-0.9,2.5,0.4);S.add(clk);
const train=new THREE.Group();train.add(mesh(new RoundedBoxGeometry(1.2,0.5,0.45,3,0.08),std(0x3FA7A0,{roughness:.4}),0,0,0));[-0.35,0,0.35].forEach(x=>train.add(mesh(new RoundedBoxGeometry(0.22,0.18,0.02,2,0.02),std(0xDDEEF5,{roughness:.2}),x,0.08,0.23)));train.position.set(1.0,0.35,-1.3);S.add(train);
const xx=new THREE.Group();[0.785,-0.785].forEach(r=>{const m=mesh(new RoundedBoxGeometry(0.34,0.07,0.07,2,0.03),std(0xE8735F,{emissive:0xE8735F,emissiveIntensity:0.4}),0,0,0);m.rotation.z=r;xx.add(m);});xx.position.set(1.0,1.0,-1.3);S.add(xx);
const CAPS=[[3.0,7.6,'決められた意見だと知っていても、<br>書いた人の［本音］を予想させた',''],
 [7.6,12.4,'状況のせいと分かっていても、<br>［本人の考え］だと思いこんだ','Jones & Harris（1967）デューク大学'],
 [12.4,16.6,'見えない事情より、<br>つい［性格］のせいにする','']];
function render(t){base(t);t_=t;
  hp.rotation.z=-t*1.5;clk.visible=t>3.2;
  const tr=ease(cl((t-7.8)/0.6));train.visible=tr>0.01;train.scale.setScalar(Math.max(.001,tr));
  const x=ease(cl((t-8.6)/0.3));xx.visible=x>0.01;xx.scale.setScalar(Math.max(.001,x));
  A.rotation.z=t>3.4&&t<7.8?0.04*Math.sin(t*8):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-0.9,2.95,0.4,3.8,12.4);tagAt('t1',1.0,1.5,-1.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'094_attribution.html','w').write(p94)

# ---------- 095 偽の合意効果 ----------
p95=page(95,TOPQ('みんなも同じ考えだと、<br>つい［思って］ない？','Why we think everyone agrees with us'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「みんなもそうでしょ」</div><div class="tag" id="t1" style="background:#8A7F76;color:#fff">実際は半々</div>',
'''<div class="l">today's word</div><h1>偽の合意効果</h1><div class="r">The false consensus effect</div>
<div class="d">自分の考えは<br>みんなも同じだと、<br>人はつい思いこむ。</div>
<div class="box">言い切る前に<br><b>「あなたはどう思う？」</b><br>と聞いてみる</div>
<div class="s">つい「普通こうでしょ」と言っちゃう人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,0.7);
const xs=[-1.6,-0.8,0.8,1.6,-1.2,1.2];const ppl=xs.map((x,i)=>{const q=person(0xB9AEA4,x,i<4?-0.4:-1.2);q.scale.setScalar(0.7);return q;});
ppl.forEach(q=>q.traverse(o=>{if(o.material)o.material=o.material.clone();}));
const board=mesh(new RoundedBoxGeometry(0.5,0.6,0.05,2,0.03),std(0xF2B33D,{roughness:.4}),0,1.35,0.95);S.add(board);
const CAPS=[[3.0,7.6,'看板を下げて歩くか聞き、<br>［ほかの人の答え］を予想させた',''],
 [7.6,12.4,'引き受けた人も断った人も、<br>［みんなも自分と同じ］と予想した','Ross ほか（1977）スタンフォード大学'],
 [12.4,16.6,'自分の考えが、つい<br>［ふつう］に見えてしまう','']];
function render(t){base(t);t_=t;
  ppl.forEach((q,i)=>{const blue=t>3.6&&t<7.8;const half=t>=7.8;const c=blue?0x5B7BE0:(half?(i%2?0x5B7BE0:0xE8735F):0xB9AEA4);q.traverse(o=>{if(o.material&&o.material.color)o.material.color.setHex(c);});});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.7,Math.cos(a)*dist);cam.lookAt(0,1.0,-0.2);R.render(S,cam);
  tagAt('t0',0,2.35,0.7,3.6,7.8);tagAt('t1',0,1.9,-0.8,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'095_consensus.html','w').write(p95)

# ---------- 096 36の質問 ----------
p96=page(96,TOPQ('質問を重ねるだけで、<br>つい［仲良く］なってない？','Why 36 questions bring strangers closer'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">Q1「理想の1日は？」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">45分で、ぐっと近く</div>',
'''<div class="l">today's word</div><h1>36の質問</h1><div class="r">The 36 questions</div>
<div class="d">少しずつ深くなる質問に<br>答え合うだけで、<br>人はつい仲良くなる。</div>
<div class="box">雑談のあと<br><b>1つだけ深い質問</b>を<br>してみる</div>
<div class="s">つい浅い話で終わる人に送って</div>''',
TAGJS+TWO+'''
const cards=[];for(let i=0;i<6;i++){const c=mesh(new RoundedBoxGeometry(0.3,0.2,0.03,2,0.03),std([0xFBF8F4,0xF7E6B5,0xF08AA8][i%3],{roughness:.4}),0,0,0);S.add(c);cards.push(c);}
const link=mesh(new THREE.TorusGeometry(0.75,0.025,8,60,Math.PI),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,1.9,0.3);S.add(link);
const CAPS=[[3.0,7.6,'初対面の2人に、少しずつ深くなる<br>［36の質問］に答え合ってもらった',''],
 [7.6,12.4,'たった45分で、［ふつうの雑談］より<br>ずっと親しくなった','Aron ほか（1997）ニューヨーク州立大学'],
 [12.4,16.6,'打ち明け合うほど、<br>つい［心の距離］が縮む','']];
function render(t){base(t);t_=t;
  cards.forEach((c,i)=>{const s0=3.4+i*0.7;const q=ease(cl((t-s0)/0.6));c.visible=t>s0;const dir=i%2?1:-1;c.position.set(dir*(0.55-1.1*q),2.0+0.25*Math.sin(Math.PI*q)+i*0.02,0.3);c.rotation.z=dir*0.2;});
  const lk=ease(cl((t-8.2)/0.8));link.visible=lk>0.01;link.scale.setScalar(Math.max(.001,lk));
  A.position.x=-0.75+0.2*ease(cl((t-8.0)/3));B.position.x=0.75-0.2*ease(cl((t-8.0)/3));
  '''+CAMR+'''
  tagAt('t0',-0.75,2.35,0.3,3.6,7.6);tagAt('t1',0,2.75,0.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'096_36q.html','w').write(p96)

# ---------- 097 シグナル増幅バイアス ----------
p97=page(97,TOPQ('好きな気持ち、つい<br>［伝わってる］と思ってない？','Why your signals are weaker than you think'),
'<div class="tag" id="t0" style="background:#F08AA8;color:#fff">自分：「バレバレかも」</div><div class="tag" id="t1" style="background:#8A7F76;color:#fff">相手：「…？」</div>',
'''<div class="l">today's word</div><h1>シグナル増幅バイアス</h1><div class="r">The signal amplification bias</div>
<div class="d">自分の好意のサインは、<br>相手にはつい<br>ほとんど伝わっていない。</div>
<div class="box">伝えたいなら<br><b>言葉で一言</b>。<br>思っているより届いてない</div>
<div class="s">つい「察して」と思っちゃう人に送って</div>''',
TAGJS+TWO+'''
const hrt=mesh(new THREE.SphereGeometry(0.2,18,12),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),-0.75,1.35,0.45);S.add(hrt);
const sig=[];for(let i=0;i<6;i++){const s=mesh(new THREE.SphereGeometry(0.06,12,8),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5,transparent:true,opacity:1}),0,0,0);S.add(s);sig.push(s);}
const qm=mesh(new THREE.TorusGeometry(0.12,0.035,8,24,Math.PI*1.5),std(0x8A7F76,{roughness:.5}),0.75,2.3,0.3);S.add(qm);
const CAPS=[[3.0,7.6,'気になる人への［好意のサイン］が、<br>どれくらい伝わるか予想させた',''],
 [7.6,12.4,'自分のサインは伝わると思うのに、<br>相手のサインは［見落としていた］','Vorauer & Ratner（1996）マニトバ大学'],
 [12.4,16.6,'「バレたら怖い」気持ちが、<br>つい［サインを小さく］する','']];
function render(t){base(t);t_=t;
  hrt.scale.setScalar(t>3.2?1.1+0.2*Math.max(0,Math.sin(t*8)):0.001);
  sig.forEach((s,i)=>{const r=((t-3.6)*0.6+i/6)%1;s.visible=t>3.6;s.position.set(-0.75+1.5*r,1.6+0.3*Math.sin(Math.PI*r),0.35);s.material.opacity=1-r;s.scale.setScalar(Math.max(.001,1-r));});
  qm.visible=t>8.0;qm.rotation.z=t*1.5;
  '''+CAMR+'''
  tagAt('t0',-0.75,2.35,0.3,3.6,16.3);tagAt('t1',0.75,2.75,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'097_signal.html','w').write(p97)
print('ok')
