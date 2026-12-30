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
# ---------- 110 吊り橋効果 ----------
p110=page(110,TOPQ('ドキドキする場所で、つい<br>［好きに］なってない？','Why a racing heart can feel like love'),
'<div class="tag" id="t0" style="background:#6B6460;color:#fff">ゆれる吊り橋</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">このドキドキは…恋？</div>',
'''<div class="l">today's word</div><h1>吊り橋効果</h1><div class="r">The suspension bridge effect</div>
<div class="d">緊張のドキドキを、<br>人はつい<br>恋のドキドキと取りちがえる。</div>
<div class="box">デートは<br><b>少しドキドキする場所</b><br>を選んでみる</div>
<div class="s">ドキドキに弱い人に送って</div>''',
TAGJS+TWO+'''
const br=new THREE.Group();S.add(br);const planks=[];for(let i=0;i<9;i++){const p=mesh(new RoundedBoxGeometry(0.24,0.05,0.5,2,0.02),std(0xB98B5E,{roughness:.6}),-1.0+i*0.25,0.5,0.3);br.add(p);planks.push(p);}
const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'ゆれる吊り橋の上で、男性に<br>［女性からアンケート］をしてもらった',''],
 [7.6,12.4,'あとで女性に［電話した人］は、<br>ゆれない橋より多かった','Dutton & Aron（1974）ブリティッシュ・コロンビア大学'],
 [12.4,16.6,'緊張のドキドキを、つい<br>［恋］と思いこむ','']];
function render(t){base(t);t_=t;
  const sw=t>3.2?Math.sin(t*3.2)*0.06*(t<12.4?1:0.4):0;br.rotation.x=sw;br.position.y=0;
  A.position.y=0.55+Math.sin(t*3.2)*0.02;B.position.y=0.55+Math.sin(t*3.2+0.5)*0.02;A.rotation.z=sw*0.6;B.rotation.z=sw*0.6;
  hs.forEach((h,i)=>{const s0=8.0+i*0.3;const r=((t-s0)*0.5)%1;h.visible=t>s0;h.position.set(-0.75+0.1*i,2.5+0.5*r,0.3);h.scale.setScalar(Math.max(.001,(1-r)));});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=10-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.8,Math.cos(a)*dist);cam.lookAt(0,1.6,0);R.render(S,cam);
  tagAt('t0',0,1.0,0.6,3.6,7.8);tagAt('t1',-0.75,2.3+0.55,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'110_bridge2.html','w').write(p110)

# ---------- 111 単純接触効果 ----------
p111=page(111,TOPQ('よく会う人を、つい<br>［好きに］なってない？','Why seeing someone often makes you like them'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">会った回数</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">多いほど好印象</div>',
'''<div class="l">today's word</div><h1>単純接触効果</h1><div class="r">The mere exposure effect</div>
<div class="d">何度も顔を合わせるだけで、<br>相手への好感は<br>つい上がっていく。</div>
<div class="box">気になる人とは<br><b>短くても回数多く</b><br>会ってみる</div>
<div class="s">つい同じ人が気になる人に送って</div>''',
TAGJS+TWO+'''
const dots=[];for(let i=0;i<15;i++){const d=mesh(new RoundedBoxGeometry(0.14,0.14,0.14,2,0.04),std(i<5?0xCFC6BC:(i<10?0xF7C6D4:0xF08AA8),{roughness:.4}),0,0,0);S.add(d);dots.push(d);}
const CAPS=[[3.0,7.6,'授業に出る回数を、同じ女性で<br>［0回〜15回］に変えてみた',''],
 [7.6,12.4,'多く出席した女性ほど、<br>［魅力的］だと思われた','Moreland & Beach（1992）ピッツバーグ大学'],
 [12.4,16.6,'見慣れるほど、つい<br>［安心］して好きになる','']];
function render(t){base(t);t_=t;
  dots.forEach((d,i)=>{const q=ease(cl((t-3.6-i*0.3)/0.25));d.visible=q>0.01;d.scale.setScalar(Math.max(.001,q));const col=i%5,row=Math.floor(i/5);d.position.set(-0.4+col*0.2,0.15+row*0.2,-0.5);});
  B.position.y=t>8?0.04*Math.abs(Math.sin(t*4)):0;
  '''+CAMR+'''
  tagAt('t0',0,0.95,-0.5,3.8,7.8);tagAt('t1',0,0.95,-0.5,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'111_exposure2.html','w').write(p111)

# ---------- 112 類似性の法則 ----------
p112=page(112,TOPQ('自分と似てる人を、つい<br>［好きに］なってない？','Why we fall for people like us'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「わかる！私も」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">一気に好きに</div>',
'''<div class="l">today's word</div><h1>類似性の法則</h1><div class="r">The similarity-attraction effect</div>
<div class="d">考え方が似ている人ほど、<br>人はつい<br>好きになる。</div>
<div class="box">話すときは<br><b>共通点を1つ</b><br>探してみる</div>
<div class="s">共通点に弱い人に送って</div>''',
TAGJS+TWO+'''
const shapes=[];const G=[new THREE.SphereGeometry(0.1,16,12),new RoundedBoxGeometry(0.18,0.18,0.18,2,0.04),new THREE.OctahedronGeometry(0.12)];
for(let i=0;i<3;i++){[-1,1].forEach(sd=>{const m=mesh(G[i],std([0xF08AA8,0x3FA7A0,0xF2B33D][i],{roughness:.4}),0,0,0);m.userData={i,sd};S.add(m);shapes.push(m);});}
const link=mesh(new THREE.TorusGeometry(0.75,0.025,8,60,Math.PI),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,1.9,0.3);S.add(link);
const CAPS=[[3.0,7.6,'相手の［考え方］を見せて、<br>どれくらい好きか聞いた',''],
 [7.6,12.4,'自分と答えが似ている相手ほど、<br>［好き］になった','Byrne（1961）テキサス大学'],
 [12.4,16.6,'似ていると、つい<br>［分かり合える］気がする','']];
function render(t){base(t);t_=t;
  shapes.forEach(m=>{const {i,sd}=m.userData;const q=ease(cl((t-3.6-i*1.0)/0.4));m.visible=q>0.01;m.scale.setScalar(Math.max(.001,q));m.position.set(sd*0.75+sd*0.3,1.2+i*0.3,0.4);m.rotation.y=t*1.5;});
  const lk=ease(cl((t-8.0)/0.8));link.visible=lk>0.01;link.scale.setScalar(Math.max(.001,lk));
  A.position.x=-0.75+0.15*ease(cl((t-8)/3));B.position.x=0.75-0.15*ease(cl((t-8)/3));
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.8);tagAt('t1',0,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'112_similar2.html','w').write(p112)

# ---------- 113 暗闇効果 ----------
p113=page(113,TOPQ('暗い場所だと、つい<br>［好きに］なりやすくない？','Why dim lights bring people closer'),
'<div class="tag" id="t0" style="background:#6B6460;color:#fff">明るい部屋</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">暗い部屋：距離が近い</div>',
'''<div class="l">today's word</div><h1>暗闇効果</h1><div class="r">The darkness effect</div>
<div class="d">暗い場所では<br>人の目が気にならず、<br>つい心を開きやすい。</div>
<div class="box">大事な話は<br><b>少し照明を落とした</b><br>お店でしてみる</div>
<div class="s">夜のデートが好きな人に送って</div>''',
TAGJS+TWO+'''
let Ls=null;
const lamp=mesh(new THREE.SphereGeometry(0.16,20,14),std(0xF7E6B5,{emissive:0xF2B33D,emissiveIntensity:1.2}),0,2.4,-0.4);S.add(lamp);
const hs=[];for(let i=0;i<5;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.8}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'初対面の人たちを、［明るい部屋］か<br>真っ暗な部屋で1時間過ごさせた',''],
 [7.6,12.4,'暗い部屋の人たちは、［打ち明け話］や<br>ふれ合いがずっと多かった','Gergen ほか（1973）スワースモア大学'],
 [12.4,16.6,'人の目が消えると、つい<br>［心の距離］も縮む','']];
function render(t){base(t);t_=t;
  const dk=ease(cl((t-7.8)/0.8));if(!Ls){Ls=[];S.traverse(o=>{if(o.isLight)Ls.push([o,o.intensity]);});}Ls.forEach(([o,i0])=>o.intensity=i0*(1-0.4*dk));if(S.environment!==undefined){S.userData.envI=S.userData.envI??(S.environmentIntensity??1);S.environmentIntensity=S.userData.envI*(1-0.6*dk);}if(R.toneMapping){R.toneMappingExposure=1-0.3*dk;}lamp.visible=t>7.8;
  const k=ease(cl((t-8.4)/3));A.position.x=-0.75+0.3*k;B.position.x=0.75-0.3*k;
  hs.forEach((h,i)=>{const s0=9.0+i*0.3;const r=((t-s0)*0.5)%1;h.visible=t>s0;h.position.set(-0.2+0.1*i,2.0+0.5*r,0.5);h.scale.setScalar(Math.max(.001,(1-r)));});
  '''+CAMR+'''
  tagAt('t0',0,2.3,0.3,3.6,7.8);tagAt('t1',0,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'113_dark.html','w').write(p113)
print('ok')
