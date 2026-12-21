"""101 Okey'in "masada elle oyna" sürümünü üretir: ar/index.html.
Orijinal oyuna (101 Okey 3D.html) dokunmaz; onu okur, el kipi eklerini yapıp ar/ klasörüne yazar.
Orijinal oyunda bir şey değişince yeniden çalıştır:  python3 tools/build_ar.py

Kurulum: telefon bir tutucuda, kamerası gerçek masaya bakar. Ekranda kamera görüntüsü, masanın üstünde
perspektifle çizilmiş ıstaka, deste, atılan taşlar ve perler. Eller MediaPipe ile algılanır:
baş ve işaret parmağını birleştirmek (çimdik) = taşı tutmak. Sayfa https ister (kamera izni için)."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "101 Okey 3D.html")
OUT = os.path.join(ROOT, "ar", "index.html")
s = open(SRC, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f"Bulunamadı ya da birden fazla ({c}): {a[:80]!r}")
    s = s.replace(a, b)


CSS = r"""
/* ---------- masada elle oyna ---------- */
#hand0{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0}#hand0 span{font-size:13px;opacity:.85}
#hm{position:fixed;inset:0;z-index:30;display:none;background:#000;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none}
#hm.on{display:block}body.hand{overflow:hidden}
#hv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}#hv.mir{transform:scaleX(-1)}
#pl{position:absolute;left:0;top:0;width:1000px;height:700px;transform-origin:0 0;pointer-events:none}
#hc{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#pl .z{position:absolute;border:4px solid rgba(255,255,255,.55);border-radius:16px;background:rgba(0,0,0,.28);color:#fff;
font:700 26px Georgia,serif;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
#pl .z.go{border-color:#f1c94b;background:rgba(241,201,75,.22);box-shadow:0 0 24px #f1c94b88}
#pl .z.hov{border-color:#fff;background:rgba(255,255,255,.3)}
#pl .z small{font-size:18px;font-weight:400;opacity:.9}
#pl .rk{position:absolute;left:8px;top:518px;width:984px;height:182px;border-radius:14px;background:linear-gradient(#7a4e27,#4e3118);opacity:.92;box-shadow:0 8px 18px #0009,inset 0 3px 8px #0008}
#pl .rk::after{content:"";position:absolute;left:0;right:0;top:86px;height:6px;background:#3b2412}
#pl .pt{position:absolute;width:58px;height:78px;background:linear-gradient(#f9f3e2,#ebe0c4);border-radius:8px;border-bottom:7px solid #bfae80;
font:700 38px Georgia,serif;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 4px 8px #0007;line-height:1}
#pl .pt i{font-style:normal;font-size:16px;height:16px}
#pl .pt.r{color:#c0281f}#pl .pt.k{color:#1d1d1d}#pl .pt.b{color:#1558b0}#pl .pt.y{color:#c97a00}#pl .pt.f{border:2px dashed #888;border-bottom:7px solid #bfae80}
#pl .pt.vg{border-bottom-color:#2e9b4f}#pl .pt.vp{border-bottom-color:#f1c94b}
#pl .pt.sel{transform:translateY(-14px);outline:5px solid #f1c94b}
#pl .pt.new{outline:5px solid #ffd84a;box-shadow:0 0 22px 6px #ffd84acc}
#pl .pt.s{position:relative;width:32px;height:44px;font-size:21px;border-bottom-width:4px;border-radius:5px;margin:1px}#pl .pt.s i{font-size:10px;height:10px}
#pl .pt.dr{z-index:9;transform:scale(1.15);box-shadow:0 18px 26px #000a;opacity:.95}
#pl .pt.hid{opacity:.25}
#plm{position:absolute;left:20px;top:165px;width:960px;height:275px;display:flex;flex-wrap:wrap;gap:8px;align-content:flex-start;overflow:hidden}
#plm .pm{display:flex;align-items:center;padding:4px 6px;border-radius:10px;background:rgba(0,0,0,.35);border:3px solid transparent}
#plm .pm.hov{border-color:#f1c94b;background:rgba(241,201,75,.3)}#plm .pm em{color:#fff;font:14px Georgia;margin-left:4px;opacity:.85}
#plm .no{color:#fff;font:22px Georgia;opacity:.7;padding:10px}
#pl .pb{position:absolute;top:452px;height:56px;width:226px;border-radius:12px;background:rgba(241,201,75,.88);color:#2a2100;font:700 24px Georgia,serif;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px #0007}
#pl .pb.hov{background:#fff}
#hhud{position:absolute;left:8px;right:8px;top:calc(env(safe-area-inset-top,0px) + 6px);display:flex;flex-direction:column;gap:4px;pointer-events:none}
#hhud>div{align-self:flex-start;background:rgba(0,0,0,.6);color:#fff;border-radius:8px;padding:4px 10px;font-size:13px;max-width:54%}
#hhud b.on{color:#f1c94b}
#hbar{position:absolute;right:8px;top:calc(env(safe-area-inset-top,0px) + 6px);max-width:45%;display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
#hbar button{padding:7px 10px;font-size:13px;background:rgba(0,0,0,.6);color:#fff;border:1px solid #fff8}
#hcal{position:absolute;inset:0;display:none;background:rgba(0,0,0,.25)}#hcal.on{display:block}
#hcal p{position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);background:rgba(0,0,0,.75);color:#fff;padding:12px 16px;border-radius:10px;text-align:center;max-width:86%;font-size:15px}
#hcal i{position:absolute;width:28px;height:28px;margin:-14px 0 0 -14px;border-radius:50%;border:3px solid #f1c94b;background:#f1c94b55;font:700 13px/22px Georgia;color:#fff;text-align:center;font-style:normal}
"""

HAND_JS = r"""
/* ---------- masada elle oyna: kamera + perspektifli ıstaka + el algılama ---------- */
var HAND={on:0};
(()=>{
const PW=1000,PH=700,MP='https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14',
MODEL='https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task';
const DEF=[[.16,.36],[.84,.36],[.98,.96],[.02,.96]];
let cal=JSON.parse(localStorage.getItem('okey101cal')||'null')||DEF,facing=localStorage.getItem('okey101cam')||'user';
const hm=document.createElement('div');hm.id='hm';
hm.innerHTML=`<video id="hv" playsinline muted autoplay></video><div id="pl"></div><canvas id="hc"></canvas>
<div id="hhud"><div id="hmsg"></div><div id="hpl"></div><div id="hst"></div></div>
<div id="hcal"><p></p></div>
<div id="hbar"><button id="hk">Köşeleri ayarla</button><button id="hf">Kamerayı çevir</button><button id="hd">📒 Defter</button><button id="hx">✕ Çık</button></div>`;
document.body.appendChild(hm);
const q=s=>hm.querySelector(s),video=q('#hv'),pl=q('#pl'),cv=q('#hc'),cx=cv.getContext('2d'),st=t=>{q('#hst').textContent=t;q('#hst').style.display=t?'':'none'};
let Hm=null,Hi=null,lm=null,stream=null,raf=0,calMode=0,calPts=[];
/* --- düzlem dönüşümü (homografi): masadaki 4 köşe ↔ 1000x700 oyun alanı --- */
function homog(src,dst){const A=[],b=[];
for(let i=0;i<4;i++){const[x,y]=src[i],[u,v]=dst[i];A.push([x,y,1,0,0,0,-u*x,-u*y]);b.push(u);A.push([0,0,0,x,y,1,-v*x,-v*y]);b.push(v)}
for(let i=0;i<8;i++){let m=i;for(let r=i+1;r<8;r++)if(Math.abs(A[r][i])>Math.abs(A[m][i]))m=r;[A[i],A[m]]=[A[m],A[i]];[b[i],b[m]]=[b[m],b[i]];
for(let r=0;r<8;r++){if(r==i)continue;const f=A[r][i]/A[i][i];for(let c=i;c<8;c++)A[r][c]-=f*A[i][c];b[r]-=f*b[i]}}
return[...b.map((v,i)=>v/A[i][i]),1]}
const app=(h,x,y)=>{const w=h[6]*x+h[7]*y+h[8];return[(h[0]*x+h[1]*y+h[2])/w,(h[3]*x+h[4]*y+h[5])/w]};
const PC=[[0,0],[PW,0],[PW,PH],[0,PH]];
function setPlane(){const W=hm.clientWidth,H=hm.clientHeight,pts=cal.map(([x,y])=>[x*W,y*H]);Hm=homog(PC,pts);Hi=homog(pts,PC);const h=Hm;
pl.style.transform=`matrix3d(${h[0]},${h[3]},0,${h[6]},${h[1]},${h[4]},0,${h[7]},0,0,1,0,${h[2]},${h[5]},0,${h[8]})`;
cv.width=W*devicePixelRatio;cv.height=H*devicePixelRatio}
addEventListener('resize',()=>HAND.on&&setPlane());
/* --- oyun alanı yerleşimi (düzlem birimleri) --- */
const ZN={left:[20,20,170,132],deck:[415,20,170,132],at:[810,20,170,132]},
BT=[['ac','Aç / indir',20],['mk','Per yap',265],['s3','Akıllı diz',510],['nw','Yeni el',755]];
const inR=(p,[x,y,w,h])=>p[0]>=x&&p[0]<=x+w&&p[1]>=y&&p[1]<=y+h;
const slotXY=i=>[24+(i%15)*64,526+(i<15?0:1)*88];
const slotAt=p=>{if(p[1]<516||p[1]>712||p[0]<12||p[0]>990)return-1;const c=Math.min(14,Math.max(0,Math.floor((p[0]-24)/64))),r=p[1]<611?0:1;return r*15+c};
const meldAt=p=>{const box=q('#plm');if(!box)return-1;for(const el of box.querySelectorAll('.pm')){const x=20+el.offsetLeft,y=165+el.offsetTop;
if(inR(p,[x,y,el.offsetWidth,el.offsetHeight]))return+el.dataset.k}return-1};
const zoneAt=p=>{for(const k in ZN)if(inR(p,ZN[k]))return k;for(const[k,,x]of BT)if(inR(p,[x,452,226,56]))return'b-'+k;return''};
const pt=(t,cls='',sty='')=>`<div class="pt ${C[t.c]} ${t.fake?'f':''} ${cls}" style="${sty}" data-id="${t.id}"><i>${W(t)?'★':t.fake?'◈':''}</i>${t.n}</div>`;
let drag=null,hovK='';
HAND.draw=()=>{if(!HAND.on||!G)return;const g=G,draw=!g.turn&&!g.over&&g.phase=='draw',play=!g.turn&&!g.over&&g.phase=='play',e=ev();
const top=d=>d.length?pt(d[d.length-1],'s'):'<small>boş</small>';
let h=`<div class="z ${draw&&g.d[3].length?'go':''}" id="z-left" style="left:20px;top:20px;width:170px;height:132px"><small>${NM[3]} attı</small>${top(g.d[3])}</div>`+
`<div class="z ${draw?'go':''}" id="z-deck" style="left:415px;top:20px;width:170px;height:132px">Deste<small>${g.deck.length} taş · okey ${pt({c:g.ok.c,n:g.ok.n,id:'x'},'s')}</small></div>`+
`<div class="z ${play?'go':''}" id="z-at" style="left:810px;top:20px;width:170px;height:132px">AT<small>${g.d[0].length?'son: ':''}</small>${g.d[0].length?pt(g.d[0][g.d[0].length-1],'s'):''}</div>`;
h+='<div id="plm">'+(g.table.length?g.table.map((m,k)=>`<div class="pm" data-k="${k}">${m.ts.map(t=>pt(t,'s')).join('')}<em>${NM[m.o]}</em></div>`).join(''):'<div class="no">Masada per yok</div>')+'</div>';
h+=BT.map(([k,l,x])=>`<div class="pb" id="b-${k}" style="left:${x}px">${l}</div>`).join('');
h+='<div class="rk"></div>';
g.rack.forEach((t,i)=>{if(!t)return;const[x,y]=slotXY(i);
h+=pt(t,(g.sel.has(t.id)?'sel ':'')+(e.vg.has(t.id)?'vg ':e.vp.has(t.id)?'vp ':'')+(g.hl&&g.hl.id==t.id&&performance.now()-g.hl.t<4000?'new ':'')+(drag&&drag.t===t&&drag.mv?'hid':''),`left:${x}px;top:${y}px`)});
if(drag&&drag.mv)h+=pt(drag.t,'dr',`left:${drag.p[0]-29}px;top:${drag.p[1]-39}px`);
pl.innerHTML=h;
q('#hmsg').textContent=$('#msg').textContent;
q('#hpl').innerHTML=[0,1,2,3].map(i=>`<b class="${g.turn==i&&!g.over?'on':''}">${g.turn==i&&!g.over?'▶ ':''}${NM[i]}</b> ${i?g.h[i].length+' taş':''}${g.pr[i]?' · çift':g.op[i]?' · açtı':''}`).join(' &nbsp; ')+
` &nbsp;·&nbsp; Ceza: ${ES?'Biz '+TS()[0]+' · Onlar '+TS()[1]:S.join(' / ')}`;
hover(hovK)};
function hover(k){hovK=k;pl.querySelectorAll('.hov').forEach(x=>x.classList.remove('hov'));if(!k)return;
const el=k.startsWith('m')?pl.querySelector(`.pm[data-k="${k.slice(1)}"]`):pl.querySelector('#'+(k.startsWith('b-')?k:'z-'+k));el&&el.classList.add('hov')}
/* --- tutma / bırakma (el çimdiği ya da dokunma aynı yoldan) --- */
function grab(p){const i=slotAt(p);
if(i>=0&&G.rack[i]){drag={t:G.rack[i],from:i,p0:p,p,mv:0};return}
const z=zoneAt(p);
if(z=='deck')doDeck();else if(z=='left')doDisc();else if(z.startsWith('b-')){const b=$('#'+z.slice(2));b&&b.click()}
else{const k=meldAt(p);if(k>=0&&G.sel.size)addMeld(k,selT())}}
function moveTo(p){let k='';if(drag){drag.p=p;if(!drag.mv&&Math.hypot(p[0]-drag.p0[0],p[1]-drag.p0[1])>22)drag.mv=1;
if(drag.mv){const el=pl.querySelector('.pt.dr');if(el){el.style.left=p[0]-29+'px';el.style.top=p[1]-39+'px'}else HAND.draw()}
const z=zoneAt(p);k=z=='at'?'at':(meldAt(p)>=0?'m'+meldAt(p):'')}
else{const z=zoneAt(p);k=z&&z!='at'?z:''}
if(k!==hovK)hover(k)}
function drop(p){const d=drag;drag=null;if(!d){HAND.draw();return}const t=d.t;
if(!d.mv){G.sel.has(t.id)?G.sel.delete(t.id):G.sel.add(t.id);render();return}
const i=slotAt(p),z=zoneAt(p),k=meldAt(p);
if(i>=0){const a=G.rack.indexOf(t);if(a>=0&&a!=i){[G.rack[a],G.rack[i]]=[G.rack[i],G.rack[a]]}render();return}
if(z=='at'){if(can()&&G.phase=='play')doDiscard(t);else{G.msg=G.turn?'Sıra sende değil.':'Önce desteden ya da soldan taş çek.';render()}return}
if(k>=0){addMeld(k,G.sel.has(t.id)?selT():[t]);return}
render()}
/* --- ekrana dokunarak da oynanır (el algılanmazsa ya da denemek için) --- */
let tp=null;
hm.addEventListener('pointerdown',e=>{if(e.target.closest('#hbar'))return;e.preventDefault();
if(calMode){calTap(e);return}tp=e.pointerId;grab(app(Hi,e.clientX,e.clientY))});
hm.addEventListener('pointermove',e=>{if(tp===e.pointerId)moveTo(app(Hi,e.clientX,e.clientY))});
hm.addEventListener('pointerup',e=>{if(tp===e.pointerId){tp=null;drop(app(Hi,e.clientX,e.clientY))}});
/* --- köşe ayarı --- */
const CN4=['sol üst','sağ üst','sağ alt','sol alt'];
function calStart(){calMode=1;calPts=[];const c=q('#hcal');c.classList.add('on');c.querySelectorAll('i').forEach(x=>x.remove());
c.querySelector('p').innerHTML=`Masada oynayacağın alanın köşelerine ekranda sırayla dokun:<br><b>${CN4[0]}</b> → ${CN4.slice(1).join(' → ')}<br><small>Istaka alt kenara (sana yakın tarafa) gelir.</small>`}
function calTap(e){const W=hm.clientWidth,H=hm.clientHeight,c=q('#hcal');calPts.push([e.clientX/W,e.clientY/H]);
const m=document.createElement('i');m.textContent=calPts.length;m.style.left=e.clientX+'px';m.style.top=e.clientY+'px';c.appendChild(m);
if(calPts.length<4){c.querySelector('p').innerHTML=`Şimdi <b>${CN4[calPts.length]}</b> köşe`;return}
cal=calPts;localStorage.setItem('okey101cal',JSON.stringify(cal));calMode=0;c.classList.remove('on');setPlane();HAND.draw()}
/* --- kamera ve el algılama --- */
async function openCam(){if(stream)stream.getTracks().forEach(t=>t.stop());
stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:facing,width:{ideal:1280},height:{ideal:720}},audio:false});
video.srcObject=stream;video.classList.toggle('mir',facing=='user');await video.play().catch(()=>{})}
async function loadLM(){if(lm)return;const m=await import(MP+'/vision_bundle.mjs'),fs=await m.FilesetResolver.forVisionTasks(MP+'/wasm');
const o=d=>({baseOptions:{modelAssetPath:MODEL,delegate:d},runningMode:'VIDEO',numHands:2,minHandDetectionConfidence:.5,minHandPresenceConfidence:.5,minTrackingConfidence:.5});
try{lm=await m.HandLandmarker.createFromOptions(fs,o('GPU'))}catch(e){lm=await m.HandLandmarker.createFromOptions(fs,o('CPU'))}}
const v2s=(x,y)=>{const vw=video.videoWidth,vh=video.videoHeight,W=hm.clientWidth,H=hm.clientHeight,k=Math.max(W/vw,H/vh);
if(facing=='user')x=1-x;return[(W-vw*k)/2+x*vw*k,(H-vh*k)/2+y*vh*k]};
/* her el: çimdik durumu (kararlı olsun diye iki eşik ve kısa gecikme) */
let hs=[],lastT=-1;
function frame(){raf=requestAnimationFrame(frame);const W=hm.clientWidth,H=hm.clientHeight,dp=devicePixelRatio;cx.setTransform(dp,0,0,dp,0,0);cx.clearRect(0,0,W,H);
if(!lm||video.readyState<2||!video.videoWidth)return;const now=performance.now();if(now<=lastT)return;lastT=now;
let res;try{res=lm.detectForVideo(video,now)}catch(e){return}
const cur=(res.landmarks||[]).map(L=>{const P=i=>v2s(L[i].x,L[i].y),th=P(4),ix=P(8),wr=P(0),mc=P(9),sz=Math.hypot(wr[0]-mc[0],wr[1]-mc[1])||1;
return{th,ix,pts:L.map((_,i)=>P(i)),r:Math.hypot(th[0]-ix[0],th[1]-ix[1])/sz,m:[(th[0]+ix[0])/2,(th[1]+ix[1])/2]}});
/* önceki karedeki ellerle eşleştir (en yakın) */
const nx=cur.map(c=>{let b=null,bd=1e9;for(const h of hs){const d=Math.hypot(h.m[0]-c.m[0],h.m[1]-c.m[1]);if(d<bd&&!h.used){bd=d;b=h}}
if(b&&bd<W*.25){b.used=1;return Object.assign(b,c,{lost:0})}return Object.assign(c,{pin:0,cnt:0,lost:0})});
hs.forEach(h=>{if(!h.used&&h.pin){h.lost++;if(h.lost<8)nx.push(h);else if(h.own){h.own=0;drop(app(Hi,...h.m))}}delete h.used});
hs=nx;hs.forEach(h=>delete h.used);
for(const h of hs){if(h.lost)continue;
if(!h.pin){h.cnt=h.r<.33?h.cnt+1:0;if(h.cnt>=2){h.pin=1;h.cnt=0;if(!drag&&tp==null){h.own=1;grab(app(Hi,...h.m))}}}
else{h.cnt=h.r>.5?h.cnt+1:0;if(h.cnt>=2){h.pin=0;h.cnt=0;if(h.own){h.own=0;drop(app(Hi,...h.m))}}}
if(h.own)moveTo(app(Hi,...h.m));else if(!drag&&tp==null)moveTo(app(Hi,...h.m));
/* çizim: iskelet ve imleç */
cx.strokeStyle='rgba(255,255,255,.35)';cx.lineWidth=2;cx.beginPath();
for(const ch of[[0,1,2,3,4],[0,5,6,7,8],[5,9,10,11,12],[9,13,14,15,16],[13,17,18,19,20],[0,17]]){ch.forEach((k,j)=>j?cx.lineTo(...h.pts[k]):cx.moveTo(...h.pts[k]))}cx.stroke();
cx.fillStyle=h.pin?'#f1c94b':'rgba(255,255,255,.85)';cx.beginPath();cx.arc(...h.m,h.pin?13:9,0,7);cx.fill();
cx.strokeStyle='#000a';cx.lineWidth=2;cx.stroke()}}
HAND.start=async()=>{if(!isSecureContext){alert('Kamera için sayfa https ile açılmalı (ör. https://rks020.github.io/101/ar/).');return}
if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){alert('Bu tarayıcı kameraya erişemiyor.');return}
HAND.on=1;hm.classList.add('on');document.body.classList.add('hand');setPlane();HAND.draw();
try{st('Kamera açılıyor…');await openCam();setPlane();st('El algılama yükleniyor (ilk seferde ~10 MB)…');await loadLM();
st(localStorage.getItem('okey101cal')?'':'İpucu: önce "Köşeleri ayarla" ile oyun alanını masana oturt.');cancelAnimationFrame(raf);frame();
if(!localStorage.getItem('okey101cal'))calStart()}
catch(e){console.error(e);st('Başlatılamadı: '+(e.message||e)+' · Ekrana dokunarak da oynayabilirsin.')}};
HAND.stop=()=>{HAND.on=0;cancelAnimationFrame(raf);if(stream){stream.getTracks().forEach(t=>t.stop());stream=null}video.srcObject=null;
hm.classList.remove('on');document.body.classList.remove('hand');drag=null;render()};
HAND.p2s=(x,y)=>app(Hm,x,y);/* test ve hata ayıklama için: oyun alanı noktası → ekran */
q('#hx').onclick=HAND.stop;q('#hk').onclick=calStart;q('#hd').onclick=()=>$('#df1').click();
q('#hf').onclick=async()=>{facing=facing=='user'?'environment':'user';localStorage.setItem('okey101cam',facing);try{await openCam();setPlane()}catch(e){st('Kamera değiştirilemedi.')}};
$('#hs').onclick=HAND.start;
})();
"""

rep("<title>101 Okey 3D</title>", "<title>101 Okey · Masada elle</title>")
rep("<h1>101 Okey</h1>", "<h1>101 Okey · Masada elle oyna</h1>")
# 3B sahne ve kişisel modeller bu sürümde yüklenmez: telefon gücü el algılamaya kalsın
for tag in ('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>',
            '<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/loaders/GLTFLoader.js"></script>',
            '<script src="models/merve.glb.js"></script>', '<script src="models/sinem.glb.js"></script>',
            '<script src="models/enes.glb.js"></script>'):
    rep(tag + "\n", "")
rep("</style></head>", CSS + "</style></head>")
rep('<div id="info"></div>',
    '<div id="info"></div>\n<div id="hand0"><button id="hs">✋ Masada elle oyna</button>'
    '<span>Telefonu tutucuya koy, kamerası masaya ve ellerine baksın. Baş ve işaret parmağını birleştir (çimdik): taşı tut, sürükle, bırak.</span></div>')
# her ekran güncellemesinde masadaki çizim de yenilensin
rep("function render(){", "function render(){if(window.HAND&&HAND.on)HAND.draw();")
rep("const up3=()=>T&&T.up();", HAND_JS + "const up3=()=>T&&T.up();")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(s)
print("yazıldı:", OUT, len(s))
