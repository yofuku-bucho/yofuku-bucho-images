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
# ---------- 102 見つめ合いの効果 ----------
p102=page(102,TOPQ('見つめ合うだけで、つい<br>［ドキッと］してない？','Why mutual gaze builds attraction'),
'<div class="tag" id="t0" style="background:#8A7F76;color:#fff">2分間、見つめ合う</div><div class="tag" id="t1" style="background:#F08AA8;color:#fff">好意がアップ</div>',
'''<div class="l">today's word</div><h1>見つめ合いの効果</h1><div class="r">The mutual gaze effect</div>
<div class="d">目と目を合わせるだけで、<br>相手への好意は<br>つい強くなる。</div>
<div class="box">話すときは<br><b>3秒だけ目を見る</b><br>ところから</div>
<div class="s">つい目をそらしちゃう人に送って</div>''',
TAGJS+'''
const A=person(0x5B7BE0,-0.6,0.3),B=person(0xF2B33D,0.6,0.3);A.rotation.y=0.95;B.rotation.y=-0.95;
const beam=mesh(new THREE.CylinderGeometry(0.03,0.03,1.0,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.8,transparent:true,opacity:0.9}),0,1.72,0.3);beam.rotation.z=Math.PI/2;S.add(beam);
const hs=[];for(let i=0;i<5;i++){const h=mesh(new THREE.SphereGeometry(0.07,14,10),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.5}),0,0,0);S.add(h);hs.push(h);}
const CAPS=[[3.0,7.6,'初対面の男女に、2分間<br>［見つめ合って］もらった',''],
 [7.6,12.4,'手を見ていた2人より、<br>［好意］が強くなっていた','Kellerman ほか（1989）クラーク大学'],
 [12.4,16.6,'目が合うと、つい<br>［心の距離］が縮んだ気がする','']];
function render(t){base(t);t_=t;
  const bq=ease(cl((t-3.6)/0.6));beam.visible=bq>0.01;beam.scale.set(1,Math.max(.001,bq),1);beam.material.opacity=0.6+0.3*Math.sin(t*6);
  hs.forEach((h,i)=>{const s0=8.0+i*0.25;const r=((t-s0)*0.5)%1;h.visible=t>s0;h.position.set(-0.2+0.1*i,2.0+0.5*r,0.3);h.scale.setScalar(Math.max(.001,(1-r)*1.1));});
  const k=ease(cl((t-8.0)/3));A.position.x=-0.6+0.12*k;B.position.x=0.6-0.12*k;
  '''+CAMR+'''
  tagAt('t0',0,2.3,0.3,3.8,7.8);tagAt('t1',0,2.3,0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'102_gaze2.html','w').write(p102)

# ---------- 103 共有された笑い ----------
p103=page(103,TOPQ('一緒に笑うと、つい<br>［仲良く］なってない？','Why laughing together brings us closer'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「ははは！」</div><div class="tag" id="t1" style="background:#E0A21F;color:#fff">「ははは！」</div>',
'''<div class="l">today's word</div><h1>共有された笑い</h1><div class="r">Shared laughter</div>
<div class="d">同じことで笑い合うと、<br>2人の仲は<br>つい深まる。</div>
<div class="box">面白かったことは<br><b>「これ見て」</b>と<br>一緒に笑う</div>
<div class="s">一緒に笑いたい人に送って</div>''',
TAGJS+TWO+'''
const link=mesh(new THREE.TorusGeometry(0.75,0.025,8,60,Math.PI),std(0xF08AA8,{emissive:0xF08AA8,emissiveIntensity:0.6}),0,1.9,0.3);S.add(link);
const sp=[];for(let i=0;i<8;i++){const s=mesh(new THREE.OctahedronGeometry(0.06),std(0xF7E6B5,{emissive:0xF2B33D,emissiveIntensity:0.6}),0,0,0);S.add(s);sp.push(s);}
const CAPS=[[3.0,7.6,'カップルの会話を録画して、<br>［一緒に笑った時間］を調べた',''],
 [7.6,12.4,'一緒に笑うほど、2人は<br>［仲がいい］と感じていた','Kurtz & Algoe（2015）ノースカロライナ大学'],
 [12.4,16.6,'同じことで笑うと、つい<br>［仲間］だと感じる','']];
function render(t){base(t);t_=t;
  const la=t>3.6&&t<5.6,lb=t>5.0&&t<6.6,both=t>8.0;
  A.position.y=(la||both)?0.07*Math.abs(Math.sin(t*9)):0;B.position.y=(lb||both)?0.07*Math.abs(Math.sin(t*9+1)):0;
  A.rotation.z=(la||both)?0.05*Math.sin(t*9):0;B.rotation.z=(lb||both)?-0.05*Math.sin(t*9+1):0;
  const lk=ease(cl((t-8.4)/0.8));link.visible=lk>0.01;link.scale.setScalar(Math.max(.001,lk));
  sp.forEach((s,i)=>{const ang=i/8*Math.PI*2+t*1.2;const q=ease(cl((t-8.6)/0.5));s.visible=q>0.01;s.position.set(0.9*Math.cos(ang)*0.9,1.6+0.5*Math.sin(ang),0.3+0.3*Math.sin(ang));s.rotation.y=t*3;s.scale.setScalar(Math.max(.001,q));});
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,5.6);tagAt('t1',0.75,2.3,0.3,5.0,6.6);
  if(t>8.0){tagAt('t0',-0.75,2.3,0.3,8.0,16.3);tagAt('t1',0.75,2.3,0.3,8.0,16.3);}
  caps(t,CAPS);}
