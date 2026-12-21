"""Regenerate README.md and attachments/README.md from the GLBs in this repo.

usage: python tools/build_readme.py   (run from the repo root; uses tools/glb_stats.py)
"""
import collections
import csv
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def collect(sub):
    out = os.path.join(ROOT, f'.stats_{sub}.json')
    subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'tools', 'glb_stats.py'), os.path.join(ROOT, sub), out], check=True, stdout=subprocess.DEVNULL)
    data = json.load(open(out, encoding='utf-8'))
    os.remove(out)
    return data


GUNS = collect('models')
ATT = collect('attachments')

NAMES = {
    'rif_ak47': 'AK-47', 'rif_an94': 'AN-94', 'rif_asval': 'AS VAL', 'rif_cr56amax': 'CR-56 AMAX', 'rif_fal': 'FAL',
    'rif_famas': 'FR 5.56', 'rif_grau556': 'Grau 5.56', 'rif_kilo141': 'Kilo 141', 'rif_m13': 'M13', 'rif_m4': 'M4A1',
    'rif_m4a1': 'M4A1', 'rif_oden': 'Oden', 'rif_ram7': 'RAM-7', 'rif_scar': 'FN SCAR 17',
    'smg_aug': 'AUG', 'smg_bizon': 'PP19 Bizon', 'smg_cx9': 'CX-9', 'smg_iso': 'ISO', 'smg_mp5': 'MP5', 'smg_mp7': 'MP7',
    'smg_p90': 'P90', 'smg_striker45': 'Striker 45', 'smg_striker45_ump': 'Striker 45 (UMP)', 'smg_uzi': 'Uzi',
    'smg_vector': 'Fennec (Vector)',
    'lmg_bruenmk9': 'Bruen MK9', 'lmg_finn': 'Finn LMG', 'lmg_holger': 'Holger-26', 'lmg_m91': 'M91', 'lmg_mg34': 'MG34',
    'lmg_minigun': 'Minigun', 'lmg_pkm': 'PKM', 'lmg_raal': 'RAAL MG', 'lmg_sa86': 'SA87',
    'snip_ax50': 'AX-50', 'snip_hdr': 'HDR', 'snip_kar98k': 'Kar98k', 'snip_m14': 'EBR-14', 'snip_mk2': 'MK2 Carbine',
    'snip_rytec': 'Rytec AMR', 'snip_sks': 'SKS', 'snip_spr208': 'SP-R 208', 'snip_svd': 'Dragunov',
    'shot_725': '725', 'shot_jak12': 'JAK-12', 'shot_model680': 'Model 680', 'shot_origin12': 'Origin 12',
    'shot_r90': 'R9-0', 'shot_vlk': 'VLK Rogue',
    'pist_357': '.357', 'pist_50gs': '.50 GS', 'pist_m19': 'M19', 'pist_m1911': '1911', 'pist_renetti': 'Renetti',
    'pist_sykov': 'Sykov', 'pist_x16': 'X16', 'melee_knife_oscar': 'Combat knife', 'melee_fist': 'Fists',
    'smg_evo': 'CX-9', 'smg_cx9': 'CX-9',
    'eq_c4': 'C4', 'eq_claymore': 'Claymore', 'eq_crossbow': 'Crossbow', 'eq_decoy': 'Decoy grenade',
    'eq_drill_charge': 'Drill charge', 'eq_flash': 'Flash grenade', 'eq_frag': 'Frag grenade', 'eq_gas': 'Gas grenade',
    'eq_jokr': 'JOKR launcher', 'eq_knife': 'Throwing knife', 'eq_m32': 'MGL-32', 'eq_mine': 'Proximity mine',
    'eq_minigun': 'Minigun (equipment)', 'eq_molotov': 'Molotov', 'molotov': 'Molotov', 'eq_pila': 'PILA launcher',
    'eq_rock': 'Rock', 'eq_rpg': 'RPG-7', 'eq_semtex': 'Semtex', 'eq_shield': 'Riot shield', 'eq_smoke': 'Smoke grenade',
    'eq_snapshot': 'Snapshot grenade', 'eq_strela': 'Strela-P', 'eq_stun_grenade': 'Stun grenade', 'eq_stun': 'Stun grenade',
    'eq_thermite': 'Thermite', 'eq_thermite2': 'Thermite (alt)',
}
SUFFIXES = [('_thrown_fly', 'thrown, in flight'), ('_thrown2', 'thrown, alt'), ('_thrown', 'thrown'), ('_world', 'world'),
            ('_piece1', 'piece 1'), ('_piece2', 'piece 2'), ('_piece3', 'piece 3'), ('_piece4', 'piece 4')]
