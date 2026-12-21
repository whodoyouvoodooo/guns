"""Build a per-material PBR manifest for one decompiled model.

For every material referenced by the model's SMDs this resolves the VMT (following
`Patch` includes), decodes the referenced VTFs and bakes glTF-ready PNGs:

  base    - sRGB albedo. Alpha is only kept when the VMT is really transparent
            ($translucent / $additive / $alphatest). In Source the base alpha of
            weapon textures is a tint / envmap / phong mask, NOT opacity, and
            exporting it as alpha is what made the old GLBs see-through.
  normal  - tangent-space normal, green channel flipped (Source = DirectX style,
            glTF = OpenGL style), alpha (envmap mask) dropped.
  orm     - glTF metallicRoughness texture (G = roughness, B = metallic) derived
            from $phongexponenttexture (R = exponent, G = albedo tint / metal mask).

Output JSON: {material_name: {base, normal, orm, alpha_mode, double_sided, unlit, nodraw}}
"""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'python_modules'))
from PIL import Image  # noqa: E402
from vtf2img import Parser  # noqa: E402

CACHE = ROOT / 'texture_cache'
BAKED = CACHE / 'baked_v2'


def material_names(smd_path):
    names = set()
    in_triangles = False
    need_material = False
    vertex_count = 0
    for raw in Path(smd_path).read_text(encoding='utf-8', errors='replace').splitlines():
        line = raw.strip()
        if line == 'triangles':
            in_triangles = True
            need_material = True
            vertex_count = 0
            continue
        if line == 'end':
            in_triangles = False
            continue
        if not in_triangles or not line:
            continue
        if need_material:
            names.add(line.split()[0])
            need_material = False
            vertex_count = 0
        else:
            vertex_count += 1
            if vertex_count == 3:
                need_material = True
    return names


def make_index(zf):
    return {name[len(name.split('/', 1)[0]) + 1:].casefold(): name for name in zf.namelist() if '/' in name}


KV = re.compile(r'"?(\$[A-Za-z0-9_]+)"?\s+("([^"]*)"|\[[^\]]*\]|[^\s"{}]+)')


def parse_kv(text):
    text = re.sub(r'//[^\r\n]*', '', text)
    # Ignore proxy blocks: they hold $vars as values, not material parameters.
    text = re.sub(r'proxies\s*\{(?:[^{}]|\{[^{}]*\})*\}', '', text, flags=re.I)
    params = {}
    for match in KV.finditer(text):
        value = match.group(3) if match.group(3) is not None else match.group(2)
        params[match.group(1).casefold()] = value.strip().strip('"')
    shader = text.strip().split(None, 1)[0].strip('"').casefold() if text.strip() else ''
    return shader, params


class Archives:
    def __init__(self, paths):
        self.archives = [zipfile.ZipFile(p) for p in paths]
        self.indexes = [make_index(zf) for zf in self.archives]

    def has(self, key):
        return any(key.casefold() in idx for idx in self.indexes)

    def read(self, key):
        for zf, idx in zip(self.archives, self.indexes):
            entry = idx.get(key.casefold())
            if entry:
                return zf.read(entry), entry
        return None, None

    def find_suffix(self, suffix):
        suffix = suffix.casefold()
        for idx in self.indexes:
            hit = next((k for k in idx if k.startswith('materials/') and k.endswith(suffix)), None)
            if hit:
                return hit
        return None


def load_vmt(archives, key, depth=0):
    data, _ = archives.read(key)
    if data is None or depth > 4:
        return '', {}
    text = data.decode('utf-8-sig', errors='replace')
    shader, params = parse_kv(text)
    if shader == 'patch':
        inc = re.search(r'include\s+"?([^"\r\n]+?)"?\s*[\r\n]', text, re.I)
        base_shader, base_params = ('', {})
        if inc:
            inc_key = inc.group(1).strip().replace('\\', '/')
            base_shader, base_params = load_vmt(archives, inc_key, depth + 1)
        base_params.update(params)
        return base_shader, base_params
    return shader, params


def flag(params, name):
    try:
        return float(params.get(name, '0')) != 0
    except ValueError:
        return False


def decode_vtf(archives, tex):
    if not tex:
        return None
    key = f"materials/{tex.replace(chr(92), '/').strip('/')}"
    if not key.casefold().endswith('.vtf'):
        key += '.vtf'
    data, entry = archives.read(key)
    if data is None:
        return None
    digest = hashlib.sha1(entry.casefold().encode('utf-8')).hexdigest()
    png_path = CACHE / f'{digest}.png'
    if not png_path.exists():
        vtf_path = CACHE / f'{digest}.vtf'
        if not vtf_path.exists():
            vtf_path.write_bytes(data)
        Parser(str(vtf_path)).get_image().save(png_path)
    return png_path


