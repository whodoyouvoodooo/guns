import json
import os
import re
import sys
import traceback
from pathlib import Path

import bpy

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
if len(ARGS) != 3:
    raise SystemExit('usage: blender --python convert_model.py -- MODEL_QC OUTPUT_GLB MATERIALS_JSON')
qc_path, out_path, materials_path = map(os.path.abspath, ARGS)

ROOT = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(ROOT, 'blender_source_tools'))
import io_scene_valvesource
io_scene_valvesource.register()

CORE_SEQUENCE = re.compile(
    r'^(?:idle(?:_.+)?|fire\w*|shoot\w*|reload(?:_empty|_fast|_fast_empty|_short|_loop)?|'
    r'draw\w*|holster\w*|look\w*|inspect\w*|melee\w*|jam|unjam|'
    r'semi_(?:on|off)|hybrid_(?:on|off)|'
    r'ubgl_(?:idle|fire|reload(?:_fast|_start|_end|_loop)?|raise|drop|melee\w*|look\w*))$',
    re.I,
)


def sequence_blocks(text):
    pattern = re.compile(r'\$sequence\s+"?([^"\s]+)"?\s*\{', re.I)
    for match in pattern.finditer(text):
        depth = 1
        end = match.end()
        while end < len(text) and depth:
            if text[end] == '{':
                depth += 1
            elif text[end] == '}':
                depth -= 1
            end += 1
        yield match.group(1), text[match.end():end - 1]


def normalize_entry(entry):
    """Accept both the old manifest format (name -> png path) and the new dict format."""
    if isinstance(entry, str):
        return {'base': entry, 'normal': None, 'orm': None, 'alpha_mode': 'OPAQUE',
                'double_sided': False, 'unlit': False, 'nodraw': False}
    return entry or {'base': None, 'normal': None, 'orm': None, 'alpha_mode': 'OPAQUE',
                     'double_sided': False, 'unlit': False, 'nodraw': False}


def load_image(path, non_color):
    if not path or not os.path.isfile(path):
        return None
    image = bpy.data.images.load(path, check_existing=True)
    image.colorspace_settings.name = 'Non-Color' if non_color else 'sRGB'
    image.alpha_mode = 'STRAIGHT'
    image.pack()
    return image


def build_material(material, entry):
    """Rebuild a Source material as an opaque (unless flagged) glTF PBR material."""
    material.use_nodes = True
    tree = material.node_tree
    nodes, links = tree.nodes, tree.links
    nodes.clear()
    output = nodes.new('ShaderNodeOutputMaterial')
    shader = nodes.new('ShaderNodeBsdfPrincipled')
    links.new(shader.outputs['BSDF'], output.inputs['Surface'])
    shader.inputs['Metallic'].default_value = 0.0
    shader.inputs['Roughness'].default_value = 0.55
    shader.inputs['Base Color'].default_value = (0.5, 0.5, 0.5, 1.0)
    shader.inputs['Alpha'].default_value = 1.0

    alpha_mode = entry.get('alpha_mode', 'OPAQUE')
    base = load_image(entry.get('base'), non_color=False)
    if base:
        node = nodes.new('ShaderNodeTexImage')
        node.image = base
        links.new(node.outputs['Color'], shader.inputs['Base Color'])
        if alpha_mode != 'OPAQUE' and base.channels == 4:
            links.new(node.outputs['Alpha'], shader.inputs['Alpha'])
        if entry.get('unlit'):
            links.new(node.outputs['Color'], shader.inputs['Emission Color'])
            shader.inputs['Emission Strength'].default_value = 1.0

    normal = load_image(entry.get('normal'), non_color=True)
    if normal:
        node = nodes.new('ShaderNodeTexImage')
        node.image = normal
        normal_map = nodes.new('ShaderNodeNormalMap')
        links.new(node.outputs['Color'], normal_map.inputs['Color'])
        links.new(normal_map.outputs['Normal'], shader.inputs['Normal'])

    orm = load_image(entry.get('orm'), non_color=True)
    if orm:
        node = nodes.new('ShaderNodeTexImage')
        node.image = orm
        split = nodes.new('ShaderNodeSeparateColor')
        links.new(node.outputs['Color'], split.inputs['Color'])
        links.new(split.outputs['Green'], shader.inputs['Roughness'])
        links.new(split.outputs['Blue'], shader.inputs['Metallic'])
    else:
        shader.inputs['Metallic'].default_value = 0.2

    material.use_backface_culling = not entry.get('double_sided', False)
    if hasattr(material, 'surface_render_method'):
        material.surface_render_method = 'BLENDED' if alpha_mode == 'BLEND' else 'DITHERED'
    print('MATERIAL', material.name, alpha_mode, 'base' if base else '-', 'normal' if normal else '-', 'orm' if orm else '-', flush=True)


def remove_nodraw_faces(manifest):
    hidden = {name for name, e in manifest.items() if isinstance(e, dict) and e.get('nodraw')}
    if not hidden:
        return
    import bmesh
    for obj in bpy.data.objects:
        if obj.type != 'MESH':
            continue
        slots = {i for i, s in enumerate(obj.material_slots) if s.material and s.material.name in hidden}
        if not slots:
            continue
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        doomed = [f for f in bm.faces if f.material_index in slots]
        bmesh.ops.delete(bm, geom=doomed, context='FACES')
        bm.to_mesh(obj.data)
        bm.free()
        print('NODRAW_REMOVED', obj.name, len(doomed), flush=True)


