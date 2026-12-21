"""Blender (MPFB) ile genel Bot 3 karakterini (kimseye benzemeyen, CC0 varlıklar) kurar, oyun için GLB olarak dışa aktarır.
Kullanım: blender -b --factory-startup=0 --python build_bot3.py -- <cikti.glb> <onizleme.png>"""
import bpy, sys, importlib, os, math, addon_utils
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, PREVIEW = argv[0], argv[1]

MOD = "bl_ext.user_default.mpfb"
addon_utils.enable(MOD, default_set=True)
svc = importlib.import_module(MOD + ".services")
HS = svc.HumanService

# boş sahne
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()

info = HS._create_default_human_info_dict()
info["name"] = "Bot3"
info["phenotype"].update(gender=1.0, age=0.68, muscle=0.5, weight=0.62, proportions=0.6, height=0.5,
                         race={"asian": 0.1, "caucasian": 0.85, "african": 0.05})
T = lambda n, v: {"target": n, "value": v}
info["targets"] = [T("head-square", 0.3), T("head-fat-incr", 0.2), T("nose-scale-depth-incr", 0.2)]
info["rig"] = "mixamo"
info["eyes"] = "high-poly/high-poly.mhclo"
info["eyebrows"] = "eyebrow001/eyebrow001.mhclo"
info["eyelashes"] = "eyelashes01/eyelashes01.mhclo"
info["hair"] = "short02/short02.mhclo"
info["clothes"] = ["male_casualsuit03/male_casualsuit03.mhclo", "shoes01/shoes01.mhclo"]
info["skin_mhmat"] = "middleage_caucasian_male/middleage_caucasian_male.mhmat"
info["skin_material_type"] = "MAKESKIN"
info["eyes_material_type"] = "MAKESKIN"

st = HS.get_default_deserialization_settings()
st["subdiv_levels"] = 0
body = HS.deserialize_from_dict(info, st)

objs = [o for o in bpy.data.objects]
rig = next(o for o in objs if o.type == "ARMATURE")
meshes = [o for o in objs if o.type == "MESH"]
print("OBJECTS", [(o.name, o.type) for o in objs])

DATA = os.path.expanduser("~/Library/Application Support/Blender/5.3/mpfb/data")

def tex_nodes(o):
    for s in o.material_slots:
        if s.material and s.material.use_nodes:
            for n in s.material.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image:
                    yield s.material, n

# kahverengi göz
for o in meshes:
    if "eye" in o.name.lower() and "brow" not in o.name.lower() and "lash" not in o.name.lower():
        for mat, n in tex_nodes(o):
            n.image = bpy.data.images.load(os.path.join(DATA, "eyes/materials/brown.png" if os.path.exists(os.path.join(DATA, "eyes/materials/brown.png")) else "eyes/materials/brown_eye.png"))

import numpy as np
def img_arr(img):
    a = np.empty(img.size[0] * img.size[1] * 4, dtype=np.float32); img.pixels.foreach_get(a)
    return a.reshape(img.size[1], img.size[0], 4)
def put(node, arr, name):
    h, w = arr.shape[:2]
    new = bpy.data.images.new(name, w, h, alpha=True)
    new.pixels.foreach_set(np.clip(arr, 0, 1).ravel()); new.pack(); node.image = new

def uv_mask(o, w, h, poly_ok):
    """UV uzayında seçili yüzeyleri maskeye çizer (üçgen tarama)."""
    me = o.data; uv = me.uv_layers.active.data; m = np.zeros((h, w), np.float32)
    for poly in me.polygons:
        if not poly_ok(poly): continue
        pts = [uv[li].uv for li in poly.loop_indices]
        for k in range(1, len(pts) - 1):
            tri = [pts[0], pts[k], pts[k + 1]]
            xs = [p.x * w for p in tri]; ys = [p.y * h for p in tri]
            x0, x1 = int(max(0, min(xs))), int(min(w - 1, max(xs) + 1)); y0, y1 = int(max(0, min(ys))), int(min(h - 1, max(ys) + 1))
            if x1 < x0 or y1 < y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
            (ax, bx, cx), (ay, by, cy) = xs, ys
            d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(d) < 1e-9: continue
            l1 = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / d; l2 = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / d
            inside = (l1 >= 0) & (l2 >= 0) & (l1 + l2 <= 1)
            m[y0:y1 + 1, x0:x1 + 1][inside] = 1
    return m

