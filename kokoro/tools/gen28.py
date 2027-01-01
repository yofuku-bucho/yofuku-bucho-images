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
HEARTS='''const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
function hearts(t,x,s0){hs.forEach((h,i)=>{const a=s0+i*0.3;const r=((t-a)*0.5)%1;h.visible=t>a;h.position.set(x-0.2+0.08*i,2.0+0.5*r,0.3);h.scale.setScalar(Math.max(.001,1-r));});}
'''
# ---------- 114 質問してくれる人 ----------
p114=page(114,TOPQ('質問してくれる人を、つい<br>［好きに］なってない？','Why we like people who ask us questions'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「それでどうなったの？」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">この人、好きかも</div>',
'''<div class="l">today's word</div><h1>質問の好感効果</h1><div class="r">The question-asking effect</div>
<div class="d">質問を多くする人ほど、<br>相手から<br>つい好かれる。</div>
<div class="box">相手の話に<br><b>「それでどうなったの？」</b><br>と1回聞き返す</div>
<div class="s">聞き上手になりたい人に送って</div>''',
TAGJS+TWO+HEARTS+'''
const qs=[];for(let i=0;i<4;i++){const q=mesh(new THREE.TorusGeometry(0.1,0.03,8,20,Math.PI*1.5),std(0x5B7BE0,{roughness:.4}),0,0,0);S.add(q);qs.push(q);}
const CAPS=[[3.0,7.6,'初対面の会話で、［質問する回数］を<br>多めか少なめにしてもらった',''],
 [7.6,12.4,'質問が多い人ほど、<br>相手から［好かれて］いた','Huang ほか（2017）ハーバード大学'],
 [12.4,16.6,'興味を持たれると、つい<br>［相手を好き］になる','']];
function render(t){base(t);t_=t;
  qs.forEach((q,i)=>{const s0=3.6+i*1.0;const r=cl((t-s0)/1.0);q.visible=r>0&&r<1;q.position.set(-0.75+1.5*r,2.0+0.3*Math.sin(Math.PI*r),0.3);q.rotation.z=r*3;});
  hearts(t,0.75,8.2);
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.8);tagAt('t1',0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'114_askq.html','w').write(p114)

# ---------- 115 ほめてくれる人 ----------
p115=page(115,TOPQ('ほめてくれる人を、つい<br>［好きに］なってない？','Why compliments work even when we doubt them'),
'<div class="tag" id="t0" style="background:#E0A21F;color:#fff">「センスいいね」</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">お世辞でもうれしい</div>',
'''<div class="l">today's word</div><h1>賞賛の好意効果</h1><div class="r">The flattery effect</div>
<div class="d">ほめ言葉は、<br>下心があると分かっていても<br>つい効いてしまう。</div>
<div class="box">いいと思ったら<br><b>その場で一言</b><br>口に出してみる</div>
<div class="s">ほめられると弱い人に送って</div>''',
TAGJS+TWO+HEARTS+'''
const st=[];for(let i=0;i<6;i++){const s=mesh(new THREE.OctahedronGeometry(0.07),std(0xF7E6B5,{emissive:0xF2B33D,emissiveIntensity:0.7}),0,0,0);S.add(s);st.push(s);}
const CAPS=[[3.0,7.6,'自分を［ほめてくる相手］の印象を、<br>下心がある場合も含めて聞いた',''],
 [7.6,12.4,'何か頼みたそうな相手でも、<br>ほめられると［好きに］なった','Drachman ほか（1978）ノースカロライナ大学'],
 [12.4,16.6,'お世辞と分かっていても、<br>つい［うれしく］なる','']];
function render(t){base(t);t_=t;
  st.forEach((s,i)=>{const r=cl((t-3.8-i*0.4)/1.0);s.visible=r>0&&r<1;s.position.set(0.75-1.5*r,2.0+0.35*Math.sin(Math.PI*r),0.3);s.rotation.y=t*4;});
  hearts(t,-0.75,8.2);A.position.y=t>8?0.04*Math.abs(Math.sin(t*5)):0;
  '''+CAMR+'''
  tagAt('t0',0.75,2.3,0.3,3.6,7.8);tagAt('t1',-0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'115_flattery.html','w').write(p115)

# ---------- 116 しくじり効果 ----------
p116=page(116,TOPQ('ちょっとドジな人を、つい<br>［好きに］なってない？','Why a small blunder makes you more likable'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">できる人</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">コーヒーこぼした！</div>',
'''<div class="l">today's word</div><h1>しくじり効果</h1><div class="r">The pratfall effect</div>
<div class="d">できる人のちょっとした失敗は、<br>かえって<br>つい好感を上げる。</div>
<div class="box">失敗したら<br><b>隠さず笑って</b><br>話してみる</div>
<div class="s">完璧主義な人に送って</div>''',
TAGJS+TWO+'''
const cup=new THREE.Group();cup.add(mesh(new THREE.CylinderGeometry(0.09,0.07,0.18,20),std(0xFBF8F4,{roughness:.3}),0,0,0));cup.add(mesh(new THREE.CylinderGeometry(0.075,0.075,0.02,20),std(0x6B4A2E),0,0.08,0));S.add(cup);
const spill=mesh(new THREE.CylinderGeometry(0.3,0.3,0.01,28),std(0x6B4A2E,{roughness:.2}),1.15,0.02,0.05);S.add(spill);
const star=mesh(new THREE.OctahedronGeometry(0.15),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.7}),0.75,2.0,0.3);S.add(star);
const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'クイズで優秀な人が、最後に<br>［コーヒーをこぼす］録音を聞かせた',''],
 [7.6,12.4,'こぼさなかった場合より、<br>［好感］が上がった','Aronson ほか（1966）ミネソタ大学'],
 [12.4,16.6,'完璧すぎないと、つい<br>［親しみ］を感じる','']];
function render(t){base(t);t_=t;
  star.visible=t>3.4&&t<7.8;star.rotation.y=t*2;
  const f=cl((t-7.8)/0.5);cup.position.set(0.95+0.2*f,1.2-1.1*f*f,0.55-0.5*f);cup.rotation.z=-f*1.8;cup.visible=t>3.6;
  const sp=ease(cl((t-8.3)/0.5));spill.visible=sp>0.01;spill.scale.set(Math.max(.001,sp),1,Math.max(.001,sp));
  hs.forEach((h,i)=>{const a=8.8+i*0.3;const r=((t-a)*0.5)%1;h.visible=t>a;h.position.set(-0.95+0.08*i,2.0+0.5*r,0.3);h.scale.setScalar(Math.max(.001,1-r));});
  '''+CAMR+'''
  tagAt('t0',0.75,2.3,0.3,3.6,7.8);tagAt('t1',0.75,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'116_pratfall2.html','w').write(p116)

# ---------- 117 選択のまね ----------
p117=page(117,TOPQ('モテてる人を見ると、つい<br>［好きに］なってない？','Why we want who others want'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">ふつうの人</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">人気だと知ると…</div>',
'''<div class="l">today's word</div><h1>選択のまね</h1><div class="r">Mate choice copying</div>
<div class="d">ほかの人に好かれている人を、<br>人はつい<br>魅力的だと感じる。</div>
<div class="box">自分の「好き」は<br><b>人の目を外して</b><br>もう一度考えてみる</div>
<div class="s">つい人気者が気になる人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,-0.9,0.5),Q=person(0xF2B33D,0.7,-0.2);P.rotation.y=0.6;
const fans=[[0.0,0.5],[1.4,0.4],[1.1,-0.9]].map(([x,z])=>{const f=person(0xF08AA8,x,z);f.scale.setScalar(0.75);f.rotation.y=Math.atan2(0.7-x,-0.2-z);return f;});
const hs=[];for(let i=0;i<6;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'お見合いパーティーの動画で、<br>［ほかの女性の反応］を見せた',''],
 [7.6,12.4,'女性に人気の男性ほど、<br>［魅力的］だと思われた','Place ほか（2010）インディアナ大学'],
 [12.4,16.6,'人に選ばれている人を、つい<br>［いい人］だと思う','']];
function render(t){base(t);t_=t;
  fans.forEach((f,i)=>{const q=ease(cl((t-7.8-i*0.3)/0.4));f.visible=q>0.01;f.scale.setScalar(Math.max(.001,0.75*q));});
  hs.forEach((h,i)=>{const a=9.2+i*0.3;const r=((t-a)*0.5)%1;h.visible=t>a;h.position.set(-1.1+0.08*i,2.0+0.5*r,0.5);h.scale.setScalar(Math.max(.001,1-r));});
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.8-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.1,0);R.render(S,cam);
  tagAt('t0',0.7,2.3,-0.2,3.6,7.8);tagAt('t1',0.7,2.3,-0.2,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'117_copying.html','w').write(p117)
print('ok')