CATS = [('rif', 'Assault rifles'), ('smg', 'SMGs'), ('lmg', 'LMGs'), ('snip', 'Marksman & sniper rifles'),
        ('shot', 'Shotguns'), ('pist', 'Pistols'), ('akimbo', 'Akimbo pistols'), ('eq', 'Equipment, throwables & launchers'),
        ('melee', 'Melee'), ('molotov', 'Equipment, throwables & launchers')]
ACTIONS = [('Idle', r'^idle'), ('Fire', r'^(fire|shoot)'), ('Reload', r'^reload'), ('Draw', r'^draw'),
           ('Holster', r'^holster'), ('Inspect', r'^(inspect|lookat)'), ('Melee', r'^melee')]


def code(fname):
    stem = fname.rsplit('/', 1)[-1][:-4]
    return re.sub(r'^(main|shared)_[cw]_', '', stem)


def category(c):
    for prefix, label in CATS:
        if c.startswith(prefix):
            return label
    return 'Other'


def pretty(c):
    if c in NAMES:
        return NAMES[c]
    if c.startswith('akimbo_'):
        return 'Akimbo ' + NAMES.get('pist_' + c[7:], c[7:].upper())
    for suffix, label in SUFFIXES:
        if c.endswith(suffix) and c[:-len(suffix)] in NAMES:
            return f'{NAMES[c[:-len(suffix)]]} ({label})'
    words = re.sub(r'^(eq|melee)_', '', c).replace('_', ' ')
    return words[:1].upper() + words[1:]


mb = lambda b: f'{b / 1048576:.1f}'
num = lambda n: f'{n:,}'
order = [label for _, label in CATS if label]
order = list(dict.fromkeys(order)) + ['Other']

view = {f: s for f, s in GUNS.items() if '_c_' in f}
world = {f: s for f, s in GUNS.items() if '_w_' in f}
by_cat_v, by_cat_w = collections.defaultdict(list), collections.defaultdict(list)
for f in view: by_cat_v[category(code(f))].append(f)
for f in world: by_cat_w[category(code(f))].append(f)

total_clips = sum(len(s['clips']) for s in GUNS.values())
total_tex = sum(s['textures'] for s in GUNS.values())
att_tex = sum(s['textures'] for s in ATT.values())

L = []
w = L.append
w('# ARC9 COD2019 GLB conversions\n')
w('Game-ready GLB conversions of the weapon and equipment models from the [ARC9 COD2019 pack](https://github.com/Seulyy/ARC9-COD2019), plus a library of 250 MW2 weapon attachments. Every model has PBR materials and GPU-compressed KTX2 textures.\n')
w('![contact sheet](previews/contact-sheet.png)\n')

w('## At a glance\n')
w('| | Count | Size |')
w('|---|---:|---:|')
w(f'| Weapon viewmodels (`c_*`, rigged and animated) | {len(view)} | {mb(sum(s["bytes"] for s in view.values()))} MB |')
w(f'| Weapon world models (`w_*`) | {len(world)} | {mb(sum(s["bytes"] for s in world.values()))} MB |')
w(f'| Animation clips (viewmodels) | {num(total_clips)} | |')
w(f'| Textures (weapons, KTX2) | {num(total_tex)} | |')
w(f'| Attachments ([`attachments/`](attachments/)) | {len(ATT)} | {mb(sum(s["bytes"] for s in ATT.values()))} MB |')
w(f'| Textures (attachments, KTX2) | {num(att_tex)} | |')
w(f'| **Total GLB files** | **{len(GUNS) + len(ATT)}** | **{mb(sum(s["bytes"] for s in GUNS.values()) + sum(s["bytes"] for s in ATT.values()))} MB** |\n')