def blur(m, r=3):
    for _ in range(r):
        m = (m + np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 5
    return m

# saç: koyu kır (kır düşmüş siyah)
for o in meshes:
    if "short02" in o.name.lower():
        for mat, n in tex_nodes(o):
            a = img_arr(n.image); g = a[..., :3].mean(-1, keepdims=True)
            a[..., :3] = np.array([.3, .28, .27], np.float32) * (.6 + 1.1 * g)
            put(n, a, "bot3_hair")
# dokuları küçült: oyunda hızlı yüklensin
for img in bpy.data.images:
    if img.size[0] > 1024:
        img.scale(1024, int(1024 * img.size[1] / img.size[0]))
        img.pack()

# oyunun beklediği uç kemikleri ekle: parmak uçları (…4), HeadTop_End, Toe_End
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
eb = rig.data.edit_bones
def tip(parent, name):
    p = eb.get(parent)
    if not p or eb.get(name):
        return
    b = eb.new(name)
    d = p.tail - p.head
    b.head = p.tail.copy()
    b.tail = p.tail + d * 0.5
    b.parent = p
    b.use_deform = False
for s in ("Left", "Right"):
    for f in ("Thumb", "Index", "Middle", "Ring", "Pinky"):
        tip(f"mixamorig:{s}Hand{f}3", f"mixamorig:{s}Hand{f}4")
    tip(f"mixamorig:{s}ToeBase", f"mixamorig:{s}Toe_End")
tip("mixamorig:Head", "mixamorig:HeadTop_End")
bpy.ops.object.mode_set(mode="OBJECT")
print("BONES", len(rig.data.bones))

# önizleme: yüz ve üst gövde
head = rig.pose.bones["mixamorig:Head"]
hp = rig.matrix_world @ head.head
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 70
cam = bpy.data.objects.new("cam", cam_data); bpy.context.scene.collection.objects.link(cam)
cam.location = hp + Vector((0.3, -2.2, -0.15))
cam.rotation_euler = (Vector(hp + Vector((0, 0, -0.05))) - cam.location).to_track_quat("-Z", "Y").to_euler()
bpy.context.scene.camera = cam
for (loc, e) in (((1.5, -2, 2.2), 900), ((-2, -1.5, 1.6), 350), ((0, 2, 2.5), 400)):
    ld = bpy.data.lights.new("l", "AREA"); ld.energy = e; ld.size = 2
    lo = bpy.data.objects.new("l", ld); lo.location = loc
    lo.rotation_euler = (Vector(hp) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(lo)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 700, 900
sc.world = sc.world or bpy.data.worlds.new("w")
sc.world.color = (0.12, 0.1, 0.09)
sc.render.filepath = PREVIEW
try:
    bpy.ops.render.render(write_still=True)
    print("PREVIEW OK")
except Exception as e:
    print("PREVIEW FAIL", e)
for o in list(bpy.data.objects):
    if o.type in ("CAMERA", "LIGHT"):
        bpy.data.objects.remove(o)

# şekil anahtarlarını gövdeye işle, maske gibi düzenleyicileri uygula (iskelet hariç): yardımcı geometri ve kıyafet altındaki ten gitmesin
for o in [o for o in bpy.data.objects if o.type == "MESH"]:
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    if o.data.shape_keys:
        bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
    for md in list(o.modifiers):
        if md.type != "ARMATURE":
            try:
                bpy.ops.object.modifier_apply(modifier=md.name)
            except Exception as e:
                print("MODFAIL", o.name, md.name, e); o.modifiers.remove(md)
    print("MESH", o.name, len(o.data.vertices), [m.type for m in o.modifiers])

# dışa aktar
bpy.ops.object.select_all(action="DESELECT")
for o in bpy.data.objects:
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_skins=True,
                          export_animations=False, export_morph=False, export_apply=True,
                          export_yup=True)
print("EXPORT OK", OUT, os.path.getsize(OUT))
