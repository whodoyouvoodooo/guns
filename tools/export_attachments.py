"""Export every asset-marked collection of the MW2 attachments library as its own GLB.

blender --background LIB.blend --python export_attachments.py -- OUT_DIR TEX_CACHE WORKER_INDEX WORKER_COUNT [NAME_FILTER]

Materials are rebuilt as plain glTF PBR:
  base color  <- RGB of the color texture (Greyhound wires it through Gamma 2.2 = sRGB decode)
  metallic    <- alpha of the color texture
  roughness   <- 1 - gloss (_g)
  normal      <- _n, green channel flipped when the map is DirectX-style (decided per texture
                 by which orientation gives the more integrable, i.e. lower-curl, normal field)
  glass       <- PrincipledGlass lenses become a dark semi-transparent BLEND lens
"""
import json
import os
import re
import struct
import sys
import traceback

import bpy
import numpy as np

ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT_DIR, TEX_DIR = ARGS[0], ARGS[1]
WI, WN = int(ARGS[2]), int(ARGS[3])
NAME_FILTER = [s.strip().casefold() for s in ARGS[4].split(',')] if len(ARGS) > 4 and ARGS[4] else None
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TEX_DIR, exist_ok=True)

CATEGORIES = [
    ('melee', r'^melee'),
    ('magazines', r'mag\b|drum'),
    ('optics', r'optic|scope|scpe|holo|reflex|hybrid|hyrbrid|minired|schlager|teplo|cronen|forge tac|therm'),
    ('muzzles', r'^(comp|flash\d|sup|silencer|sub\d|shotgun choke)'),
    ('underbarrel', r'^(grip|bipod|merc foregrip|harbinger)'),
    ('lasers_lights', r'laser|flashlight'),
]


def category(name):
    low = name.strip().casefold()
    for cat, pat in CATEGORIES:
        if re.search(pat, low):
            return cat
    return 'other'


def slug(name):
    return re.sub(r'[^a-z0-9]+', '_', name.strip().casefold()).strip('_')


def pixels(img):
    w, h = img.size
    a = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(h, w, 4)


def resized(img, w, h):
    if tuple(img.size) == (w, h):
        return pixels(img)
    tmp = img.copy()
    tmp.scale(w, h)
    p = pixels(tmp)
    bpy.data.images.remove(tmp)
    return p


def save_png(arr, path, name):
    h, w = arr.shape[:2]
    rgba = np.ones((h, w, 4), np.float32)
    rgba[..., :arr.shape[2]] = arr[..., :4]
    img = bpy.data.images.new(name, w, h, alpha=False)
    img.pixels.foreach_set(rgba.ravel())
    img.filepath_raw = path
    img.file_format = 'PNG'
    img.save()
    bpy.data.images.remove(img)


