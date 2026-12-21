# MW2 weapon attachments (GLB)

250 weapon attachments exported as individual, game-ready GLB files with GPU-compressed KTX2 textures. They come from a Blender asset library of MW2 attachments (Greyhound exports), one GLB per asset.

![contact sheet](previews/contact-sheet.png)

| Folder | Count | Contents |
|---|---|---|
| [`optics/`](optics/) | 52 | red dots, holos, hybrids, scopes, thermals |
| [`muzzles/`](muzzles/) | 95 | compensators, flash hiders, suppressors, shotgun chokes |
| [`magazines/`](magazines/) | 40 | extended mags and drum mags |
| [`lasers_lights/`](lasers_lights/) | 30 | lasers, laser mounts, flashlights |
| [`underbarrel/`](underbarrel/) | 24 | angled and vertical grips, bipods |
| [`melee/`](melee/) | 9 | muzzle-mounted melee/striking brakes |

Open a file and choose **Download raw**. The [`manifest.csv`](manifest.csv) lists every file with its source asset name, mesh and material counts.

## What's in each GLB

- **The attachment's meshes plus its small rig:** for example `tag_mag_attach` and the `j_ammo_*` bullet joints on magazines. The tag bones are the attachment points used to mount the part on a weapon. There are no animations; the source library has none.
- **PBR materials** rebuilt from the Greyhound/CoD layout:
  - base color = albedo
  - metallic = the color texture's alpha (metal mask)
  - roughness = 1 − gloss
  - normal maps converted from DirectX to OpenGL orientation. The orientation was detected per texture with a curl test on the normal field; every map in this library was DirectX-style.
- **Lenses:** optic glass, which is pure transmission in the source, is exported as a dark semi-transparent `BLEND` lens so it works in any engine. Everything else is `OPAQUE`.
- **Textures** are KTX2 / Basis UASTC (`KHR_texture_basisu`, Zstandard, with mipmaps). They stay compressed on the GPU, using roughly 4× less VRAM than PNG/JPEG/WebP.
- **Units** are left as in the source library; they aren't rescaled to meters.

### Loading

The textures need a loader with `KHR_texture_basisu` support. In three.js that's `GLTFLoader` plus `KTX2Loader`; Babylon.js, Godot 4, and Unity or Unreal with glTF plugins also work. Roblox and many DCC importers don't read KTX2.

## Verification

[`ktx2_verification.txt`](ktx2_verification.txt) compares every KTX2 file against its pre-compression export. Hierarchy, skins, vertex and index data are byte-identical, transforms match within 1e-4, and every image is KTX2. All files were also load-tested in three.js with every texture transcoded on the GPU.

## Tools

The pipeline is [`../tools/export_attachments.py`](../tools/export_attachments.py) (Blender exporter and material baker), then [`../tools/ktx2_pack.mjs`](../tools/ktx2_pack.mjs) and [`../tools/verify_pack.mjs`](../tools/verify_pack.mjs).

Unofficial fan conversion. Call of Duty assets belong to their respective rights holders; no license is granted.