def bake(src, kind, fn):
    out = BAKED / f'{src.stem}_{kind}.png'
    if not out.exists():
        img = Image.open(src)
        img.load()
        result = fn(img)
        tmp = out.with_suffix('.tmp.png')
        result.save(tmp, optimize=False)
        tmp.replace(out)
    return out


def bake_base(img, keep_alpha, additive):
    rgba = np.asarray(img.convert('RGBA'))
    if additive:
        alpha = rgba[..., :3].max(axis=2)
        return Image.fromarray(np.dstack([rgba[..., :3], alpha]).astype(np.uint8), 'RGBA')
    if keep_alpha:
        return Image.fromarray(rgba, 'RGBA')
    return Image.fromarray(rgba[..., :3].copy(), 'RGB')


def bake_normal(img):
    rgb = np.asarray(img.convert('RGB')).copy()
    rgb[..., 1] = 255 - rgb[..., 1]
    return Image.fromarray(rgb, 'RGB')


def bake_orm(img):
    rgb = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    exponent = 1.0 + rgb[..., 0] * 149.0
    roughness = np.clip(np.sqrt(2.0 / (exponent + 2.0)), 0.18, 0.92)
    metallic = np.clip(rgb[..., 1] * 0.85, 0.0, 1.0)
    out = np.zeros(rgb.shape, np.uint8)
    out[..., 0] = 255
    out[..., 1] = (roughness * 255).round().astype(np.uint8)
    out[..., 2] = (metallic * 255).round().astype(np.uint8)
    return Image.fromarray(out, 'RGB')


def main():
    if len(sys.argv) < 4:
        raise SystemExit('usage: make_material_manifest.py QC OUTPUT_JSON SOURCE_ZIP [SOURCE_ZIP ...]')
    qc_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    archives = Archives(sys.argv[3:])
    qc_text = qc_path.read_text(encoding='utf-8', errors='replace')
    cdmaterials = [m.group(1).replace('\\', '/').strip('/') for m in re.finditer(r'\$cdmaterials\s+["\']?([^"\'\r\n]+)', qc_text, re.I)]
    smds = [p for p in qc_path.parent.glob('*.smd') if p.is_file()]
    names = set().union(*(material_names(p) for p in smds)) if smds else set()
    CACHE.mkdir(parents=True, exist_ok=True)
    BAKED.mkdir(parents=True, exist_ok=True)
    result = {}
    failures = []

    for material in sorted(names):
        vmt_key = None
        for cd in cdmaterials:
            candidate = f'materials/{cd}/{material}.vmt'.replace('//', '/')
            if archives.has(candidate):
                vmt_key = candidate
                break
        if not vmt_key:
            vmt_key = archives.find_suffix(f'/{material}.vmt')
        if not vmt_key:
            failures.append(f'{material}: no vmt')
            continue
        shader, params = load_vmt(archives, vmt_key)
        translucent = flag(params, '$translucent')
        additive = flag(params, '$additive')
        alphatest = flag(params, '$alphatest')
        entry = {
            'vmt': vmt_key,
            'shader': shader,
            'alpha_mode': 'BLEND' if (translucent or additive) else ('MASK' if alphatest else 'OPAQUE'),
            'double_sided': flag(params, '$nocull'),
            'unlit': shader == 'unlitgeneric',
            'nodraw': flag(params, '$nodraw'),
            'base': None, 'normal': None, 'orm': None,
        }
        try:
            base_png = decode_vtf(archives, params.get('$basetexture'))
            if base_png:
                entry['base'] = str(bake(base_png, f"base_{entry['alpha_mode'].lower()}{'_add' if additive else ''}",
                                         lambda im: bake_base(im, entry['alpha_mode'] != 'OPAQUE', additive)).resolve())
            else:
                failures.append(f"{material}: missing basetexture {params.get('$basetexture')}")
            normal_png = decode_vtf(archives, params.get('$bumpmap'))
            if normal_png:
                entry['normal'] = str(bake(normal_png, 'normal_gl', bake_normal).resolve())
            exp_png = decode_vtf(archives, params.get('$phongexponenttexture') or params.get('$phongexptexture'))
            if exp_png:
                entry['orm'] = str(bake(exp_png, 'mr', bake_orm).resolve())
        except Exception as exc:  # keep going; one bad VTF should not kill the model
            failures.append(f'{material}: {type(exc).__name__}: {exc}')
        result[material] = entry

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2), encoding='utf-8')
    textured = sum(1 for e in result.values() if e['base'])
    print('MATERIALS', len(names), 'TEXTURES', textured, 'NORMALS', sum(1 for e in result.values() if e['normal']),
          'ORM', sum(1 for e in result.values() if e['orm']), 'UNRESOLVED', len(failures))
    for failure in failures[:30]:
        print('UNRESOLVED', failure)


if __name__ == '__main__':
    main()
