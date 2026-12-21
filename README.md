# ARC9 COD2019 GLB conversions

Game-ready GLB conversions of the weapon and equipment models from the [ARC9 COD2019 pack](https://github.com/Seulyy/ARC9-COD2019), with GPU-compressed textures.

![contact sheet](previews/contact-sheet.png)

## Models

All 179 GLB files are in [`models/`](models/). Open one and choose **Download raw**.

- `c_*`: first-person viewmodels, with the full rig and animation clips (idle, fire, reload, draw, holster, inspect, melee, jam/unjam, mode switches, underbarrel actions)
- `w_*`: world models
- 179 GLBs, 1,663 animation clips. See the per-model [conversion manifest](conversion_manifest.csv).

## Attachments

[`attachments/`](attachments/) holds 250 MW2 weapon attachments as separate GLBs (optics, muzzles, magazines, lasers/lights, underbarrel, melee), built with the same PBR and KTX2 pipeline. See its [README](attachments/README.md).

## Materials and textures

- **PBR materials:** opaque base color, OpenGL-style normal maps, and metallic/roughness maps derived from the Source phong exponent maps. Only materials that are really transparent in their Source VMT (`$translucent`, `$additive`, `$alphatest`) use `BLEND` or `MASK`. Everything else is `OPAQUE`.
- **KTX2 / Basis UASTC textures** (`KHR_texture_basisu`, Zstandard supercompressed, with mipmaps). They stay compressed on the GPU (BC7 on desktop, ASTC on mobile). That's roughly **4× less VRAM** than PNG/JPEG/WebP textures, with near-lossless quality and no CPU image decode at load.

### Loading

KTX2 textures need an engine or loader that supports `KHR_texture_basisu`. Examples:

- three.js: `GLTFLoader` with `setKTX2Loader(new KTX2Loader().setTranscoderPath(...).detectSupport(renderer))`
- Babylon.js: supported out of the box
- Godot 4, and Unity or Unreal with glTFast or glTFRuntime

Viewers that don't support the extension won't load these files. Roblox re-encodes textures on import and doesn't read KTX2.

## Verification

- [`ktx2_verification.txt`](ktx2_verification.txt) compares each KTX2 GLB against the pre-compression export. Node hierarchy, skins (joints and inverse bind matrices), vertex and index data, and every animation channel's keyframe data are byte-identical. Transforms match to within 1e-4 (float noise). Every image is KTX2. Result: 179/179, 0 problems.
- The M4A1 viewmodel (`main_c_rif_m4.glb`, 247 bones, 36 clips) was played side by side against the original in three.js using [`tools/anim.html`](tools/anim.html). Idle and reload animate the same frame for frame.
- All 179 files were load-tested in three.js with every texture transcoded on the GPU.

Some Source models use separate parts and game-side attachment logic. Those parts can sit offset in a standalone viewer, because the game's runtime logic isn't included. An example is the spare reload magazine parked away from the gun in viewmodels.

## Pipeline

The scripts are in [`tools/`](tools/):

1. Crowbar decompiles the MDL files to QC/SMD.
2. `make_material_manifest.py` resolves VMTs (including `Patch` includes), decodes VTFs, and bakes the base, normal and metallic/roughness textures.
3. `convert_model.py`, running in Blender 4.5 with Blender Source Tools, imports the model and its animation clips, builds the PBR materials, and exports GLB. `rebuild_all.py` and `build_glb_pack.py` drive it for the whole pack.
4. `ktx2_pack.mjs` (glTF-Transform + ktx2-encoder) re-encodes the textures to UASTC.
5. `verify_pack.mjs` runs the structural comparison.

## Attribution

Source: [Seulyy/ARC9-COD2019](https://github.com/Seulyy/ARC9-COD2019) and its shared weapon assets.

The upstream repository has no `LICENSE` file. This repository doesn't grant a license to the underlying Call of Duty assets. Call of Duty and related names and content belong to their respective rights holders. This is an unofficial fan conversion.
