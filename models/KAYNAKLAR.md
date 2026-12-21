# 3D insan modelleri

Bu klasördeki modeller three.js örnek deposundan (`mrdoob/three.js`, `examples/models/gltf`) indirildi:

| Dosya | Kaynak | Oyunda |
| --- | --- | --- |
| `readyplayer.me.glb` | Ready Player Me avatarı | Bot 1 (şapkalı, kırmızı ceket) ve Bot 2 (şapkasız, mavi ceket) |
| `Michelle.glb` | Adobe Mixamo karakteri "Michelle" | Bot 3 |

Lisansları kendi sahiplerine (Ready Player Me ve Adobe Mixamo) aittir. Kişisel kullanım dışında,
özellikle ticari kullanımda önce ilgili koşulları kontrol edin.

Oyun modelleri önce bu klasörden yükler. Sayfa `file://` ile açıldığında tarayıcı yerel dosyayı engellediği için
jsDelivr üzerinden GitHub deposundaki kopyaya, o da olmazsa three.js deposundaki aslına düşer.
Hiçbiri yüklenemezse basit, geometrik karakterler kullanılır.

## merve.glb (kişisel, GitHub'a gönderilmez)
- Blender 5.3 + MPFB 2.0.18 (MakeHuman) ile üretildi; gövde, saç (long01), göz, kaş, kirpik, kıyafet ve ten dokusu MakeHuman CC0 sistem varlıklarından.
- Yeniden üretmek: `blender -b --python tools/build_merve.py -- out.glb onizleme.png` ve ardından `python3 tools/fixglb.py out.glb models/merve.glb models/merve.glb.js`.

## enes.glb (kişisel, GitHub'a gönderilmez)
- Blender 5.3 + MPFB 2.0.18 ile üretildi: saç afro01 (açık kumrala boyandı), kıyafet male_casualsuit05 (ceket lacivert), MakeHuman CC0 varlıkları. Sakal (boyama + kabuk) ve güneş gözlüğü betikte elle oluşturuldu.
- Yeniden üretmek: `blender -b --python tools/build_enes.py -- out.glb onizleme.png` ve `python3 tools/fixglb.py out.glb models/enes.glb models/enes.glb.js ENES_GLB`.

## bot3.glb / bot3.glb.js (Bot 3)
Blender 5.3 + MPFB 2 eklentisiyle, yalnızca MakeHuman CC0 sistem varlıklarından üretilmiş, gerçek kimseye benzemeyen genel bir karakter (Mixamo iskeleti).
Mixamo "Michelle" yerine kullanılıyor: Michelle'in kolları gövdesine göre ~1,7 kat uzun olduğu için masada kol pozları bozuluyordu.
Yeniden üretmek: `blender -b --python tools/build_bot3.py -- bot3.glb onizleme.png` ve `python3 tools/fixglb.py bot3.glb models/bot3.glb models/bot3.glb.js BOT3_GLB`.

## sinem.glb (kişisel, GitHub'a gönderilmez) — Enes'in eşi, Bot 3'ün yerinde
- Blender 5.3 + MPFB 2.0.18 ile üretildi: saç long01 (koyu kahve), kıyafet female_casualsuit01 (bluz kırık beyaza boyandı, ön pat + düğmeler ve kollarda yaprak işlemesi dokuya çizildi; pantolon koyu), kırmızı ruj, MakeHuman CC0 varlıkları. Güneş gözlüğü Enes'teki gibi betikte elle oluşturuldu.
- Yeniden üretmek: `blender -b --python tools/build_sinem.py -- out.glb onizleme.png` ve `python3 tools/fixglb.py out.glb models/sinem.glb models/sinem.glb.js SINEM_GLB`.
- bot3.glb artık oyunda yüklenmiyor; dosyalar yedek olarak duruyor.
