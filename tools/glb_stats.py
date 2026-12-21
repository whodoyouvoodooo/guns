"""Collect per-GLB stats (size, triangles, vertices, bones, clips, textures) into JSON.

usage: python glb_stats.py ROOT_DIR OUT_JSON
"""
import json
import os
import struct
import sys

COMPONENTS = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


def read_json(path):
    with open(path, 'rb') as f:
        head = f.read(20)
        length = struct.unpack_from('<I', head, 12)[0]
        doc = json.loads(f.read(length))
        f.read(8)
        return doc, f.tell()


def ktx2_size(path, doc, bin_start, image):
    bv = doc['bufferViews'][image['bufferView']]
    with open(path, 'rb') as f:
        f.seek(bin_start + bv.get('byteOffset', 0) + 20)
        return struct.unpack('<II', f.read(8))


def stats(path):
    doc, bin_start = read_json(path)
    tris = verts = 0
    for mesh in doc.get('meshes', []):
        for p in mesh['primitives']:
            verts += doc['accessors'][p['attributes']['POSITION']]['count']
            if 'indices' in p:
                tris += doc['accessors'][p['indices']]['count'] // 3
    joints = max((len(s['joints']) for s in doc.get('skins', [])), default=0)
    res = 0
    for img in doc.get('images', []):
        if img.get('mimeType') == 'image/ktx2':
            res = max(res, *ktx2_size(path, doc, bin_start, img))
    names = {n.get('name', '') for n in doc.get('nodes', [])}
    return {
        'bytes': os.path.getsize(path), 'triangles': tris, 'vertices': verts, 'bones': joints,
        'meshes': len(doc.get('meshes', [])), 'materials': len(doc.get('materials', [])),
        'textures': len(doc.get('images', [])), 'max_tex': res,
        'lenses': sum(1 for m in doc.get('materials', []) if m.get('alphaMode') == 'BLEND'),
        'clips': [a.get('name', '') for a in doc.get('animations', [])],
        'tags': sorted(n for n in names if n.startswith('tag_')),
    }


root, out = sys.argv[1], sys.argv[2]
result = {}
for dirpath, _, files in os.walk(root):
    for f in sorted(files):
        if f.endswith('.glb'):
            p = os.path.join(dirpath, f)
            result[os.path.relpath(p, root).replace('\\', '/')] = stats(p)
json.dump(result, open(out, 'w', encoding='utf-8'), indent=1)
print('STATS', len(result))