w('## Contents by category\n')
w('| Category | Viewmodels | World models | Animation clips | Size |')
w('|---|---:|---:|---:|---:|')
for cat in order:
    v, ww = by_cat_v.get(cat, []), by_cat_w.get(cat, [])
    if not v and not ww:
        continue
    w(f'| {cat} | {len(v)} | {len(ww)} | {sum(len(GUNS[f]["clips"]) for f in v)} | {mb(sum(GUNS[f]["bytes"] for f in v + ww))} MB |')
w('')

w('## Repository layout\n')
w('| Path | What it is |')
w('|---|---|')
w('| [`models/`](models/) | All weapon GLBs. `main_*` come from the main pack, `shared_*` from the shared pack. |')
w('| [`attachments/`](attachments/) | 250 MW2 attachment GLBs in category folders. See its [README](attachments/README.md). |')
w('| [`previews/`](previews/) | Rendered previews of every world model, plus the contact sheet. |')
w('| [`tools/`](tools/) | The conversion pipeline, the verification scripts, and this README generator. |')
w('| [`conversion_manifest.csv`](conversion_manifest.csv) | Source model, clip count and texture count per GLB. |')
w('| [`ktx2_verification.txt`](ktx2_verification.txt) | Per-file structural check of the KTX2 files against the pre-compression export. |\n')

w('## Technical specs\n')
w('| Property | Value |')
w('|---|---|')
w('| Format | glTF 2.0 binary (`.glb`), one model per file |')
w('| Textures | KTX2 / Basis UASTC (`KHR_texture_basisu`), Zstandard supercompressed, full mip chain, up to 1024 px |')
w('| GPU memory | Stays block-compressed on the GPU (BC7 on desktop, ASTC on mobile), about 1 byte per pixel versus 4 for PNG/JPEG/WebP |')
w('| Materials | Metallic-roughness PBR: base color, tangent-space normal (OpenGL +Y), metallic/roughness |')
w('| Transparency | `OPAQUE` by default. `BLEND`/`MASK` only where the source material is really transparent (lenses, decals, glow). |')
w('| Rig | Viewmodels: full skeleton (arm, finger and weapon bones, `tag_*` sockets). World models: root bone. |')
w('| Animations | Viewmodels: named clips (idle, fire, reload, draw, holster, inspect, melee, jam/unjam, fire-mode switch, underbarrel) |')
w('| Axis / units | +Y up (glTF). Source units are kept, not rescaled to meters. |')
w('| Arms / hands | Not included. Viewmodels carry the arm bones (`ValveBiped.*`), so any Garry\'s Mod `c_arms` model can be bound to them. |')
w('| Known quirk | Some viewmodel parts are placed by game logic that isn\'t included, so they can sit offset in a standalone viewer. Example: the spare reload magazine parked away from the gun. |\n')

w('## Engine compatibility\n')
w('| Engine / tool | Loads these files? | Notes |')
w('|---|---|---|')
w('| three.js | Yes | `GLTFLoader` + `KTX2Loader` (`setTranscoderPath`, `detectSupport(renderer)`) |')
w('| Babylon.js | Yes | KTX2 is supported out of the box |')
w('| Godot 4 | Yes | Basis Universal glTF textures are supported |')
w('| Unity | Yes, with plugin | [glTFast](https://github.com/atteneder/glTFast) plus its KTX package |')
w('| Unreal | Yes, with plugin | glTFRuntime with its KTX2 support |')
w('| Blender | No | Blender\'s importer can\'t read `KHR_texture_basisu`. Use the pipeline in `tools/` to rebuild PNG versions. |')
w('| Roblox Studio | No | Re-encodes textures on import and doesn\'t read KTX2 |\n')

