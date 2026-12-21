# ARC9 COD2019 GLB conversions

Game-ready GLB conversions of the weapon and equipment models from the [ARC9 COD2019 pack](https://github.com/Seulyy/ARC9-COD2019), plus a library of 250 MW2 weapon attachments. Every model has PBR materials and GPU-compressed KTX2 textures.

![contact sheet](previews/contact-sheet.png)

## At a glance

| | Count | Size |
|---|---:|---:|
| Weapon viewmodels (`c_*`, rigged and animated) | 88 | 1286.8 MB |
| Weapon world models (`w_*`) | 91 | 758.7 MB |
| Animation clips (viewmodels) | 1,663 | |
| Textures (weapons, KTX2) | 2,690 | |
| Attachments ([`attachments/`](attachments/)) | 250 | 815.1 MB |
| Textures (attachments, KTX2) | 1,008 | |
| **Total GLB files** | **429** | **2860.6 MB** |

## Contents by category

| Category | Viewmodels | World models | Animation clips | Size |
|---|---:|---:|---:|---:|
| Assault rifles | 13 | 13 | 441 | 445.0 MB |
| SMGs | 11 | 10 | 246 | 298.8 MB |
| LMGs | 8 | 9 | 162 | 332.7 MB |
| Marksman & sniper rifles | 9 | 9 | 180 | 252.5 MB |
| Shotguns | 6 | 6 | 115 | 176.4 MB |
| Pistols | 7 | 7 | 161 | 144.8 MB |
| Akimbo pistols | 7 | 0 | 97 | 91.0 MB |
| Equipment, throwables & launchers | 25 | 36 | 239 | 298.5 MB |
| Melee | 2 | 1 | 21 | 5.9 MB |

## Repository layout

| Path | What it is |
|---|---|
| [`models/`](models/) | All weapon GLBs. `main_*` come from the main pack, `shared_*` from the shared pack. |
| [`attachments/`](attachments/) | 250 MW2 attachment GLBs in category folders. See its [README](attachments/README.md). |
| [`previews/`](previews/) | Rendered previews of every world model, plus the contact sheet. |
| [`tools/`](tools/) | The conversion pipeline, the verification scripts, and this README generator. |
| [`conversion_manifest.csv`](conversion_manifest.csv) | Source model, clip count and texture count per GLB. |
| [`ktx2_verification.txt`](ktx2_verification.txt) | Per-file structural check of the KTX2 files against the pre-compression export. |

## Technical specs

| Property | Value |
|---|---|
| Format | glTF 2.0 binary (`.glb`), one model per file |
| Textures | KTX2 / Basis UASTC (`KHR_texture_basisu`), Zstandard supercompressed, full mip chain, up to 1024 px |
| GPU memory | Stays block-compressed on the GPU (BC7 on desktop, ASTC on mobile), about 1 byte per pixel versus 4 for PNG/JPEG/WebP |
| Materials | Metallic-roughness PBR: base color, tangent-space normal (OpenGL +Y), metallic/roughness |
| Transparency | `OPAQUE` by default. `BLEND`/`MASK` only where the source material is really transparent (lenses, decals, glow). |
| Rig | Viewmodels: full skeleton (arm, finger and weapon bones, `tag_*` sockets). World models: root bone. |
| Animations | Viewmodels: named clips (idle, fire, reload, draw, holster, inspect, melee, jam/unjam, fire-mode switch, underbarrel) |
| Axis / units | +Y up (glTF). Source units are kept, not rescaled to meters. |
| Arms / hands | Not included. Viewmodels carry the arm bones (`ValveBiped.*`), so any Garry's Mod `c_arms` model can be bound to them. |
| Known quirk | Some viewmodel parts are placed by game logic that isn't included, so they can sit offset in a standalone viewer. Example: the spare reload magazine parked away from the gun. |

## Engine compatibility

| Engine / tool | Loads these files? | Notes |
|---|---|---|
| three.js | Yes | `GLTFLoader` + `KTX2Loader` (`setTranscoderPath`, `detectSupport(renderer)`) |
| Babylon.js | Yes | KTX2 is supported out of the box |
| Godot 4 | Yes | Basis Universal glTF textures are supported |
| Unity | Yes, with plugin | [glTFast](https://github.com/atteneder/glTFast) plus its KTX package |
| Unreal | Yes, with plugin | glTFRuntime with its KTX2 support |
| Blender | No | Blender's importer can't read `KHR_texture_basisu`. Use the pipeline in `tools/` to rebuild PNG versions. |
| Roblox Studio | No | Re-encodes textures on import and doesn't read KTX2 |

## Viewmodels

First-person models with the full rig. ✓ means the model has at least one clip of that type.

<details><summary><b>Assault rifles</b> (13)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| AK-47 | [`main_c_rif_ak47.glb`](models/main_c_rif_ak47.glb) | 26.7 MB | 49,905 | 245 | 36 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| AN-94 | [`main_c_rif_an94.glb`](models/main_c_rif_an94.glb) | 25.9 MB | 75,456 | 241 | 33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| AS VAL | [`main_c_rif_asval.glb`](models/main_c_rif_asval.glb) | 20.1 MB | 53,716 | 227 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| CR-56 AMAX | [`main_c_rif_cr56amax.glb`](models/main_c_rif_cr56amax.glb) | 16.4 MB | 59,612 | 240 | 37 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FAL | [`main_c_rif_fal.glb`](models/main_c_rif_fal.glb) | 23.1 MB | 59,022 | 240 | 33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FN SCAR 17 | [`main_c_rif_scar.glb`](models/main_c_rif_scar.glb) | 22.6 MB | 89,539 | 243 | 36 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FR 5.56 | [`main_c_rif_famas.glb`](models/main_c_rif_famas.glb) | 18.5 MB | 52,530 | 253 | 38 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Grau 5.56 | [`main_c_rif_grau556.glb`](models/main_c_rif_grau556.glb) | 24.2 MB | 74,848 | 250 | 33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Kilo 141 | [`main_c_rif_kilo141.glb`](models/main_c_rif_kilo141.glb) | 24.6 MB | 53,932 | 238 | 34 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| M13 | [`main_c_rif_m13.glb`](models/main_c_rif_m13.glb) | 23.0 MB | 78,992 | 244 | 35 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| M4A1 | [`main_c_rif_m4.glb`](models/main_c_rif_m4.glb) | 22.9 MB | 74,975 | 247 | 36 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Oden | [`main_c_rif_oden.glb`](models/main_c_rif_oden.glb) | 18.4 MB | 39,854 | 241 | 33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| RAM-7 | [`main_c_rif_ram7.glb`](models/main_c_rif_ram7.glb) | 17.7 MB | 40,269 | 236 | 33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>SMGs</b> (11)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| AUG | [`main_c_smg_aug.glb`](models/main_c_smg_aug.glb) | 18.5 MB | 31,746 | 231 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| CX-9 | [`main_c_smg_evo.glb`](models/main_c_smg_evo.glb) | 20.7 MB | 58,263 | 232 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Fennec (Vector) | [`main_c_smg_vector.glb`](models/main_c_smg_vector.glb) | 15.9 MB | 66,100 | 230 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| ISO | [`main_c_smg_iso.glb`](models/main_c_smg_iso.glb) | 16.9 MB | 46,580 | 226 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MP5 | [`main_c_smg_mp5.glb`](models/main_c_smg_mp5.glb) | 21.5 MB | 59,630 | 232 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MP7 | [`main_c_smg_mp7.glb`](models/main_c_smg_mp7.glb) | 18.0 MB | 38,046 | 234 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| P90 | [`main_c_smg_p90.glb`](models/main_c_smg_p90.glb) | 14.6 MB | 65,535 | 251 | 17 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| PP19 Bizon | [`main_c_smg_bizon.glb`](models/main_c_smg_bizon.glb) | 16.7 MB | 34,807 | 226 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Striker 45 | [`main_c_smg_striker45.glb`](models/main_c_smg_striker45.glb) | 17.6 MB | 41,534 | 228 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Striker 45 (UMP) | [`shared_c_smg_striker45_ump.glb`](models/shared_c_smg_striker45_ump.glb) | 10.9 MB | 40,089 | 228 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Uzi | [`main_c_smg_uzi.glb`](models/main_c_smg_uzi.glb) | 20.2 MB | 47,077 | 228 | 23 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>LMGs</b> (8)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Bruen MK9 | [`main_c_lmg_bruenmk9.glb`](models/main_c_lmg_bruenmk9.glb) | 22.9 MB | 72,289 | 246 | 18 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Finn LMG | [`main_c_lmg_finn.glb`](models/main_c_lmg_finn.glb) | 24.7 MB | 67,527 | 241 | 26 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Holger-26 | [`main_c_lmg_holger.glb`](models/main_c_lmg_holger.glb) | 22.5 MB | 71,662 | 231 | 23 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| M91 | [`main_c_lmg_m91.glb`](models/main_c_lmg_m91.glb) | 21.9 MB | 72,444 | 253 | 17 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MG34 | [`main_c_lmg_mg34.glb`](models/main_c_lmg_mg34.glb) | 26.8 MB | 95,694 | 235 | 17 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| PKM | [`main_c_lmg_pkm.glb`](models/main_c_lmg_pkm.glb) | 26.9 MB | 84,529 | 254 | 17 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| RAAL MG | [`main_c_lmg_raal.glb`](models/main_c_lmg_raal.glb) | 26.5 MB | 90,710 | 246 | 21 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SA87 | [`main_c_lmg_sa86.glb`](models/main_c_lmg_sa86.glb) | 16.9 MB | 52,475 | 243 | 23 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Marksman & sniper rifles</b> (9)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| AX-50 | [`main_c_snip_ax50.glb`](models/main_c_snip_ax50.glb) | 18.7 MB | 46,851 | 227 | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Dragunov | [`main_c_snip_svd.glb`](models/main_c_snip_svd.glb) | 21.6 MB | 47,410 | 226 | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| EBR-14 | [`main_c_snip_m14.glb`](models/main_c_snip_m14.glb) | 19.7 MB | 66,841 | 233 | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| HDR | [`main_c_snip_hdr.glb`](models/main_c_snip_hdr.glb) | 18.4 MB | 41,738 | 223 | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Kar98k | [`main_c_snip_kar98k.glb`](models/main_c_snip_kar98k.glb) | 19.5 MB | 53,520 | 238 | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MK2 Carbine | [`main_c_snip_mk2.glb`](models/main_c_snip_mk2.glb) | 12.1 MB | 25,062 | 227 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Rytec AMR | [`main_c_snip_rytec.glb`](models/main_c_snip_rytec.glb) | 17.6 MB | 30,287 | 226 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SKS | [`main_c_snip_sks.glb`](models/main_c_snip_sks.glb) | 18.9 MB | 73,579 | 224 | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SP-R 208 | [`main_c_snip_spr208.glb`](models/main_c_snip_spr208.glb) | 14.2 MB | 42,680 | 228 | 21 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Shotguns</b> (6)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 725 | [`main_c_shot_725.glb`](models/main_c_shot_725.glb) | 14.4 MB | 37,945 | 231 | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| JAK-12 | [`main_c_shot_jak12.glb`](models/main_c_shot_jak12.glb) | 16.3 MB | 42,509 | 230 | 23 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Model 680 | [`main_c_shot_model680.glb`](models/main_c_shot_model680.glb) | 21.4 MB | 69,434 | 223 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Origin 12 | [`main_c_shot_origin12.glb`](models/main_c_shot_origin12.glb) | 20.9 MB | 59,649 | 222 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| R9-0 | [`main_c_shot_r90.glb`](models/main_c_shot_r90.glb) | 13.5 MB | 46,126 | 226 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| VLK Rogue | [`main_c_shot_vlk.glb`](models/main_c_shot_vlk.glb) | 18.1 MB | 59,451 | 221 | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Pistols</b> (7)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| .357 | [`main_c_pist_357.glb`](models/main_c_pist_357.glb) | 13.2 MB | 32,718 | 234 | 27 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| .50 GS | [`main_c_pist_50gs.glb`](models/main_c_pist_50gs.glb) | 8.0 MB | 18,909 | 213 | 18 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 1911 | [`main_c_pist_m1911.glb`](models/main_c_pist_m1911.glb) | 13.0 MB | 17,577 | 223 | 18 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| M19 | [`main_c_pist_m19.glb`](models/main_c_pist_m19.glb) | 17.2 MB | 20,387 | 217 | 18 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Renetti | [`main_c_pist_renetti.glb`](models/main_c_pist_renetti.glb) | 13.1 MB | 26,017 | 215 | 28 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sykov | [`main_c_pist_sykov.glb`](models/main_c_pist_sykov.glb) | 18.4 MB | 41,972 | 229 | 34 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| X16 | [`main_c_pist_x16.glb`](models/main_c_pist_x16.glb) | 8.8 MB | 21,463 | 214 | 18 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Akimbo pistols</b> (7)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Akimbo .357 | [`main_c_akimbo_357.glb`](models/main_c_akimbo_357.glb) | 11.3 MB | 50,356 | 252 | 13 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo .50 GS | [`main_c_akimbo_50gs.glb`](models/main_c_akimbo_50gs.glb) | 8.7 MB | 37,586 | 247 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo 1911 | [`main_c_akimbo_m1911.glb`](models/main_c_akimbo_m1911.glb) | 13.6 MB | 35,154 | 237 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo M19 | [`main_c_akimbo_m19.glb`](models/main_c_akimbo_m19.glb) | 18.2 MB | 40,774 | 252 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo Renetti | [`main_c_akimbo_renetti.glb`](models/main_c_akimbo_renetti.glb) | 12.8 MB | 52,034 | 244 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo Sykov | [`main_c_akimbo_sykov.glb`](models/main_c_akimbo_sykov.glb) | 16.4 MB | 83,944 | 247 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Akimbo X16 | [`main_c_akimbo_x16.glb`](models/main_c_akimbo_x16.glb) | 9.9 MB | 42,606 | 234 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Equipment, throwables & launchers</b> (25)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| C4 | [`main_c_eq_c4.glb`](models/main_c_eq_c4.glb) | 7.6 MB | 27,370 | 214 | 10 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| Claymore | [`main_c_eq_claymore.glb`](models/main_c_eq_claymore.glb) | 2.6 MB | 9,911 | 211 | 5 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| Crossbow | [`main_c_eq_crossbow.glb`](models/main_c_eq_crossbow.glb) | 18.7 MB | 61,172 | 239 | 15 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Decoy grenade | [`main_c_eq_decoy.glb`](models/main_c_eq_decoy.glb) | 4.4 MB | 12,474 | 192 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Drill charge | [`main_c_eq_drill_charge.glb`](models/main_c_eq_drill_charge.glb) | 5.4 MB | 26,706 | 193 | 10 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Flash grenade | [`main_c_eq_flash.glb`](models/main_c_eq_flash.glb) | 2.2 MB | 8,958 | 188 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Frag grenade | [`main_c_eq_frag.glb`](models/main_c_eq_frag.glb) | 3.7 MB | 6,400 | 193 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Gas grenade | [`main_c_eq_gas.glb`](models/main_c_eq_gas.glb) | 2.9 MB | 15,416 | 193 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| JOKR launcher | [`main_c_eq_jokr.glb`](models/main_c_eq_jokr.glb) | 4.0 MB | 11,585 | 223 | 11 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MGL-32 | [`main_c_eq_m32.glb`](models/main_c_eq_m32.glb) | 21.3 MB | 79,442 | 227 | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Minigun (equipment) | [`main_c_eq_minigun.glb`](models/main_c_eq_minigun.glb) | 8.7 MB | 54,956 | 213 | 10 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Molotov | [`main_c_eq_molotov.glb`](models/main_c_eq_molotov.glb) | 3.6 MB | 5,266 | 193 | 11 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| PILA launcher | [`main_c_eq_pila.glb`](models/main_c_eq_pila.glb) | 10.4 MB | 49,665 | 215 | 12 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Proximity mine | [`main_c_eq_mine.glb`](models/main_c_eq_mine.glb) | 3.6 MB | 16,228 | 188 | 5 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| Riot shield | [`main_c_eq_shield.glb`](models/main_c_eq_shield.glb) | 12.9 MB | 28,172 | 187 | 8 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| Rock | [`main_c_eq_rock.glb`](models/main_c_eq_rock.glb) | 4.3 MB | 2,998 | 189 | 10 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| RPG-7 | [`main_c_eq_rpg.glb`](models/main_c_eq_rpg.glb) | 9.2 MB | 44,202 | 210 | 11 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Semtex | [`main_c_eq_semtex.glb`](models/main_c_eq_semtex.glb) | 4.5 MB | 14,612 | 195 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Smoke grenade | [`main_c_eq_smoke.glb`](models/main_c_eq_smoke.glb) | 2.0 MB | 7,098 | 193 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Snapshot grenade | [`main_c_eq_snapshot.glb`](models/main_c_eq_snapshot.glb) | 4.5 MB | 24,050 | 188 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Strela-P | [`main_c_eq_strela.glb`](models/main_c_eq_strela.glb) | 20.0 MB | 42,400 | 213 | 11 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Stun grenade | [`main_c_eq_stun_grenade.glb`](models/main_c_eq_stun_grenade.glb) | 4.1 MB | 13,439 | 193 | 9 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Thermite | [`main_c_eq_thermite.glb`](models/main_c_eq_thermite.glb) | 3.9 MB | 3,920 | 191 | 10 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Thermite (alt) | [`main_c_eq_thermite2.glb`](models/main_c_eq_thermite2.glb) | 2.3 MB | 8,487 | 187 | 6 | ✓ | – | – | ✓ | ✓ | – | ✓ |
| Throwing knife | [`main_c_eq_knife.glb`](models/main_c_eq_knife.glb) | 2.3 MB | 4,486 | 187 | 8 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |

</details>

<details><summary><b>Melee</b> (2)</summary>

| Weapon | File | Size | Triangles | Bones | Clips | Idle | Fire | Reload | Draw | Holster | Inspect | Melee |
|---|---|---:|---:|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Combat knife | [`main_c_melee_knife_oscar.glb`](models/main_c_melee_knife_oscar.glb) | 2.8 MB | 4,486 | 189 | 8 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |
| Fists | [`main_c_melee_fist.glb`](models/main_c_melee_fist.glb) | 1.7 MB | 12 | 186 | 13 | ✓ | – | – | ✓ | ✓ | ✓ | ✓ |

</details>

## World models

<details><summary><b>Assault rifles</b> (13)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_rif_ak47.png" width="140"> | AK-47 | [`main_w_rif_ak47.glb`](models/main_w_rif_ak47.glb) | 12.9 MB | 26,138 | 7 | 21 |
| <img src="previews/main_w_rif_an94.png" width="140"> | AN-94 | [`main_w_rif_an94.glb`](models/main_w_rif_an94.glb) | 14.0 MB | 45,135 | 9 | 22 |
| <img src="previews/main_w_rif_asval.png" width="140"> | AS VAL | [`main_w_rif_asval.glb`](models/main_w_rif_asval.glb) | 10.3 MB | 32,368 | 5 | 15 |
| <img src="previews/main_w_rif_cr56amax.png" width="140"> | CR-56 AMAX | [`main_w_rif_cr56amax.glb`](models/main_w_rif_cr56amax.glb) | 9.3 MB | 47,834 | 9 | 27 |
| <img src="previews/main_w_rif_fal.png" width="140"> | FAL | [`main_w_rif_fal.glb`](models/main_w_rif_fal.glb) | 13.6 MB | 36,187 | 6 | 18 |
| <img src="previews/main_w_rif_scar.png" width="140"> | FN SCAR 17 | [`main_w_rif_scar.glb`](models/main_w_rif_scar.glb) | 12.6 MB | 49,245 | 6 | 18 |
| <img src="previews/main_w_rif_famas.png" width="140"> | FR 5.56 | [`main_w_rif_famas.glb`](models/main_w_rif_famas.glb) | 9.4 MB | 31,828 | 6 | 18 |
| <img src="previews/main_w_rif_grau556.png" width="140"> | Grau 5.56 | [`main_w_rif_grau556.glb`](models/main_w_rif_grau556.glb) | 13.1 MB | 37,233 | 9 | 27 |
| <img src="previews/main_w_rif_kilo141.png" width="140"> | Kilo 141 | [`main_w_rif_kilo141.glb`](models/main_w_rif_kilo141.glb) | 12.3 MB | 39,664 | 6 | 18 |
| <img src="previews/main_w_rif_m13.png" width="140"> | M13 | [`main_w_rif_m13.glb`](models/main_w_rif_m13.glb) | 13.2 MB | 46,171 | 12 | 21 |
| <img src="previews/main_w_rif_m4a1.png" width="140"> | M4A1 | [`main_w_rif_m4a1.glb`](models/main_w_rif_m4a1.glb) | 15.8 MB | 61,966 | 8 | 19 |
| <img src="previews/main_w_rif_oden.png" width="140"> | Oden | [`main_w_rif_oden.glb`](models/main_w_rif_oden.glb) | 12.3 MB | 37,450 | 5 | 15 |
| <img src="previews/main_w_rif_ram7.png" width="140"> | RAM-7 | [`main_w_rif_ram7.glb`](models/main_w_rif_ram7.glb) | 11.7 MB | 34,537 | 6 | 18 |

</details>

<details><summary><b>SMGs</b> (10)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_smg_aug.png" width="140"> | AUG | [`main_w_smg_aug.glb`](models/main_w_smg_aug.glb) | 14.7 MB | 29,587 | 9 | 21 |
| <img src="previews/main_w_smg_cx9.png" width="140"> | CX-9 | [`main_w_smg_cx9.glb`](models/main_w_smg_cx9.glb) | 10.5 MB | 31,429 | 5 | 15 |
| <img src="previews/main_w_smg_vector.png" width="140"> | Fennec (Vector) | [`main_w_smg_vector.glb`](models/main_w_smg_vector.glb) | 9.4 MB | 39,347 | 4 | 12 |
| <img src="previews/main_w_smg_iso.png" width="140"> | ISO | [`main_w_smg_iso.glb`](models/main_w_smg_iso.glb) | 10.6 MB | 32,028 | 6 | 18 |
| <img src="previews/main_w_smg_mp5.png" width="140"> | MP5 | [`main_w_smg_mp5.glb`](models/main_w_smg_mp5.glb) | 12.0 MB | 28,842 | 6 | 18 |
| <img src="previews/main_w_smg_mp7.png" width="140"> | MP7 | [`main_w_smg_mp7.glb`](models/main_w_smg_mp7.glb) | 9.9 MB | 24,710 | 7 | 18 |
| <img src="previews/main_w_smg_p90.png" width="140"> | P90 | [`main_w_smg_p90.glb`](models/main_w_smg_p90.glb) | 9.2 MB | 28,199 | 5 | 13 |
| <img src="previews/main_w_smg_bizon.png" width="140"> | PP19 Bizon | [`main_w_smg_bizon.glb`](models/main_w_smg_bizon.glb) | 8.3 MB | 24,787 | 3 | 9 |
| <img src="previews/main_w_smg_striker45.png" width="140"> | Striker 45 | [`main_w_smg_striker45.glb`](models/main_w_smg_striker45.glb) | 10.9 MB | 31,118 | 7 | 21 |
| <img src="previews/main_w_smg_uzi.png" width="140"> | Uzi | [`main_w_smg_uzi.glb`](models/main_w_smg_uzi.glb) | 11.9 MB | 37,607 | 7 | 21 |

</details>

<details><summary><b>LMGs</b> (9)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_lmg_bruenmk9.png" width="140"> | Bruen MK9 | [`main_w_lmg_bruenmk9.glb`](models/main_w_lmg_bruenmk9.glb) | 16.7 MB | 66,586 | 10 | 30 |
| <img src="previews/main_w_lmg_finn.png" width="140"> | Finn LMG | [`main_w_lmg_finn.glb`](models/main_w_lmg_finn.glb) | 17.3 MB | 58,162 | 9 | 27 |
| <img src="previews/main_w_lmg_holger.png" width="140"> | Holger-26 | [`main_w_lmg_holger.glb`](models/main_w_lmg_holger.glb) | 14.4 MB | 48,507 | 8 | 24 |
| <img src="previews/main_w_lmg_m91.png" width="140"> | M91 | [`main_w_lmg_m91.glb`](models/main_w_lmg_m91.glb) | 16.6 MB | 63,322 | 8 | 18 |
| <img src="previews/main_w_lmg_mg34.png" width="140"> | MG34 | [`main_w_lmg_mg34.glb`](models/main_w_lmg_mg34.glb) | 21.1 MB | 78,758 | 7 | 21 |
| <img src="previews/main_w_lmg_minigun.png" width="140"> | Minigun | [`main_w_lmg_minigun.glb`](models/main_w_lmg_minigun.glb) | 6.6 MB | 51,414 | 5 | 15 |
| <img src="previews/main_w_lmg_pkm.png" width="140"> | PKM | [`main_w_lmg_pkm.glb`](models/main_w_lmg_pkm.glb) | 18.3 MB | 72,419 | 8 | 21 |
| <img src="previews/main_w_lmg_raal.png" width="140"> | RAAL MG | [`main_w_lmg_raal.glb`](models/main_w_lmg_raal.glb) | 20.5 MB | 78,195 | 13 | 30 |
| <img src="previews/main_w_lmg_sa86.png" width="140"> | SA87 | [`main_w_lmg_sa86.glb`](models/main_w_lmg_sa86.glb) | 12.1 MB | 46,663 | 9 | 18 |

</details>

<details><summary><b>Marksman & sniper rifles</b> (9)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_snip_ax50.png" width="140"> | AX-50 | [`main_w_snip_ax50.glb`](models/main_w_snip_ax50.glb) | 12.1 MB | 31,452 | 8 | 21 |
| <img src="previews/main_w_snip_svd.png" width="140"> | Dragunov | [`main_w_snip_svd.glb`](models/main_w_snip_svd.glb) | 11.6 MB | 34,571 | 9 | 18 |
| <img src="previews/main_w_snip_m14.png" width="140"> | EBR-14 | [`main_w_snip_m14.glb`](models/main_w_snip_m14.glb) | 9.8 MB | 26,809 | 7 | 21 |
| <img src="previews/main_w_snip_hdr.png" width="140"> | HDR | [`main_w_snip_hdr.glb`](models/main_w_snip_hdr.glb) | 10.2 MB | 33,050 | 8 | 21 |
| <img src="previews/main_w_snip_kar98k.png" width="140"> | Kar98k | [`main_w_snip_kar98k.glb`](models/main_w_snip_kar98k.glb) | 9.2 MB | 29,755 | 4 | 12 |
| <img src="previews/main_w_snip_mk2.png" width="140"> | MK2 Carbine | [`main_w_snip_mk2.glb`](models/main_w_snip_mk2.glb) | 7.4 MB | 22,364 | 4 | 12 |
| <img src="previews/main_w_snip_rytec.png" width="140"> | Rytec AMR | [`main_w_snip_rytec.glb`](models/main_w_snip_rytec.glb) | 11.1 MB | 20,992 | 8 | 21 |
| <img src="previews/main_w_snip_sks.png" width="140"> | SKS | [`main_w_snip_sks.glb`](models/main_w_snip_sks.glb) | 10.9 MB | 45,691 | 5 | 15 |
| <img src="previews/main_w_snip_spr208.png" width="140"> | SP-R 208 | [`main_w_snip_spr208.glb`](models/main_w_snip_spr208.glb) | 9.5 MB | 30,431 | 8 | 21 |

</details>

<details><summary><b>Shotguns</b> (6)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_shot_725.png" width="140"> | 725 | [`main_w_shot_725.glb`](models/main_w_shot_725.glb) | 9.1 MB | 30,099 | 4 | 12 |
| <img src="previews/main_w_shot_jak12.png" width="140"> | JAK-12 | [`main_w_shot_jak12.glb`](models/main_w_shot_jak12.glb) | 12.0 MB | 39,721 | 7 | 21 |
| <img src="previews/main_w_shot_model680.png" width="140"> | Model 680 | [`main_w_shot_model680.glb`](models/main_w_shot_model680.glb) | 9.9 MB | 22,193 | 7 | 21 |
| <img src="previews/main_w_shot_origin12.png" width="140"> | Origin 12 | [`main_w_shot_origin12.glb`](models/main_w_shot_origin12.glb) | 16.7 MB | 49,111 | 7 | 21 |
| <img src="previews/main_w_shot_r90.png" width="140"> | R9-0 | [`main_w_shot_r90.glb`](models/main_w_shot_r90.glb) | 10.0 MB | 32,508 | 7 | 15 |
| <img src="previews/main_w_shot_vlk.png" width="140"> | VLK Rogue | [`main_w_shot_vlk.glb`](models/main_w_shot_vlk.glb) | 14.0 MB | 48,788 | 9 | 27 |

</details>

<details><summary><b>Pistols</b> (7)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_pist_357.png" width="140"> | .357 | [`main_w_pist_357.glb`](models/main_w_pist_357.glb) | 6.1 MB | 21,926 | 3 | 9 |
| <img src="previews/main_w_pist_50gs.png" width="140"> | .50 GS | [`main_w_pist_50gs.glb`](models/main_w_pist_50gs.glb) | 5.1 MB | 18,594 | 5 | 15 |
| <img src="previews/main_w_pist_m1911.png" width="140"> | 1911 | [`main_w_pist_m1911.glb`](models/main_w_pist_m1911.glb) | 8.8 MB | 13,855 | 4 | 12 |
| <img src="previews/main_w_pist_m19.png" width="140"> | M19 | [`main_w_pist_m19.glb`](models/main_w_pist_m19.glb) | 13.7 MB | 13,235 | 4 | 12 |
| <img src="previews/main_w_pist_renetti.png" width="140"> | Renetti | [`main_w_pist_renetti.glb`](models/main_w_pist_renetti.glb) | 5.9 MB | 17,753 | 5 | 15 |
| <img src="previews/main_w_pist_sykov.png" width="140"> | Sykov | [`main_w_pist_sykov.glb`](models/main_w_pist_sykov.glb) | 8.7 MB | 19,412 | 4 | 12 |
| <img src="previews/main_w_pist_x16.png" width="140"> | X16 | [`main_w_pist_x16.glb`](models/main_w_pist_x16.glb) | 4.9 MB | 17,945 | 3 | 6 |

</details>

<details><summary><b>Equipment, throwables & launchers</b> (36)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_eq_c4.png" width="140"> | C4 | [`main_w_eq_c4.glb`](models/main_w_eq_c4.glb) | 3.8 MB | 17,599 | 1 | 3 |
| <img src="previews/main_w_eq_crossbow.png" width="140"> | Crossbow | [`main_w_eq_crossbow.glb`](models/main_w_eq_crossbow.glb) | 11.6 MB | 55,856 | 7 | 21 |
| <img src="previews/main_w_eq_decoy_thrown.png" width="140"> | Decoy grenade (thrown) | [`main_w_eq_decoy_thrown.glb`](models/main_w_eq_decoy_thrown.glb) | 3.0 MB | 9,584 | 1 | 3 |
| <img src="previews/main_w_eq_drill_charge.png" width="140"> | Drill charge | [`main_w_eq_drill_charge.glb`](models/main_w_eq_drill_charge.glb) | 4.2 MB | 27,702 | 2 | 6 |
| <img src="previews/main_w_eq_flash_thrown.png" width="140"> | Flash grenade (thrown) | [`main_w_eq_flash_thrown.glb`](models/main_w_eq_flash_thrown.glb) | 1.0 MB | 5,842 | 1 | 3 |
| <img src="previews/main_w_eq_flash_world.png" width="140"> | Flash grenade (world) | [`main_w_eq_flash_world.glb`](models/main_w_eq_flash_world.glb) | 1.2 MB | 10,930 | 1 | 3 |
| <img src="previews/main_w_eq_frag_thrown.png" width="140"> | Frag grenade (thrown) | [`main_w_eq_frag_thrown.glb`](models/main_w_eq_frag_thrown.glb) | 2.4 MB | 4,274 | 1 | 3 |
| <img src="previews/main_w_eq_frag_world.png" width="140"> | Frag grenade (world) | [`main_w_eq_frag_world.glb`](models/main_w_eq_frag_world.glb) | 2.5 MB | 6,400 | 1 | 3 |
| <img src="previews/main_w_eq_gas_thrown.png" width="140"> | Gas grenade (thrown) | [`main_w_eq_gas_thrown.glb`](models/main_w_eq_gas_thrown.glb) | 1.6 MB | 11,656 | 1 | 3 |
| <img src="previews/main_w_eq_gas_world.png" width="140"> | Gas grenade (world) | [`main_w_eq_gas_world.glb`](models/main_w_eq_gas_world.glb) | 1.8 MB | 15,416 | 1 | 3 |
| <img src="previews/main_w_eq_jokr.png" width="140"> | JOKR launcher | [`main_w_eq_jokr.glb`](models/main_w_eq_jokr.glb) | 5.7 MB | 18,896 | 7 | 11 |
| <img src="previews/main_w_eq_m32.png" width="140"> | MGL-32 | [`main_w_eq_m32.glb`](models/main_w_eq_m32.glb) | 12.1 MB | 49,473 | 8 | 15 |
| <img src="previews/main_w_molotov_thrown.png" width="140"> | Molotov (thrown) | [`main_w_molotov_thrown.glb`](models/main_w_molotov_thrown.glb) | 2.2 MB | 5,266 | 2 | 6 |
| <img src="previews/main_w_eq_molotov_world.png" width="140"> | Molotov (world) | [`main_w_eq_molotov_world.glb`](models/main_w_eq_molotov_world.glb) | 2.2 MB | 5,266 | 2 | 6 |
| <img src="previews/main_w_eq_pila.png" width="140"> | PILA launcher | [`main_w_eq_pila.glb`](models/main_w_eq_pila.glb) | 10.7 MB | 55,711 | 6 | 12 |
| <img src="previews/main_w_eq_rock.png" width="140"> | Rock | [`main_w_eq_rock.glb`](models/main_w_eq_rock.glb) | 3.0 MB | 1,498 | 1 | 3 |
| <img src="previews/main_w_eq_rock_thrown.png" width="140"> | Rock (thrown) | [`main_w_eq_rock_thrown.glb`](models/main_w_eq_rock_thrown.glb) | 3.1 MB | 2,998 | 1 | 3 |
| <img src="previews/main_w_eq_rock_world.png" width="140"> | Rock (world) | [`main_w_eq_rock_world.glb`](models/main_w_eq_rock_world.glb) | 3.1 MB | 2,998 | 1 | 3 |
| <img src="previews/main_w_eq_rpg.png" width="140"> | RPG-7 | [`main_w_eq_rpg.glb`](models/main_w_eq_rpg.glb) | 7.4 MB | 43,630 | 3 | 9 |
| <img src="previews/main_w_eq_semtex_thrown.png" width="140"> | Semtex (thrown) | [`main_w_eq_semtex_thrown.glb`](models/main_w_eq_semtex_thrown.glb) | 3.2 MB | 11,207 | 1 | 3 |
| <img src="previews/main_w_eq_semtex_world.png" width="140"> | Semtex (world) | [`main_w_eq_semtex_world.glb`](models/main_w_eq_semtex_world.glb) | 3.3 MB | 14,611 | 1 | 3 |
| <img src="previews/main_w_eq_smoke.png" width="140"> | Smoke grenade | [`main_w_eq_smoke.glb`](models/main_w_eq_smoke.glb) | 0.8 MB | 4,950 | 1 | 3 |
| <img src="previews/main_w_eq_smoke_thrown.png" width="140"> | Smoke grenade (thrown) | [`main_w_eq_smoke_thrown.glb`](models/main_w_eq_smoke_thrown.glb) | 0.8 MB | 4,950 | 1 | 3 |
| <img src="previews/main_w_eq_smoke_world.png" width="140"> | Smoke grenade (world) | [`main_w_eq_smoke_world.glb`](models/main_w_eq_smoke_world.glb) | 0.9 MB | 7,098 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_piece1.png" width="140"> | Snapshot grenade (piece 1) | [`main_w_eq_snapshot_piece1.glb`](models/main_w_eq_snapshot_piece1.glb) | 2.1 MB | 218 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_piece2.png" width="140"> | Snapshot grenade (piece 2) | [`main_w_eq_snapshot_piece2.glb`](models/main_w_eq_snapshot_piece2.glb) | 2.2 MB | 1,034 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_piece3.png" width="140"> | Snapshot grenade (piece 3) | [`main_w_eq_snapshot_piece3.glb`](models/main_w_eq_snapshot_piece3.glb) | 2.1 MB | 856 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_piece4.png" width="140"> | Snapshot grenade (piece 4) | [`main_w_eq_snapshot_piece4.glb`](models/main_w_eq_snapshot_piece4.glb) | 2.1 MB | 218 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_thrown.png" width="140"> | Snapshot grenade (thrown) | [`main_w_eq_snapshot_thrown.glb`](models/main_w_eq_snapshot_thrown.glb) | 3.4 MB | 24,050 | 1 | 3 |
| <img src="previews/main_w_eq_snapshot_thrown_fly.png" width="140"> | Snapshot grenade (thrown, in flight) | [`main_w_eq_snapshot_thrown_fly.glb`](models/main_w_eq_snapshot_thrown_fly.glb) | 3.5 MB | 25,234 | 2 | 6 |
| <img src="previews/main_w_eq_strela.png" width="140"> | Strela-P | [`main_w_eq_strela.glb`](models/main_w_eq_strela.glb) | 11.1 MB | 41,444 | 7 | 18 |
| <img src="previews/main_w_eq_stun_thrown.png" width="140"> | Stun grenade (thrown) | [`main_w_eq_stun_thrown.glb`](models/main_w_eq_stun_thrown.glb) | 2.8 MB | 9,991 | 1 | 3 |
| <img src="previews/main_w_eq_thermite_thrown.png" width="140"> | Thermite (thrown) | [`main_w_eq_thermite_thrown.glb`](models/main_w_eq_thermite_thrown.glb) | 2.6 MB | 1,920 | 1 | 3 |
| <img src="previews/main_w_eq_thermite_thrown2.png" width="140"> | Thermite (thrown, alt) | [`main_w_eq_thermite_thrown2.glb`](models/main_w_eq_thermite_thrown2.glb) | 1.6 MB | 8,487 | 1 | 3 |
| <img src="previews/main_w_eq_thermite_world.png" width="140"> | Thermite (world) | [`main_w_eq_thermite_world.glb`](models/main_w_eq_thermite_world.glb) | 2.7 MB | 3,920 | 1 | 3 |
| <img src="previews/main_w_eq_knife_thrown.png" width="140"> | Throwing knife (thrown) | [`main_w_eq_knife_thrown.glb`](models/main_w_eq_knife_thrown.glb) | 1.4 MB | 4,486 | 1 | 3 |

</details>

<details><summary><b>Melee</b> (1)</summary>

| Preview | Weapon | File | Size | Triangles | Materials | Textures |
|---|---|---|---:|---:|---:|---:|
| <img src="previews/main_w_melee_knife_oscar.png" width="140"> | Combat knife | [`main_w_melee_knife_oscar.glb`](models/main_w_melee_knife_oscar.glb) | 1.4 MB | 4,486 | 1 | 3 |

</details>

## Attachment mount points

Viewmodels have named socket bones, and each attachment's root bone carries the matching tag. Snap the attachment's tag bone onto the weapon's socket of the same purpose.

| Attachment type | Tag on the attachment | Socket on the weapon viewmodel |
|---|---|---|
| Optics | `tag_scope`, `tag_reflex`, `tag_holo`, `tag_hybrid`, `tag_acog_2` | `tag_scope`, `tag_reflex`, `tag_holo` (on the rail: `tag_rail_attach`) |
| Muzzles / suppressors | `tag_silencer`, `tag_flash_muzzle`, `tag_flash_silenced` | `tag_silencer`, `tag_flash` |
| Magazines | `tag_mag_attach`, `tag_clip` | `tag_mag_attach` |
| Lasers / lights | `tag_laser_attach`, `tag_laser` | `tag_laser_attach`, `tag_laser_show` |
| Underbarrel | `tag_grip_attach`, `tag_folding_grip`, `tag_bipod_attach` | `tag_grip_attach`, `tag_folding_grip`, `tag_bipod_attach` |
| Melee brakes | `tag_silencer`, `tag_flash_muzzle` | `tag_silencer`, `tag_flash` |

The attachments come from MW2 (2022) and the weapons from MW2019. The tag names match, but exact fit and scale per weapon aren't guaranteed.

## Verification

| Check | Result |
|---|---|
| KTX2 vs pre-compression export: hierarchy, skins, vertices, indices, keyframes | 179/179 weapons and 250/250 attachments identical (transforms within 1e-4) |
| Every texture is KTX2 | 3,698/3,698 |
| three.js load test with GPU transcoding | All files load; every texture is a compressed GPU texture |
| M4A1 viewmodel animation playback vs original | Idle and reload match frame for frame ([`tools/anim.html`](tools/anim.html)) |

## Pipeline

| Step | Tool | Script |
|---|---|---|
| Decompile MDL → QC/SMD | Crowbar | – |
| Resolve VMT/VTF, bake PBR textures | Python + vtf2img | [`make_material_manifest.py`](tools/make_material_manifest.py) |
| Import rig and clips, build materials, export GLB | Blender 4.5 + Blender Source Tools | [`convert_model.py`](tools/convert_model.py), [`rebuild_all.py`](tools/rebuild_all.py), [`build_glb_pack.py`](tools/build_glb_pack.py) |
| Attachments: Greyhound `.blend` → PBR GLB | Blender 4.5 | [`export_attachments.py`](tools/export_attachments.py) |
| Encode textures to KTX2 UASTC | glTF-Transform + ktx2-encoder | [`ktx2_pack.mjs`](tools/ktx2_pack.mjs) |
| Structural verification | Node | [`verify_pack.mjs`](tools/verify_pack.mjs) |
| Stats and README tables | Python | [`glb_stats.py`](tools/glb_stats.py), [`build_readme.py`](tools/build_readme.py) |

## Attribution

Source: [Seulyy/ARC9-COD2019](https://github.com/Seulyy/ARC9-COD2019) and its shared weapon assets. Attachments come from an MW2 attachment asset library (Greyhound exports).

The upstream repository has no `LICENSE` file. This repository doesn't grant a license to the underlying Call of Duty assets. Call of Duty and related names and content belong to their respective rights holders. This is an unofficial fan conversion.