def patch_glb_materials(path, manifest):
    """Write alphaMode / doubleSided explicitly so no material is left see-through by accident."""
    import struct
    data = Path(path).read_bytes()
    magic, version, _ = struct.unpack_from('<III', data, 0)
    chunks, offset = [], 12
    while offset < len(data):
        length, ctype = struct.unpack_from('<II', data, offset)
        chunks.append([ctype, data[offset + 8:offset + 8 + length]])
        offset += 8 + length
    doc = json.loads(chunks[0][1].decode('utf-8'))
    counts = {}
    for mat in doc.get('materials', []):
        entry = normalize_entry(manifest.get(mat.get('name')))
        mode = entry.get('alpha_mode', 'OPAQUE')
        if mode == 'OPAQUE':
            mat.pop('alphaMode', None)
            mat.pop('alphaCutoff', None)
        else:
            mat['alphaMode'] = mode
            if mode == 'MASK':
                mat['alphaCutoff'] = 0.5
            else:
                mat.pop('alphaCutoff', None)
        if entry.get('double_sided'):
            mat['doubleSided'] = True
        else:
            mat.pop('doubleSided', None)
        counts[mode] = counts.get(mode, 0) + 1
    encoded = json.dumps(doc, separators=(',', ':')).encode('utf-8')
    encoded += b' ' * ((4 - len(encoded) % 4) % 4)
    chunks[0][1] = encoded
    body = b''.join(struct.pack('<II', len(p), t) + p for t, p in chunks)
    Path(path).write_bytes(struct.pack('<III', magic, version, 12 + len(body)) + body)
    print('ALPHA_MODES', counts, flush=True)


def main():
    qc = Path(qc_path)
    qc_text = qc.read_text(encoding='utf-8', errors='replace')
    chosen = {}
    for sequence_name, block in sequence_blocks(qc_text):
        if not CORE_SEQUENCE.match(sequence_name):
            continue
        fps_match = re.search(r'\bfps\s+([0-9.]+)', block, re.I)
        fps = float(fps_match.group(1)) if fps_match else 30.0
        for ref in re.findall(r'"([^"\r\n]+\.smd)"', block, re.I):
            smd_path = (qc.parent / ref.replace('\\', os.sep).replace('/', os.sep)).resolve()
            if smd_path.is_file():
                chosen[str(smd_path)] = fps
    print('SELECTED_CLIPS', len(chosen), [Path(p).stem for p in chosen], flush=True)

    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    result = bpy.ops.import_scene.smd(
        filepath=qc_path,
        doAnim=False,
        createCollections=True,
        makeCamera=False,
        append='NEW_ARMATURE',
        upAxis='Z',
        rotMode='QUATERNION',
    )
    print('QC_IMPORT', result, flush=True)

    for clip_path in chosen:
        print('IMPORT_CLIP', Path(clip_path).name, flush=True)
        bpy.ops.import_scene.smd(
            filepath=clip_path,
            append='VALIDATE',
            upAxis='Z',
            rotMode='QUATERNION',
        )

    manifest = json.loads(Path(materials_path).read_text(encoding='utf-8')) if os.path.isfile(materials_path) else {}
    for material in bpy.data.materials:
        build_material(material, normalize_entry(manifest.get(material.name)))
    remove_nodraw_faces(manifest)

    removed_helpers = []
    for obj in list(bpy.data.objects):
        if obj.type == 'MESH' and any(term in obj.name.casefold() for term in ('_physics', 'collision', 'hitbox')):
            removed_helpers.append(obj.name)
            bpy.data.objects.remove(obj, do_unlink=True)
    if removed_helpers:
        print('REMOVED_HELPER_MESHES', removed_helpers, flush=True)

    armature = next((o for o in bpy.context.scene.objects if o.type == 'ARMATURE'), None)
    if armature and armature.animation_data and armature.animation_data.action:
        action = armature.animation_data.action
        for slot in action.slots:
            bag = action.layers[0].strips[0].channelbag(slot)
            if not bag or not bag.fcurves:
                continue
            end_frame = max((point.co.x for curve in bag.fcurves for point in curve.keyframe_points), default=1)
            if end_frame <= 0:
                continue
            fps = next((v for p, v in chosen.items() if Path(p).stem.casefold() == slot.name_display.casefold()), 30.0)
            track = armature.animation_data.nla_tracks.new()
            track.name = slot.name_display
            strip = track.strips.new(slot.name_display, 0, action)
            strip.action_slot = slot
            strip.action_frame_start = 0
            strip.action_frame_end = max(end_frame, 1)
            strip.scale = 30.0 / fps
        bpy.context.scene.render.fps = 30

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format='GLB',
        export_animations=bool(chosen),
        export_animation_mode='NLA_TRACKS',
        export_force_sampling=False,
        export_nla_strips=True,
        export_yup=True,
        export_materials='EXPORT',
        use_selection=False,
        export_optimize_animation_size=True,
        export_image_format='AUTO',
        export_tangents=True,
    )
    patch_glb_materials(out_path, manifest)
    print('EXPORTED', out_path, os.path.getsize(out_path), flush=True)


try:
    main()
except Exception:
    traceback.print_exc()
    raise