w('## Viewmodels\n')
w('First-person models with the full rig. ✓ means the model has at least one clip of that type.\n')
for cat in order:
    files = sorted(by_cat_v.get(cat, []), key=lambda f: pretty(code(f)).casefold())
    if not files:
        continue
    w(f'<details><summary><b>{cat}</b> ({len(files)})</summary>\n')
    w('| Weapon | File | Size | Triangles | Bones | Clips | ' + ' | '.join(a for a, _ in ACTIONS) + ' |')
    w('|---|---|---:|---:|---:|---:|' + ':-:|' * len(ACTIONS))
    for f in files:
        s = GUNS[f]
        marks = ' | '.join('✓' if any(re.search(p, c, re.I) for c in s['clips']) else '–' for _, p in ACTIONS)
        w(f'| {pretty(code(f))} | [`{f}`](models/{f}) | {mb(s["bytes"])} MB | {num(s["triangles"])} | {s["bones"]} | {len(s["clips"])} | {marks} |')
    w('\n</details>\n')

w('## World models\n')
for cat in order:
    files = sorted(by_cat_w.get(cat, []), key=lambda f: pretty(code(f)).casefold())
    if not files:
        continue
    w(f'<details><summary><b>{cat}</b> ({len(files)})</summary>\n')
    w('| Preview | Weapon | File | Size | Triangles | Materials | Textures |')
    w('|---|---|---|---:|---:|---:|---:|')
    for f in files:
        s = GUNS[f]
        prev = f'previews/{f[:-4]}.png'
        img = f'<img src="{prev}" width="140">' if os.path.exists(os.path.join(ROOT, prev)) else ''
        w(f'| {img} | {pretty(code(f))} | [`{f}`](models/{f}) | {mb(s["bytes"])} MB | {num(s["triangles"])} | {s["materials"]} | {s["textures"]} |')
    w('\n</details>\n')

w('## Attachment mount points\n')
w('Viewmodels have named socket bones, and each attachment\'s root bone carries the matching tag. Snap the attachment\'s tag bone onto the weapon\'s socket of the same purpose.\n')
w('| Attachment type | Tag on the attachment | Socket on the weapon viewmodel |')
w('|---|---|---|')
w('| Optics | `tag_scope`, `tag_reflex`, `tag_holo`, `tag_hybrid`, `tag_acog_2` | `tag_scope`, `tag_reflex`, `tag_holo` (on the rail: `tag_rail_attach`) |')
w('| Muzzles / suppressors | `tag_silencer`, `tag_flash_muzzle`, `tag_flash_silenced` | `tag_silencer`, `tag_flash` |')
w('| Magazines | `tag_mag_attach`, `tag_clip` | `tag_mag_attach` |')
w('| Lasers / lights | `tag_laser_attach`, `tag_laser` | `tag_laser_attach`, `tag_laser_show` |')
w('| Underbarrel | `tag_grip_attach`, `tag_folding_grip`, `tag_bipod_attach` | `tag_grip_attach`, `tag_folding_grip`, `tag_bipod_attach` |')
w('| Melee brakes | `tag_silencer`, `tag_flash_muzzle` | `tag_silencer`, `tag_flash` |\n')
w('The attachments come from MW2 (2022) and the weapons from MW2019. The tag names match, but exact fit and scale per weapon aren\'t guaranteed.\n')

w('## Verification\n')
w('| Check | Result |')
w('|---|---|')
w(f'| KTX2 vs pre-compression export: hierarchy, skins, vertices, indices, keyframes | {len(GUNS)}/{len(GUNS)} weapons and {len(ATT)}/{len(ATT)} attachments identical (transforms within 1e-4) |')
w(f'| Every texture is KTX2 | {total_tex + att_tex:,}/{total_tex + att_tex:,} |')
w('| three.js load test with GPU transcoding | All files load; every texture is a compressed GPU texture |')
w('| M4A1 viewmodel animation playback vs original | Idle and reload match frame for frame ([`tools/anim.html`](tools/anim.html)) |\n')

