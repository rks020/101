"""101 Okey 3D'nin AR sürümünü üretir: ar/index.html.
Orijinal oyuna (101 Okey 3D.html) dokunmaz; onu okur, AR eklerini yapıp ar/ klasörüne yazar.
Orijinal oyunda bir şey değişince yeniden çalıştır:  python3 tools/build_ar.py

İki kip:
- WebXR (Android Chrome): kamera masayı tanır, sanal masa gerçek masaya oturur; ıstaka ve düğmeler kameranın üstünde (dom-overlay).
- Kamera kipi (iPhone vb.): arka kamera arka planda, sanal masa üstüne çizilir, jiroskopla döner.
Her ikisi de güvenli bağlantı (https) ister."""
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
/* ---------- AR ---------- */
#arbar{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0}
#arbar .in,#arbar .xr,#arbar .cm{display:none}#arst{font-size:13px;opacity:.9}
body.ar #arbar .in{display:inline-block}body.ar #arbar .out{display:none}
body.ar:not(.xr) #arbar .xr,body.ar:not(.cam) #arbar .cm{display:none}
#cv{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;display:none;background:#000}
html.ar,body.ar{background:transparent!important}body.ar{padding:0}body.ar::before{display:none}
body.ar.cam #cv{display:block}
body.ar main{position:fixed;inset:0;max-width:none;display:flex;flex-direction:column;pointer-events:none;
padding:calc(env(safe-area-inset-top,0px) + 6px) 8px calc(env(safe-area-inset-bottom,0px) + 6px);overflow:hidden}
body.ar main>*{pointer-events:auto}
body.ar #scene{position:fixed;inset:0;height:auto;border-radius:0;background:transparent;z-index:-1}
body.ar.xr #scene canvas{visibility:hidden}
body.ar h1,body.ar details,body.ar #es,body.ar #rs,body.ar #s1,body.ar #s2{display:none}
body.ar #info{background:rgba(0,0,0,.5);border-radius:8px;padding:3px 8px;margin:0;font-size:12px}
body.ar #info .t{width:26px;height:36px;font-size:14px}
body.ar #arbar{margin:4px 0}body.ar #arbar button{padding:6px 10px;font-size:13px}
body.ar #arst{background:rgba(0,0,0,.5);padding:3px 8px;border-radius:8px}
body.ar #msg{background:rgba(10,36,23,.82);font-size:13px;margin:4px 0;padding:6px 10px}
body.ar .box{background:rgba(10,36,23,.72);max-height:17vh;overflow:auto;margin:0;padding:6px}
body.ar .box h2{display:none}
body.ar #calc{margin:auto 0 4px;background:rgba(0,0,0,.5);border-radius:8px;padding:3px 8px;font-size:12px;align-self:flex-start}
body.ar #rack{gap:6px 2px;padding:6px;opacity:.96}
body.ar #btns{margin:4px 0 0;gap:4px}body.ar #btns button{padding:7px 9px;font-size:12px}
"""

AR_JS = r"""
/* ---------- AR kipi ---------- */
const AR={on:'',s:.07,placed:0,yaw:0,p:null,q0:null};
AR.init=o=>Object.assign(AR,o);
const arSt=t=>{$('#arst').textContent=t};
AR.env=on=>{const{R,xs,ENV}=AR;ENV.forEach(o=>o.visible=!on);xs.background=on?null:AR.bg;xs.fog=on?null:AR.fog;R.setClearAlpha(on?0:1);
document.documentElement.classList.toggle('ar',!!on);document.body.classList.toggle('ar',!!on);document.body.classList.toggle('xr',on=='xr');document.body.classList.toggle('cam',on=='cam');
if(!on){R.clippingPlanes=[];AR.sc.visible=true;AR.sc.scale.setScalar(1);AR.sc.position.set(0,0,0);AR.sc.rotation.set(0,0,0);AR.ret.visible=false;AR.shadow(1)}
setTimeout(AR.fit,50)};
/* ışığın gölge kamerası ölçekle birlikte küçülsün */
AR.shadow=k=>{const c=AR.spot.shadow.camera;c.near=4*k;c.far=30*k;c.updateProjectionMatrix()};
AR.start=async()=>{if(!AR.R){arSt('3B sahne yüklenemedi.');return}
if(!isSecureContext){arSt('AR için sayfa https ile açılmalı (ör. GitHub Pages).');return}
let xr=false;try{xr=!!(navigator.xr&&await navigator.xr.isSessionSupported('immersive-ar'))}catch(e){}
try{xr?await AR.startXR():await AR.startCam()}catch(e){console.error(e);arSt('AR başlatılamadı: '+(e.message||e));AR.stop()}};
/* --- WebXR: masa yüzeyini bul, sanal masayı oraya oturt --- */
AR.startXR=async()=>{const{R}=AR,root=document.querySelector('main');
const ss=await navigator.xr.requestSession('immersive-ar',{requiredFeatures:['hit-test'],optionalFeatures:['dom-overlay'],domOverlay:{root}});
AR.on='xr';AR.ss=ss;AR.placed=0;AR.env('xr');AR.sc.visible=false;
R.xr.setReferenceSpaceType('local');await R.xr.setSession(ss);
AR.hts=await ss.requestHitTestSource({space:await ss.requestReferenceSpace('viewer')});
ss.addEventListener('end',()=>{AR.hts=null;AR.ss=null;if(AR.on=='xr'){AR.on='';AR.env(0)}arSt('AR kapandı.')});
ss.addEventListener('select',()=>{if(!AR.placed)AR.place()});
arSt('Telefonu masaya doğrult; sarı halka masanın ortasına gelince dokun ya da "Buraya yerleştir"e bas.')};
/* düğmelere ve ıstakaya dokunmak masayı yerleştirmesin */
document.querySelector('main').addEventListener('beforexrselect',e=>{if(e.target.closest('button,#rack,.box,#df,#win,#info,#msg,#calc'))e.preventDefault()});
AR.tick=frame=>{if(AR.on!='xr'||!frame||!AR.hts)return;const res=frame.getHitTestResults(AR.hts);
if(res.length){const pose=res[0].getPose(AR.R.xr.getReferenceSpace());AR.ret.matrix.fromArray(pose.transform.matrix);AR.ret.visible=!AR.placed;AR.has=1}else{AR.ret.visible=false;AR.has=0}};
AR.place=()=>{const{R,sc,cam,TOP,THREE}=AR;
if(AR.on!='xr')return;if(!AR.has&&!AR.p){arSt('Henüz masa yüzeyi bulunamadı: telefonu yavaşça gezdir.');return}
if(AR.has){const p=new THREE.Vector3().setFromMatrixPosition(AR.ret.matrix),c=new THREE.Vector3().setFromMatrixPosition(R.xr.getCamera(cam).matrixWorld);
AR.p=p;AR.yaw=Math.atan2(c.x-p.x,c.z-p.z)}
const p=AR.p,k=AR.s;sc.scale.setScalar(k);sc.rotation.set(0,AR.yaw,0);sc.position.set(p.x,p.y-TOP*k,p.z);sc.visible=true;AR.placed=1;AR.ret.visible=false;
R.clippingPlanes=[new THREE.Plane(new THREE.Vector3(0,1,0),-(p.y-.004))];AR.shadow(k);
arSt('Masa yerleşti. Büyüt/Küçült ile boyunu ayarla; yerini değiştirmek için "Yeniden yerleştir".')};
AR.again=()=>{if(AR.on!='xr')return;AR.placed=0;AR.p=null;AR.sc.visible=false;arSt('Yeni yeri göster; halka çıkınca dokun.')};
AR.size=f=>{AR.s=Math.min(.25,Math.max(.03,AR.s*f));if(AR.on=='xr'&&AR.placed)AR.place();if(AR.on=='cam')AR.camZoom*=1/f};
/* --- kamera kipi: arka kamera arkada, sanal masa önde, jiroskopla döner --- */
AR.startCam=async()=>{
if(window.DeviceOrientationEvent&&DeviceOrientationEvent.requestPermission){try{await DeviceOrientationEvent.requestPermission()}catch(e){}}
if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)throw new Error('bu tarayıcı kameraya erişemiyor');
const st=await navigator.mediaDevices.getUserMedia({video:{facingMode:{ideal:'environment'}},audio:false});
const v=$('#cv');v.srcObject=st;AR.st=st;await v.play().catch(()=>{});
if(THREE.DeviceOrientationControls&&!AR.dc)AR.dc=new THREE.DeviceOrientationControls(new THREE.Object3D());
AR.q0=null;AR.camZoom=1;AR.on='cam';AR.env('cam');
AR.R.clippingPlanes=[new AR.THREE.Plane(new AR.THREE.Vector3(0,1,0),-(AR.TOP-.05))];
arSt('Telefonu masaya doğrult ve "Ortala"ya bas. Sanal masa telefonun dönüşünü takip eder.')};
AR.center=()=>{AR.q0=null};
AR.gyro=(cam,P,L)=>{const z=AR.camZoom||1;cam.position.set(L.x+(P.x-L.x)*z,L.y+(P.y-L.y)*z,L.z+(P.z-L.z)*z);cam.lookAt(L);
const dc=AR.dc;if(!dc)return;dc.update();if(!dc.deviceOrientation||dc.deviceOrientation.alpha==null)return;
const q=dc.object.quaternion;if(!AR.q0){AR.q0=q.clone();return}
cam.quaternion.multiply(AR.q0.clone().invert().multiply(q))};
AR.stop=()=>{if(AR.ss){AR.ss.end().catch(()=>{})}if(AR.st){AR.st.getTracks().forEach(t=>t.stop());AR.st=null;$('#cv').srcObject=null}
AR.on='';if(AR.R)AR.env(0);arSt('')};
/* hangi kameradan bakılıyor: etiketlerin yeri için */
AR.pc=cam=>{if(AR.on=='xr'&&AR.R.xr.isPresenting){const c=AR.R.xr.getCamera(cam);return c.cameras&&c.cameras[0]||c}return cam};
$('#ar1').onclick=AR.start;$('#ar2').onclick=AR.place;$('#ar3').onclick=AR.again;$('#ar4').onclick=()=>AR.size(1/1.15);$('#ar5').onclick=()=>AR.size(1.15);
$('#ar6').onclick=AR.center;$('#ar0').onclick=AR.stop;
"""

# başlık ve açıklama
rep("<title>101 Okey 3D</title>", "<title>101 Okey AR</title>")
rep("<h1>101 Okey</h1>", "<h1>101 Okey · AR</h1>")
# kişisel modeller üst klasörde
for n in ("merve", "sinem", "enes"):
    rep(f'<script src="models/{n}.glb.js"></script>', f'<script src="../models/{n}.glb.js"></script>')
rep("SRC=f=>['models/'+f,", "SRC=f=>['../models/'+f,")
rep('<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/loaders/GLTFLoader.js"></script>',
    '<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/loaders/GLTFLoader.js"></script>\n'
    '<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/DeviceOrientationControls.js"></script>')
# stil ve arayüz
rep("</style></head><body><main>", CSS + "</style></head><body><video id=\"cv\" playsinline muted autoplay></video><main>")
rep('<div id="info"></div>',
    '<div id="info"></div>\n<div id="arbar"><button id="ar1" class="out">📷 AR\'da oyna</button>'
    '<button id="ar2" class="in xr">Buraya yerleştir</button><button id="ar3" class="in xr g">Yeniden yerleştir</button>'
    '<button id="ar6" class="in cm g">Ortala</button><button id="ar4" class="in g">Küçült</button><button id="ar5" class="in g">Büyüt</button>'
    '<button id="ar0" class="in g">AR\'dan çık</button><span id="arst">Telefonda aç, "AR\'da oyna"ya bas ve kamerayı masaya doğrult.</span></div>')
# AR'da sahne tüm ekran: bir taşı arayüzün dışına (kameranın üstüne) bırakmak = atmak
rep("const inScene=e=>{",
    "const inScene=e=>{if(document.body.classList.contains('ar')){const d=document.querySelector('#rack .t.drag');if(d)d.style.visibility='hidden';"
    "const s=document.elementFromPoint(e.clientX,e.clientY);if(d)d.style.visibility='';return!!(s&&s.closest('#scene'))}")
# 3B: saydam çizici, WebXR açık, sahne dış sahnenin içinde (yerleştirmek için taşınır/ölçeklenir)
rep("R=new THREE.WebGLRenderer({antialias:true});", "R=new THREE.WebGLRenderer({antialias:true,alpha:true});R.xr.enabled=true;")
rep("const sc=new THREE.Scene();sc.background=new THREE.Color(0x1c130d);sc.fog=new THREE.Fog(0x1c130d,32,75);",
    "const sc=new THREE.Scene(),xs=new THREE.Scene(),ENV=[];xs.add(sc);xs.background=new THREE.Color(0x1c130d);xs.fog=new THREE.Fog(0x1c130d,32,75);")
rep("floor.rotation.x=-PI/2;sc.add(floor);", "floor.rotation.x=-PI/2;sc.add(floor);ENV.push(floor);")
rep("room.position.y=16.99;sc.add(room);", "room.position.y=16.99;sc.add(room);ENV.push(room);")
rep("rug.position.y=.02;sc.add(rug);", "rug.position.y=.02;sc.add(rug);ENV.push(rug);")
rep("shade.position.y=20.4;sc.add(shade);", "shade.position.y=20.4;sc.add(shade);ENV.push(shade);")
rep("bulb.position.y=19.9;sc.add(bulb);", "bulb.position.y=19.9;sc.add(bulb);ENV.push(bulb);")
rep("cord.position.y=28;sc.add(cord)}", "cord.position.y=28;sc.add(cord);ENV.push(cord)}")
rep("T={up:sync,meldAt(cx,cy){", "T={up:sync,meldAt(cx,cy){if(AR.on=='xr')return null;")
# döngü: setAnimationLoop (WebXR'da da çalışır)
rep("(function loop(now){requestAnimationFrame(loop);", "R.setAnimationLoop((now,frame)=>{")
rep("cam.position.set(camP.x+(SPD<1?0:Math.sin(now/5200)*.35),camP.y+(SPD<1?0:Math.sin(now/3700)*.12),camP.z);cam.lookAt(camL);\nR.render(sc,cam);",
    "if(AR.on=='cam')AR.gyro(cam,camP,camL);else{cam.position.set(camP.x+(SPD<1?0:Math.sin(now/5200)*.35),camP.y+(SPD<1?0:Math.sin(now/3700)*.12),camP.z);cam.lookAt(camL)}\n"
    "AR.tick(frame);R.render(xs,cam);const PC=AR.pc(cam);")
rep("a.head.localToWorld(V(0,2.35,0))).project(cam);", "a.head.localToWorld(V(0,2.35,0))).project(PC);l.style.display=p.z>1||(AR.on=='xr'&&!AR.placed)?'none':'';")
rep("l.style.top=cl((1-p.y)/2*H2,26,H2-4)+'px'})})(0);",
    "l.style.top=cl((1-p.y)/2*H2,26,H2-4)+'px'})});\n"
    "{const ret=new THREE.Mesh(new THREE.RingGeometry(.07,.09,40).rotateX(-PI/2),new THREE.MeshBasicMaterial({color:0xf1c94b}));ret.matrixAutoUpdate=false;ret.visible=false;xs.add(ret);\n"
    "AR.init({R,sc,xs,cam,ENV,spot,TOP,THREE,ret,fit,bg:xs.background,fog:xs.fog})}")
rep("const up3=()=>T&&T.up();", AR_JS + "const up3=()=>T&&T.up();")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(s)
print("yazıldı:", OUT, len(s))