''')
open(D2+'103_laugh.html','w').write(p103)

# ---------- 104 相談の効果 ----------
p104=page(104,TOPQ('相談するの、つい<br>［弱み］だと思ってない？','Why asking for advice makes you look smart'),
'<div class="tag" id="t0" style="background:#5B7BE0;color:#fff">「どう思う？」</div><div class="tag" id="t1" style="background:#E0A21F;color:#fff">「この人、できる」</div>',
'''<div class="l">today's word</div><h1>相談の効果</h1><div class="r">The advice-seeking effect</div>
<div class="d">アドバイスを求めると、<br>かえって<br>有能だと思われる。</div>
<div class="box">迷ったら<br><b>「あなたならどうする？」</b><br>と聞いてみる</div>
<div class="s">つい1人で抱えこむ人に送って</div>''',
TAGJS+TWO+'''
const qm=mesh(new THREE.TorusGeometry(0.12,0.035,8,24,Math.PI*1.5),std(0x5B7BE0,{roughness:.4}),-0.75,2.15,0.3);S.add(qm);
const bulb=mesh(new THREE.SphereGeometry(0.15,20,14),std(0xF7E6B5,{emissive:0xF2B33D,emissiveIntensity:0.9}),1.05,2.0,0.3);S.add(bulb);
const star=mesh(new THREE.OctahedronGeometry(0.16),std(0xF2B33D,{emissive:0xF2B33D,emissiveIntensity:0.7,metalness:.3}),-1.05,2.0,0.3);S.add(star);
const CAPS=[[3.0,7.6,'相手に［アドバイスを求めた］とき、<br>どう思われるかを調べた',''],
 [7.6,12.4,'相談した人のほうが、<br>［有能］だと思われた','Brooks ほか（2015）ハーバード大学'],
 [12.4,16.6,'頼られると、つい<br>［相手を認めたく］なる','']];
function render(t){base(t);t_=t;
  qm.visible=t>3.4&&t<8.0;qm.rotation.z=Math.sin(t*3)*0.3;
  const bq=ease(cl((t-5.6)/0.4));bulb.visible=bq>0.01;bulb.scale.setScalar(Math.max(.001,bq*(1+0.08*Math.sin(t*8))));
  const sq=ease(cl((t-8.2)/0.5));star.visible=sq>0.01;star.scale.setScalar(Math.max(.001,sq));star.rotation.y=t*2;
  B.rotation.y=-0.7+(t>5.6?0.1*Math.sin(t*4):0);
  '''+CAMR+'''
  tagAt('t0',-0.75,2.3,0.3,3.6,7.8);tagAt('t1',0.75,2.3,0.3,8.4,16.3);
  caps(t,CAPS);}