def is_directx(normal_px):
    """Pick the green-channel orientation that makes the normal field closest to curl-free."""
    step = max(1, normal_px.shape[1] // 512)
    n = normal_px[::step, ::step]
    gx = -(n[..., 0] * 2 - 1)
    gy = -(n[..., 1] * 2 - 1)            # Blender rows run bottom-up, so +y is up (OpenGL frame)
    def curl(gy_):
        return np.abs(np.gradient(gx, axis=0) - np.gradient(gy_, axis=1)).mean()
    return curl(-gy) < curl(gy) * 0.9


def linked_image(socket):
    """Follow a socket upstream through Gamma/Invert to an image node. Returns (image, output_name, inverted)."""
    inverted = False
    while socket.is_linked:
        link = socket.links[0]
        node = link.from_node
        if node.bl_idname == 'ShaderNodeTexImage':
            return node.image, link.from_socket.name, inverted
        if node.bl_idname == 'ShaderNodeInvert':
            inverted = not inverted
            socket = node.inputs['Color']
        elif node.bl_idname in ('ShaderNodeGamma', 'ShaderNodeNormalMap'):
            socket = node.inputs['Color']
        else:
            return None, None, inverted
    return None, None, inverted


BAKED = {}


def bake_material(mat):
    """Return dict of baked texture paths for a Greyhound-style material (cached per source images)."""
    nt = mat.node_tree
    if any(n.bl_idname == 'ShaderNodeGroup' and n.node_tree and n.node_tree.name.startswith('PrincipledGlass') for n in nt.nodes):
        return {'glass': True}
    p = next((n for n in nt.nodes if n.bl_idname == 'ShaderNodeBsdfPrincipled'), None)
    if not p:
        return {}
    base_img, _, _ = linked_image(p.inputs['Base Color'])
    metal_img, metal_out, _ = linked_image(p.inputs['Metallic'])
    rough_img, _, rough_inv = linked_image(p.inputs['Roughness'])
    normal_img, _, _ = linked_image(p.inputs['Normal'])
    gloss_is_gloss = bool(rough_img) and (rough_inv or rough_img.name.split('.')[0].endswith('_g.png'))
    key = tuple(i.name if i else None for i in (base_img, metal_img, rough_img, normal_img)) + (metal_out, gloss_is_gloss)
    if key in BAKED:
        return BAKED[key]
    out = {'glass': False}
    tag = slug((base_img or rough_img or normal_img).name) if (base_img or rough_img or normal_img) else slug(mat.name)
    if base_img:
        px = pixels(base_img)
        path = os.path.join(TEX_DIR, f'{tag}_base.png')
        if not os.path.exists(path):
            save_png(px[..., :3], path, 'tmp_base')
        out['base'] = path
    if rough_img or metal_img:
        ref = base_img or rough_img or metal_img
        w, h = ref.size
        path = os.path.join(TEX_DIR, f'{tag}_mr.png')
        if not os.path.exists(path):
            mr = np.zeros((h, w, 3), np.float32)
            mr[..., 0] = 1.0
            if rough_img:
                g = resized(rough_img, w, h)[..., 0]
                mr[..., 1] = (1.0 - g) if gloss_is_gloss else g
            else:
                mr[..., 1] = p.inputs['Roughness'].default_value
            if metal_img:
                m = resized(metal_img, w, h)
                mr[..., 2] = m[..., 3] if metal_out == 'Alpha' else m[..., 0]
            save_png(mr, path, 'tmp_mr')
        out['mr'] = path
    if normal_img:
        px = pixels(normal_img)
        dx = bool(is_directx(px))
        path = os.path.join(TEX_DIR, f'{tag}_normal{"_dxflip" if dx else ""}.png')
        if not os.path.exists(path):
            n = px[..., :3].copy()
            if dx:
                n[..., 1] = 1.0 - n[..., 1]
            save_png(n, path, 'tmp_n')
        out['normal'] = path
        out['normal_dx'] = dx
    BAKED[key] = out
    return out


def load(path, non_color):
    img = bpy.data.images.load(path, check_existing=True)
    img.colorspace_settings.name = 'Non-Color' if non_color else 'sRGB'
    return img


GLTF_MATS = {}


def gltf_material(mat):
    if mat.name in GLTF_MATS:
        return GLTF_MATS[mat.name]
    info = bake_material(mat) if mat.use_nodes else {}
    new = bpy.data.materials.new('gltf_' + mat.name)
    new.use_nodes = True
    nodes, links = new.node_tree.nodes, new.node_tree.links
    nodes.clear()
    outn = nodes.new('ShaderNodeOutputMaterial')
    bsdf = nodes.new('ShaderNodeBsdfPrincipled')
    links.new(bsdf.outputs['BSDF'], outn.inputs['Surface'])
    new.use_backface_culling = True
    if info.get('glass'):
        bsdf.inputs['Base Color'].default_value = (0.02, 0.025, 0.03, 1)
        bsdf.inputs['Roughness'].default_value = 0.05
        bsdf.inputs['Metallic'].default_value = 0.0
        bsdf.inputs['Alpha'].default_value = 0.35
        new['gltf_alpha'] = 'BLEND'
    else:
        bsdf.inputs['Metallic'].default_value = 0.0
        bsdf.inputs['Roughness'].default_value = 0.6
        if info.get('base'):
            t = nodes.new('ShaderNodeTexImage'); t.image = load(info['base'], False)
            links.new(t.outputs['Color'], bsdf.inputs['Base Color'])
        if info.get('mr'):
            t = nodes.new('ShaderNodeTexImage'); t.image = load(info['mr'], True)
            sep = nodes.new('ShaderNodeSeparateColor')
            links.new(t.outputs['Color'], sep.inputs['Color'])
            links.new(sep.outputs['Green'], bsdf.inputs['Roughness'])
            links.new(sep.outputs['Blue'], bsdf.inputs['Metallic'])
        if info.get('normal'):
            t = nodes.new('ShaderNodeTexImage'); t.image = load(info['normal'], True)
            nm = nodes.new('ShaderNodeNormalMap')
            links.new(t.outputs['Color'], nm.inputs['Color'])
            links.new(nm.outputs['Normal'], bsdf.inputs['Normal'])
        new['gltf_alpha'] = 'OPAQUE'
    new['src'] = mat.name
    new['normal_dx'] = bool(info.get('normal_dx', False))
    GLTF_MATS[mat.name] = new
    return new


def patch_alpha(path, modes):
    data = open(path, 'rb').read()
    magic, version, _ = struct.unpack_from('<III', data, 0)
    chunks, off = [], 12
    while off < len(data):
        ln, ct = struct.unpack_from('<II', data, off)
        chunks.append([ct, data[off + 8:off + 8 + ln]]); off += 8 + ln
    doc = json.loads(chunks[0][1])
    for m in doc.get('materials', []):
        mode = modes.get(m.get('name'), 'OPAQUE')
        m.pop('doubleSided', None)
        if mode == 'OPAQUE':
            m.pop('alphaMode', None); m.pop('alphaCutoff', None)
        else:
            m['alphaMode'] = mode
    enc = json.dumps(doc, separators=(',', ':')).encode()
    enc += b' ' * ((4 - len(enc) % 4) % 4)
    chunks[0][1] = enc
    body = b''.join(struct.pack('<II', len(p), t) + p for t, p in chunks)
    open(path, 'wb').write(struct.pack('<III', magic, version, 12 + len(body)) + body)


def layer_collection(lc, col):
    if lc.collection == col:
        return lc
    for child in lc.children:
        hit = layer_collection(child, col)
        if hit:
            return hit
    return None


def main():
    scene = bpy.context.scene
    view_layer = bpy.context.view_layer
    assets = sorted((c for c in bpy.data.collections if c.asset_data), key=lambda c: c.name.casefold())
    if NAME_FILTER:
        assets = [c for c in assets if any(f in c.name.casefold() for f in NAME_FILTER)]
    report = []
    for i, col in enumerate(assets):
        if i % WN != WI:
            continue
        name, cat = col.name.strip(), category(col.name)
        out_path = os.path.join(OUT_DIR, cat, slug(name) + '.glb')
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        try:
            lc = layer_collection(view_layer.layer_collection, col)
            if lc is None:
                scene.collection.children.link(col)
                lc = layer_collection(view_layer.layer_collection, col)
            lc.exclude = False
            lc.hide_viewport = False
            col.hide_viewport = False
            for o in view_layer.objects:
                o.select_set(False)
            modes, dx = {}, 0
            for o in col.objects:
                o.hide_viewport = False
                o.hide_set(False)
                o.select_set(True)
                if o.type == 'MESH':
                    for slot in o.material_slots:
                        if slot.material and not slot.material.name.startswith('gltf_'):
                            new = gltf_material(slot.material)
                            slot.material = new
                        if slot.material:
                            modes[slot.material.name] = slot.material.get('gltf_alpha', 'OPAQUE')
                            dx += int(slot.material.get('normal_dx', False))
            bpy.ops.export_scene.gltf(
                filepath=out_path, export_format='GLB', use_selection=True,
                export_animations=False, export_skins=True, export_yup=True,
                export_tangents=True, export_materials='EXPORT', export_image_format='AUTO',
                export_apply=False)
            patch_alpha(out_path, modes)
            meshes = sum(1 for o in col.objects if o.type == 'MESH')
            report.append({'name': name, 'category': cat, 'file': f'{cat}/{slug(name)}.glb', 'meshes': meshes,
                           'materials': len(modes), 'glass': sum(1 for m in modes.values() if m == 'BLEND'),
                           'dx_normals': dx, 'bytes': os.path.getsize(out_path)})
            print('EXPORTED', name, '->', out_path, flush=True)
        except Exception as exc:
            traceback.print_exc()
            report.append({'name': name, 'category': cat, 'error': f'{type(exc).__name__}: {exc}'})
            print('FAILED', name, exc, flush=True)
        finally:
            for o in col.objects:
                o.select_set(False)
    with open(os.path.join(OUT_DIR, f'report_{WI}.json'), 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    print('WORKER_DONE', WI, len(report), flush=True)


main()
