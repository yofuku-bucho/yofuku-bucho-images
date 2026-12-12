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
# ---------- 078 不確かさの魅力 ----------
p78=page(78,TOPQ('脈ありか分からない人、<br>つい［気になって］ない？','Why uncertainty attracts us'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">好き</div><div class="tag" id="t1" style="background:#8A7F76;color:#fff">ふつう</div><div class="tag" id="t2" style="background:#F08AA8;color:#fff">分からない…？</div>',
'''<div class="l">today's word</div><h1>不確かさの魅力</h1><div class="r">The allure of uncertainty</div>
<div class="d">好きか分からない相手ほど、<br>人はつい<br>考えて、惹かれてしまう。</div>
<div class="box">気になりすぎたら<br><b>「考えた時間のせい」</b><br>と思い出す</div>
<div class="s">つい脈ありか考えちゃう人に送って</div>''',
TAGJS+'''
const xs=[-1.3,0,1.3];const ppl=xs.map((x,i)=>{const q=person([0x5B7BE0,0x3FA7A0,0xF2B33D][i],x,-0.6);q.scale.setScalar(0.8);return q;});
const hrt=mesh(new THREE.SphereGeometry(0.16,18,12),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),1.3,2.0,-0.6);S.add(hrt);
const qm=mesh(new THREE.TorusGeometry(0.12,0.035,8,24,Math.PI*1.5),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.4}),1.3,2.1,-0.6);S.add(qm);
const CAPS=[[3.0,7.6,'相手が自分を［どう思っているか］を<br>3通りに変えて、印象を比べた',''],
 [7.6,12.4,'いちばん惹かれたのは、<br>［好きかどうか分からない］相手','Whitchurch ほか（2011）バージニア大学ほか'],
 [12.4,16.6,'「どう思ってるんだろう」と、<br>つい［考え続けてしまう］','']];
function render(t){base(t);t_=t;
  qm.visible=t>4.2&&t<7.8;qm.rotation.z=t*2;
  const h=ease(cl((t-8.0)/0.6));hrt.visible=h>0.01;hrt.scale.setScalar(Math.max(.001,h*(1.0+0.2*Math.sin(t*6))));hrt.position.y=1.95+0.1*h;
  ppl[2].position.y=t>8.0&&t<12.4?0.08*Math.max(0,Math.sin(t*6)):0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',-1.3,1.85,-0.6,3.6,12.4);tagAt('t1',0,1.85,-0.6,3.9,12.4);tagAt('t2',1.3,1.6,-0.6,4.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'078_uncertain.html','w').write(p78)

# ---------- 079 ベンジャミン・フランクリン効果 ----------
p79=page(79,TOPQ('頼られると、つい<br>［好きに］なってない？','Why we like people we help'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「ちょっと手伝って」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">助けた側：好きになる</div>',
'''<div class="l">today's word</div><h1>ベンジャミン・<br>フランクリン効果</h1><div class="r">The Ben Franklin effect</div>
<div class="d">助けた相手を、<br>人はつい<br>好きになってしまう。</div>
<div class="box">仲良くなりたい人に<br><b>小さなお願い</b>を<br>1つしてみる</div>
<div class="s">つい頼られると弱い人に送って</div>''',
TAGJS+'''
const A=person(0x5B7BE0,-0.75,0.3),B=person(0xF2B33D,0.75,0.3);A.rotation.y=0.7;B.rotation.y=-0.7;
const box=mesh(new RoundedBoxGeometry(0.32,0.26,0.26,3,0.04),std(0xC98E5E,{roughness:.5}),0,0,0);S.add(box);
const hs=[];for(let i=0;i<7;i++){const h=mesh(new THREE.SphereGeometry(0.085,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'［小さな頼みごと］をした場合と、<br>しない場合で比べた',''],
 [7.6,12.4,'頼みごとをされた人の方が、<br>相手を［より好き］になった','Jecker & Landy（1969）'],
 [12.4,16.6,'助けた相手を、<br>つい［好きだと思いこむ］','']];
function render(t){base(t);t_=t;
  const q=ease(cl((t-4.6)/1.6));box.position.set(0.55-1.1*q,1.15+0.35*Math.sin(Math.PI*q),0.4);box.rotation.y=t;
  hs.forEach((h,i)=>{const s0=8.0+i*0.3;const r=((t-s0)/1.6)%1;h.visible=t>s0;h.position.set(0.75+Math.sin(i*1.4)*0.35,1.9+r*1.0,0.3);h.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);
  tagAt('t0',-0.75,2.3,0.3,3.6,7.8);tagAt('t1',0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'079_franklin.html','w').write(p79)

# ---------- 080 断ることの過大評価 ----------
p80=page(80,TOPQ('年末の誘い、つい<br>［断れなく］ない？','Why saying no is less costly than you think'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">「断ったら嫌われる…」</div><div class="tag" id="t1" style="background:#3FA7A0;color:#fff">相手：「また誘うね」</div>',
'''<div class="l">today's word</div><h1>断ることの過大評価</h1><div class="r">Overestimating the cost of saying no</div>
<div class="d">誘いを断っても、<br>相手は思うほど<br>気にしていない。</div>
<div class="box">無理なときは<br><b>「ありがとう、また誘って」</b><br>で断る</div>
<div class="s">つい誘いを断れない人に送って</div>''',
TAGJS+'''
const A=person(0x3FA7A0,-0.8,0.3),B=person(0xE8735F,0.8,0.3);A.rotation.y=0.7;B.rotation.y=-0.7;
const card=mesh(new RoundedBoxGeometry(0.42,0.28,0.04,3,0.04),std(0xFBF8F4,{roughness:.4}),0,0,0);S.add(card);
const xx=new THREE.Group();[0.785,-0.785].forEach(r=>{const m=mesh(new RoundedBoxGeometry(0.34,0.07,0.07,2,0.03),std(0x8A7F76,{roughness:.5}),0,0,0);m.rotation.z=r;xx.add(m);});S.add(xx);
const ok=mesh(new THREE.TorusGeometry(0.16,0.045,10,32),std(0x3FA7A0,{emissive:0x3FA7A0,emissiveIntensity:0.4}),0.8,2.2,0.3);S.add(ok);
const CAPS=[[3.0,7.6,'誘いを［断る側］と［断られる側］で、<br>気持ちの予想を比べた',''],
 [7.6,12.4,'断られた側は、予想ほど<br>［気にしていなかった］','Givi & Kirk（2024）ウェストバージニア大学'],
 [12.4,16.6,'断ったら嫌われると、<br>つい［大げさに考える］','']];
function render(t){base(t);t_=t;
  const q=ease(cl((t-3.4)/1.2));card.visible=t>3.4&&t<7.8;card.position.set(0.6-1.1*q,1.9+0.3*Math.sin(Math.PI*q),0.3);
  const x=ease(cl((t-5.0)/0.3))*(1-ease(cl((t-7.6)/0.3)));xx.visible=x>0.01;xx.scale.setScalar(Math.max(.001,x));xx.position.set(-0.8,2.35,0.3);
  const o=ease(cl((t-8.2)/0.5));ok.visible=o>0.01;ok.scale.setScalar(Math.max(.001,o*(1+0.1*Math.sin(t*5))));
  A.rotation.x=t>5.0&&t<7.8?0.12:0;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.2,0);R.render(S,cam);
  tagAt('t0',-0.8,2.75,0.3,5.2,7.8);tagAt('t1',0.8,2.7,0.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'080_decline.html','w').write(p80)

# ---------- 081 チアリーダー効果 ----------
p81=page(81,TOPQ('集合写真だと、つい<br>［盛れて］ない？','Why we look better in a group'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">1人の写真</div><div class="tag" id="t1" style="background:#F2B33D;color:#fff">集合写真：魅力アップ</div>',
'''<div class="l">today's word</div><h1>チアリーダー効果</h1><div class="r">The cheerleader effect</div>
<div class="d">同じ顔でも、<br>グループの中にいると<br>魅力的に見える。</div>
<div class="box">プロフィール写真は<br><b>友だちと一緒</b>の<br>1枚もアリ</div>
<div class="s">つい集合写真で盛れる人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,0,0.3);
const fr=new THREE.Group();[[0,0.85,1.5,0.05],[0,-0.85,1.5,0.05],[0.75,0,0.05,1.75],[-0.75,0,0.05,1.75]].forEach(([x,y,w,h])=>fr.add(mesh(new RoundedBoxGeometry(w,h,0.05,2,0.02),std(0xFBF8F4,{roughness:.4}),x,y,0)));fr.position.set(0,1.15,0.6);S.add(fr);
const fr2=new THREE.Group();[[0,0.85,3.0,0.05],[0,-0.85,3.0,0.05],[1.5,0,0.05,1.75],[-1.5,0,0.05,1.75]].forEach(([x,y,w,h])=>fr2.add(mesh(new RoundedBoxGeometry(w,h,0.05,2,0.02),std(0xF2B33D,{roughness:.4,emissive:0xF2B33D,emissiveIntensity:0.2}),x,y,0)));fr2.position.set(0,1.15,0.6);S.add(fr2);
const fr_=[-1.1,-0.55,0.55,1.1].map((x,i)=>{const q=person([0xF2B33D,0x3FA7A0,0xE8735F,0xF08AA8][i],x,0.1);q.scale.setScalar(0.92);return q;});
const sp=[];for(let i=0;i<6;i++){const s=mesh(new THREE.OctahedronGeometry(0.07,0),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.8}),0,0,0);S.add(s);sp.push(s);}
const CAPS=[[3.0,7.6,'同じ顔を、［1人の写真］と<br>［集合写真］で見せて比べた',''],
 [7.6,12.4,'集合写真の方が、<br>［魅力的］に見えた','Walker & Vul（2014）カリフォルニア大学'],
 [12.4,16.6,'みんなといると、<br>顔がつい［平均で見られる］','']];
function render(t){base(t);t_=t;
  const f1=ease(cl((t-3.3)/0.4))*(1-ease(cl((t-7.6)/0.3)));fr.visible=f1>0.01;fr.scale.setScalar(Math.max(.001,f1));
  const f2=ease(cl((t-8.0)/0.4));fr2.visible=f2>0.01;fr2.scale.setScalar(Math.max(.001,f2));
  fr_.forEach((q,i)=>{const k=ease(cl((t-7.6-i*0.1)/0.5));q.visible=k>0.01;q.position.y=(1-k)*-1.2;});
  sp.forEach((s,i)=>{const s0=8.4+i*0.2;const r=((t-s0)/1.2)%1;s.visible=t>s0;s.position.set(Math.sin(i*2.1)*0.4,2.0+r*0.6,0.4);s.scale.setScalar(Math.max(.001,Math.sin(Math.PI*r)));s.rotation.y=t*3;});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.4,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',0,2.25,0.6,3.6,7.6);tagAt('t1',0,2.25,0.6,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'081_cheerleader.html','w').write(p81)
print('ok')