''')
open(D2+'104_advice.html','w').write(p104)

# ---------- 105 ネガティビティ・バイアス ----------
p105=page(105,TOPQ('今年の振り返り、つい<br>［嫌なこと］ばかりになってない？','Why bad moments stick more than good ones'),
'<div class="tag" id="t0" style="background:#3FA7A0;color:#fff">うれしかったこと</div><div class="tag" id="t1" style="background:#6B6460;color:#fff">嫌だったこと</div>',
'''<div class="l">today's word</div><h1>ネガティビティ・バイアス</h1><div class="r">The negativity bias</div>
<div class="d">悪い出来事は、<br>良い出来事より<br>つい強く心に残る。</div>
<div class="box">今年<br><b>うれしかったことを3つ</b><br>書き出してみる</div>
<div class="s">つい反省ばかりしちゃう人に送って</div>''',
TAGJS+'''
const P=person(0x5B7BE0,-1.55,0.7);P.visible=false;
const sc=new THREE.Group();sc.position.set(0.25,0,-0.3);S.add(sc);
sc.add(mesh(new RoundedBoxGeometry(0.1,1.3,0.1,2,0.03),std(0x8A7F76,{roughness:.5}),0,0.65,0));
const arm=new THREE.Group();arm.position.y=1.3;sc.add(arm);arm.add(mesh(new RoundedBoxGeometry(2.0,0.06,0.08,2,0.02),std(0x8A7F76,{roughness:.5}),0,0,0));
function pan(x){const g=new THREE.Group();g.position.x=x;arm.add(g);const pn=mesh(new THREE.CylinderGeometry(0.34,0.28,0.06,28),std(0xCFC6BC,{roughness:.4}),0,-0.45,0);g.add(pn);g.add(mesh(new THREE.CylinderGeometry(0.01,0.01,0.45,6),std(0x8A7F76),0,-0.22,0));return g;}
const L=pan(-0.9),Rr=pan(0.9);
const goods=[];[[-0.12,0],[0.12,0],[0,0.12],[-0.06,-0.12],[0.08,-0.1]].forEach(([x,z])=>{const g=mesh(new THREE.SphereGeometry(0.08,14,10),std(0x3FA7A0,{emissive:0x3FA7A0,emissiveIntensity:0.3}),x,-0.34,z);L.add(g);goods.push(g);});
const bad=mesh(new THREE.SphereGeometry(0.2,20,14),std(0x4A4542,{roughness:.6}),0,-0.22,0);Rr.add(bad);
const CAPS=[[3.0,7.6,'良い出来事と悪い出来事の、<br>［心に残る強さ］を比べた',''],
 [7.6,12.4,'悪い出来事のほうが、<br>［ずっと強く］残っていた','Baumeister ほか（2001）ケース・ウェスタン・リザーブ大学'],
 [12.4,16.6,'嫌なことほど、つい<br>［何度も］思い出す','']];
function render(t){base(t);t_=t;
  goods.forEach((g,i)=>{const q=ease(cl((t-3.6-i*0.3)/0.3));g.visible=q>0.01;g.scale.setScalar(Math.max(.001,q));});
  const bq=ease(cl((t-7.9)/0.4));bad.visible=bq>0.01;bad.scale.setScalar(Math.max(.001,bq));
  const tilt=-0.12*ease(cl((t-4)/2))+0.38*ease(cl((t-8.2)/0.8));arm.rotation.z=-tilt;L.rotation.z=tilt;Rr.rotation.z=tilt;
  const a=-0.05+t*0.010,push=ease(cl((t-12.4)/3));const dist=9.5-1.0*push;
  cam.position.set(Math.sin(a)*dist,2.6,Math.cos(a)*dist);cam.lookAt(0,1.0,0);R.render(S,cam);
  tagAt('t0',-0.65,2.1,-0.3,4.0,16.3);tagAt('t1',1.15,2.1,-0.3,8.2,16.3);
  caps(t,CAPS);}
''')
open(D2+'105_negativity.html','w').write(p105)
print('ok')