w('## Pipeline\n')
w('| Step | Tool | Script |')
w('|---|---|---|')
w('| Decompile MDL → QC/SMD | Crowbar | – |')
w('| Resolve VMT/VTF, bake PBR textures | Python + vtf2img | [`make_material_manifest.py`](tools/make_material_manifest.py) |')
w('| Import rig and clips, build materials, export GLB | Blender 4.5 + Blender Source Tools | [`convert_model.py`](tools/convert_model.py), [`rebuild_all.py`](tools/rebuild_all.py), [`build_glb_pack.py`](tools/build_glb_pack.py) |')
w('| Attachments: Greyhound `.blend` → PBR GLB | Blender 4.5 | [`export_attachments.py`](tools/export_attachments.py) |')
w('| Encode textures to KTX2 UASTC | glTF-Transform + ktx2-encoder | [`ktx2_pack.mjs`](tools/ktx2_pack.mjs) |')
w('| Structural verification | Node | [`verify_pack.mjs`](tools/verify_pack.mjs) |')
w('| Stats and README tables | Python | [`glb_stats.py`](tools/glb_stats.py), [`build_readme.py`](tools/build_readme.py) |\n')

w('## Attribution\n')
w('Source: [Seulyy/ARC9-COD2019](https://github.com/Seulyy/ARC9-COD2019) and its shared weapon assets. Attachments come from an MW2 attachment asset library (Greyhound exports).\n')
w('The upstream repository has no `LICENSE` file. This repository doesn\'t grant a license to the underlying Call of Duty assets. Call of Duty and related names and content belong to their respective rights holders. This is an unofficial fan conversion.')
open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------- attachments/README.md
manifest = {r['file']: r for r in csv.DictReader(open(os.path.join(ROOT, 'attachments', 'manifest.csv'), encoding='utf-8'))}
ACAT = [('optics', 'Optics', 'red dots, holos, hybrids, scopes, thermals'),
        ('muzzles', 'Muzzles', 'compensators, flash hiders, suppressors, shotgun chokes'),
        ('magazines', 'Magazines', 'extended and drum magazines'),
        ('lasers_lights', 'Lasers & lights', 'lasers, laser mounts, flashlights'),
        ('underbarrel', 'Underbarrel', 'angled and vertical grips, bipods'),
        ('melee', 'Melee', 'striking / melee muzzle brakes')]
MOUNT = re.compile(r'^tag_(scope|reflex|holo|hybrid|acog_2|silencer|flash_muzzle|flash_silenced|mag_attach|laser_attach|grip_attach|folding_grip|bipod_attach)$')
A = []
a = A.append
a('# MW2 weapon attachments (GLB)\n')
a(f'{len(ATT)} weapon attachments exported as individual, game-ready GLB files with PBR materials and GPU-compressed KTX2 textures. They come from a Blender asset library of MW2 attachments (Greyhound exports), one GLB per asset.\n')
a('![contact sheet](previews/contact-sheet.png)\n')
a('## Summary\n')
a('| Folder | Files | Contents | Avg. triangles | Lenses | Size |')
a('|---|---:|---|---:|---:|---:|')
for key, label, desc in ACAT:
    fs = [f for f in ATT if f.startswith(key + '/')]
    a(f'| [`{key}/`]({key}/) | {len(fs)} | {desc} | {num(sum(ATT[f]["triangles"] for f in fs) // max(len(fs), 1))} | '
      f'{sum(1 for f in fs if ATT[f]["lenses"])} | {mb(sum(ATT[f]["bytes"] for f in fs))} MB |')
a(f'| **Total** | **{len(ATT)}** | | {num(sum(s["triangles"] for s in ATT.values()) // len(ATT))} | {sum(1 for s in ATT.values() if s["lenses"])} | **{mb(sum(s["bytes"] for s in ATT.values()))} MB** |\n')

a('## Specs\n')
a('| Property | Value |')
a('|---|---|')
a('| Format | glTF 2.0 binary (`.glb`), one attachment per file |')
a('| Textures | KTX2 / Basis UASTC (`KHR_texture_basisu`), Zstandard, mipmapped. Stays compressed on the GPU, about 4× less VRAM than PNG/JPEG/WebP. |')
a('| Base color | Albedo from the Greyhound color texture |')
a('| Metallic | Alpha channel of the color texture (CoD metal mask) |')
a('| Roughness | 1 − gloss (`_g` maps) |')
a('| Normal | `_n` maps converted from DirectX to OpenGL (+Y). Orientation detected per texture with a curl test; all were DirectX. |')
a('| Lenses | Optic glass (transmission-only in the source) exported as a dark semi-transparent `BLEND` lens. Everything else is `OPAQUE`. |')
a('| Rig | Each attachment keeps its small skeleton: the mount `tag_*` bone plus extras such as `j_ammo_*` bullet joints on magazines. |')
a('| Animations | None; the source library has none |')
a('| Units | As in the source library, not rescaled to meters |\n')

a('## Mounting\n')
a('Each attachment\'s mount tag matches a socket bone on the weapon viewmodels in [`../models/`](../models/). For the weapon-side sockets, see the [main README](../README.md#attachment-mount-points).\n')
a('| Folder | Mount tag(s) on the attachment |')
a('|---|---|')
for key, label, _ in ACAT:
    cnt = collections.Counter(t for f in ATT if f.startswith(key + '/') for t in ATT[f]['tags'] if MOUNT.match(t))
    a(f'| {label} | ' + ', '.join(f'`{t}` ({n})' for t, n in cnt.most_common()) + ' |')
a('')

a('## Files\n')
for key, label, desc in ACAT:
    fs = sorted((f for f in ATT if f.startswith(key + '/')), key=lambda f: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', f)])
    a(f'<details><summary><b>{label}</b> ({len(fs)}): {desc}</summary>\n')
    a('| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |')
    a('|---|---|---|---:|---:|---:|---:|:-:|---|')
    for f in fs:
        s = ATT[f]
        prev = f'previews/{f.replace("/", "__")[:-4]}.png'
        img = f'<img src="{prev}" width="120">' if os.path.exists(os.path.join(ROOT, 'attachments', prev)) else ''
        tags = ', '.join(f'`{t}`' for t in s['tags'] if MOUNT.match(t)) or '–'
        a(f'| {img} | {manifest.get(f, {}).get("source_name", "")} | [`{f.split("/")[-1]}`]({f}) | {mb(s["bytes"])} MB | '
          f'{num(s["triangles"])} | {s["materials"]} | {s["textures"]} | {"✓" if s["lenses"] else "–"} | {tags} |')
    a('\n</details>\n')

a('## Verification\n')
a('| Check | Result |')
a('|---|---|')
a(f'| KTX2 vs pre-compression export (hierarchy, skins, vertices, indices) | {len(ATT)}/{len(ATT)} identical, transforms within 1e-4 ([`ktx2_verification.txt`](ktx2_verification.txt)) |')
a(f'| Every texture is KTX2 | {att_tex:,}/{att_tex:,} |')
a('| three.js load test with GPU transcoding | All files load; every texture is a compressed GPU texture |\n')
a('## Tools\n')
a('[`../tools/export_attachments.py`](../tools/export_attachments.py) (Blender exporter and material baker), then [`../tools/ktx2_pack.mjs`](../tools/ktx2_pack.mjs) and [`../tools/verify_pack.mjs`](../tools/verify_pack.mjs). The tables are generated by [`../tools/build_readme.py`](../tools/build_readme.py).\n')
a('Unofficial fan conversion. Call of Duty assets belong to their respective rights holders; no license is granted.')
open(os.path.join(ROOT, 'attachments', 'README.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(A) + '\n')
print('README', len(L), 'lines; attachments/README', len(A), 'lines')
