# MW2 weapon attachments (GLB)

250 weapon attachments exported as individual, game-ready GLB files with PBR materials and GPU-compressed KTX2 textures. They come from a Blender asset library of MW2 attachments (Greyhound exports), one GLB per asset.

![contact sheet](previews/contact-sheet.png)

## Summary

| Folder | Files | Contents | Avg. triangles | Lenses | Size |
|---|---:|---|---:|---:|---:|
| [`optics/`](optics/) | 52 | red dots, holos, hybrids, scopes, thermals | 9,556 | 52 | 349.9 MB |
| [`muzzles/`](muzzles/) | 95 | compensators, flash hiders, suppressors, shotgun chokes | 2,467 | 0 | 125.3 MB |
| [`magazines/`](magazines/) | 40 | extended and drum magazines | 5,022 | 0 | 198.3 MB |
| [`lasers_lights/`](lasers_lights/) | 30 | lasers, laser mounts, flashlights | 4,627 | 0 | 70.8 MB |
| [`underbarrel/`](underbarrel/) | 24 | angled and vertical grips, bipods | 3,185 | 0 | 63.9 MB |
| [`melee/`](melee/) | 9 | striking / melee muzzle brakes | 1,457 | 0 | 6.9 MB |
| **Total** | **250** | | 4,642 | 52 | **815.1 MB** |

## Specs

| Property | Value |
|---|---|
| Format | glTF 2.0 binary (`.glb`), one attachment per file |
| Textures | KTX2 / Basis UASTC (`KHR_texture_basisu`), Zstandard, mipmapped. Stays compressed on the GPU, about 4× less VRAM than PNG/JPEG/WebP. |
| Base color | Albedo from the Greyhound color texture |
| Metallic | Alpha channel of the color texture (CoD metal mask) |
| Roughness | 1 − gloss (`_g` maps) |
| Normal | `_n` maps converted from DirectX to OpenGL (+Y). Orientation detected per texture with a curl test; all were DirectX. |
| Lenses | Optic glass (transmission-only in the source) exported as a dark semi-transparent `BLEND` lens. Everything else is `OPAQUE`. |
| Rig | Each attachment keeps its small skeleton: the mount `tag_*` bone plus extras such as `j_ammo_*` bullet joints on magazines. |
| Animations | None; the source library has none |
| Units | As in the source library, not rescaled to meters |

## Mounting

Each attachment's mount tag matches a socket bone on the weapon viewmodels in [`../models/`](../models/). For the weapon-side sockets, see the [main README](../README.md#attachment-mount-points).

| Folder | Mount tag(s) on the attachment |
|---|---|
| Optics | `tag_scope` (14), `tag_reflex` (14), `tag_acog_2` (8), `tag_hybrid` (8), `tag_holo` (7) |
| Muzzles | `tag_silencer` (94), `tag_flash_silenced` (53), `tag_flash_muzzle` (42) |
| Magazines | `tag_mag_attach` (40) |
| Lasers & lights | `tag_laser_attach` (30) |
| Underbarrel | `tag_folding_grip` (13), `tag_grip_attach` (7), `tag_bipod_attach` (3), `tag_flash_silenced` (1), `tag_silencer` (1) |
| Melee | `tag_flash_muzzle` (9), `tag_silencer` (9) |

## Files

<details><summary><b>Optics</b> (52): red dots, holos, hybrids, scopes, thermals</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/optics__cronen_zero_p_optic.png" width="120"> | Cronen Zero-P Optic | [`cronen_zero_p_optic.glb`](optics/cronen_zero_p_optic.glb) | 4.9 MB | 10,670 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__dmrscopetherm_1.png" width="120"> | dmrscopetherm 1 | [`dmrscopetherm_1.glb`](optics/dmrscopetherm_1.glb) | 8.0 MB | 17,736 | 3 | 6 | ✓ | `tag_scope` |
| <img src="previews/optics__forge_tac_delta_4.png" width="120"> | Forge Tac Delta 4 | [`forge_tac_delta_4.glb`](optics/forge_tac_delta_4.glb) | 5.1 MB | 8,361 | 3 | 6 | ✓ | `tag_acog_2` |
| <img src="previews/optics__holo1.png" width="120"> | holo1 | [`holo1.glb`](optics/holo1.glb) | 4.2 MB | 7,682 | 2 | 3 | ✓ | `tag_holo` |
| <img src="previews/optics__holo4.png" width="120"> | holo4 | [`holo4.glb`](optics/holo4.glb) | 5.0 MB | 11,272 | 2 | 3 | ✓ | `tag_holo` |
| <img src="previews/optics__holo5.png" width="120"> | holo5 | [`holo5.glb`](optics/holo5.glb) | 2.1 MB | 2,930 | 2 | 3 | ✓ | `tag_holo` |
| <img src="previews/optics__holo_3.png" width="120"> | holo 3 | [`holo_3.glb`](optics/holo_3.glb) | 5.1 MB | 9,388 | 2 | 3 | ✓ | `tag_holo` |
| <img src="previews/optics__holorange.png" width="120"> | holorange | [`holorange.glb`](optics/holorange.glb) | 7.6 MB | 8,308 | 3 | 6 | ✓ | `tag_holo` |
| <img src="previews/optics__holotherm.png" width="120"> | holotherm | [`holotherm.glb`](optics/holotherm.glb) | 4.7 MB | 5,621 | 3 | 6 | ✓ | `tag_holo` |
| <img src="previews/optics__hybrid3.png" width="120"> | hybrid3 | [`hybrid3.glb`](optics/hybrid3.glb) | 9.9 MB | 15,921 | 5 | 10 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybrid5.png" width="120"> | hybrid5 | [`hybrid5.glb`](optics/hybrid5.glb) | 9.0 MB | 7,792 | 2 | 3 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybrid6.png" width="120"> | hybrid6 | [`hybrid6.glb`](optics/hybrid6.glb) | 13.6 MB | 11,336 | 3 | 6 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybrid_1.png" width="120"> | hybrid 1 | [`hybrid_1.glb`](optics/hybrid_1.glb) | 7.1 MB | 14,282 | 3 | 6 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybrid_2.png" width="120"> | hybrid 2 | [`hybrid_2.glb`](optics/hybrid_2.glb) | 12.1 MB | 11,202 | 4 | 9 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybrid_range1.png" width="120"> | hybrid range1 | [`hybrid_range1.glb`](optics/hybrid_range1.glb) | 12.9 MB | 18,522 | 5 | 12 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hybridtherm_1.png" width="120"> | hybridtherm 1 | [`hybridtherm_1.glb`](optics/hybridtherm_1.glb) | 12.7 MB | 14,586 | 4 | 9 | ✓ | `tag_hybrid` |
| <img src="previews/optics__hyrbrid4.png" width="120"> | hyrbrid4 | [`hyrbrid4.glb`](optics/hyrbrid4.glb) | 10.4 MB | 16,247 | 4 | 9 | ✓ | `tag_hybrid` |
| <img src="previews/optics__minired1.png" width="120"> | minired1 | [`minired1.glb`](optics/minired1.glb) | 2.5 MB | 3,750 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__minired5.png" width="120"> | minired5 | [`minired5.glb`](optics/minired5.glb) | 2.6 MB | 3,464 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__minired6.png" width="120"> | minired6 | [`minired6.glb`](optics/minired6.glb) | 2.6 MB | 3,712 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__minired_2.png" width="120"> | minired 2 | [`minired_2.glb`](optics/minired_2.glb) | 5.3 MB | 5,892 | 2 | 3 | ✓ | `tag_reflex` |
| <img src="previews/optics__minired_3.png" width="120"> | minired 3 | [`minired_3.glb`](optics/minired_3.glb) | 3.0 MB | 4,339 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__minired_4.png" width="120"> | minired 4 | [`minired_4.glb`](optics/minired_4.glb) | 3.1 MB | 3,608 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex8.png" width="120"> | reflex8 | [`reflex8.glb`](optics/reflex8.glb) | 3.5 MB | 6,657 | 2 | 3 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_1.png" width="120"> | reflex 1 | [`reflex_1.glb`](optics/reflex_1.glb) | 2.6 MB | 3,670 | 3 | 4 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_2.png" width="120"> | reflex 2 | [`reflex_2.glb`](optics/reflex_2.glb) | 2.2 MB | 5,170 | 2 | 3 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_3.png" width="120"> | reflex 3 | [`reflex_3.glb`](optics/reflex_3.glb) | 3.2 MB | 4,165 | 2 | 3 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_4.png" width="120"> | reflex 4 | [`reflex_4.glb`](optics/reflex_4.glb) | 10.5 MB | 4,857 | 3 | 4 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_5.png" width="120"> | reflex 5 | [`reflex_5.glb`](optics/reflex_5.glb) | 5.2 MB | 4,453 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_6.png" width="120"> | reflex 6 | [`reflex_6.glb`](optics/reflex_6.glb) | 4.8 MB | 6,194 | 3 | 6 | ✓ | `tag_reflex` |
| <img src="previews/optics__reflex_7.png" width="120"> | reflex 7 | [`reflex_7.glb`](optics/reflex_7.glb) | 7.9 MB | 8,626 | 2 | 3 | ✓ | `tag_reflex` |
| <img src="previews/optics__schlager_3_4x.png" width="120"> | Schlager 3.4x | [`schlager_3_4x.glb`](optics/schlager_3_4x.glb) | 8.7 MB | 6,552 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__schlager_night_view.png" width="120"> | Schlager Night View | [`schlager_night_view.glb`](optics/schlager_night_view.glb) | 9.6 MB | 11,107 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__scope1.png" width="120"> | scope1 | [`scope1.glb`](optics/scope1.glb) | 9.7 MB | 11,671 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope3.png" width="120"> | scope3 | [`scope3.glb`](optics/scope3.glb) | 9.2 MB | 6,804 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope4.png" width="120"> | scope4 | [`scope4.glb`](optics/scope4.glb) | 10.5 MB | 17,508 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope5.png" width="120"> | scope5 | [`scope5.glb`](optics/scope5.glb) | 11.4 MB | 12,041 | 4 | 9 | ✓ | `tag_scope` |
| <img src="previews/optics__scope6.png" width="120"> | scope6 | [`scope6.glb`](optics/scope6.glb) | 9.9 MB | 7,410 | 3 | 6 | ✓ | `tag_scope` |
| <img src="previews/optics__scope7.png" width="120"> | scope7 | [`scope7.glb`](optics/scope7.glb) | 6.5 MB | 22,387 | 3 | 6 | ✓ | `tag_scope` |
| <img src="previews/optics__scope8.png" width="120"> | scope8 | [`scope8.glb`](optics/scope8.glb) | 1.3 MB | 9,656 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope9.png" width="120"> | scope9 | [`scope9.glb`](optics/scope9.glb) | 5.2 MB | 11,622 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope10.png" width="120"> | scope10 | [`scope10.glb`](optics/scope10.glb) | 4.3 MB | 15,844 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope11.png" width="120"> | scope11 | [`scope11.glb`](optics/scope11.glb) | 10.6 MB | 12,096 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scope_therm1.png" width="120"> | scope therm1 | [`scope_therm1.glb`](optics/scope_therm1.glb) | 8.1 MB | 9,903 | 2 | 3 | ✓ | `tag_scope` |
| <img src="previews/optics__scpe2.png" width="120"> | scpe2 | [`scpe2.glb`](optics/scpe2.glb) | 6.2 MB | 11,620 | 3 | 6 | ✓ | `tag_scope` |
| <img src="previews/optics__sns_therm_scope1.png" width="120"> | sns therm scope1 | [`sns_therm_scope1.glb`](optics/sns_therm_scope1.glb) | 10.3 MB | 15,785 | 3 | 6 | ✓ | `tag_scope` |
| <img src="previews/optics__sz_aggressor_ir_optic.png" width="120"> | SZ Aggressor-IR Optic | [`sz_aggressor_ir_optic.glb`](optics/sz_aggressor_ir_optic.glb) | 8.8 MB | 12,425 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__sz_bullseye_optic.png" width="120"> | SZ Bullseye Optic | [`sz_bullseye_optic.glb`](optics/sz_bullseye_optic.glb) | 4.5 MB | 10,135 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__sz_lonewolf_optic.png" width="120"> | SZ Lonewolf Optic | [`sz_lonewolf_optic.glb`](optics/sz_lonewolf_optic.glb) | 5.1 MB | 6,033 | 2 | 3 | ✓ | `tag_holo` |
| <img src="previews/optics__teplo_op3_scope.png" width="120"> | Teplo-op3 Scope | [`teplo_op3_scope.glb`](optics/teplo_op3_scope.glb) | 9.2 MB | 9,935 | 2 | 3 | ✓ | – |
| <img src="previews/optics__vlk_4_0_optic.png" width="120"> | VLK 4.0 Optic | [`vlk_4_0_optic.glb`](optics/vlk_4_0_optic.glb) | 2.9 MB | 6,974 | 2 | 3 | ✓ | `tag_acog_2` |
| <img src="previews/optics__vx350_thermal_optic.png" width="120"> | VX350 Thermal Optic | [`vx350_thermal_optic.glb`](optics/vx350_thermal_optic.glb) | 4.5 MB | 9,018 | 3 | 5 | ✓ | `tag_acog_2` |

</details>

<details><summary><b>Muzzles</b> (95): compensators, flash hiders, suppressors, shotgun chokes</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/muzzles__comp2.png" width="120"> | comp2 | [`comp2.glb`](muzzles/comp2.glb) | 0.7 MB | 2,276 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp3.png" width="120"> | comp3 | [`comp3.glb`](muzzles/comp3.glb) | 0.8 MB | 2,342 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp4.png" width="120"> | comp4 | [`comp4.glb`](muzzles/comp4.glb) | 0.8 MB | 3,172 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp5.png" width="120"> | comp5 | [`comp5.glb`](muzzles/comp5.glb) | 0.7 MB | 3,362 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp6.png" width="120"> | comp6 | [`comp6.glb`](muzzles/comp6.glb) | 0.7 MB | 2,034 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp7.png" width="120"> | comp7 | [`comp7.glb`](muzzles/comp7.glb) | 0.7 MB | 1,990 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp8.png" width="120"> | comp8 | [`comp8.glb`](muzzles/comp8.glb) | 0.7 MB | 860 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp9.png" width="120"> | comp9 | [`comp9.glb`](muzzles/comp9.glb) | 0.7 MB | 1,112 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp10.png" width="120"> | comp10 | [`comp10.glb`](muzzles/comp10.glb) | 0.8 MB | 1,880 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp11.png" width="120"> | comp11 | [`comp11.glb`](muzzles/comp11.glb) | 0.7 MB | 1,578 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp12.png" width="120"> | comp12 | [`comp12.glb`](muzzles/comp12.glb) | 0.9 MB | 2,120 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp13.png" width="120"> | comp13 | [`comp13.glb`](muzzles/comp13.glb) | 0.7 MB | 2,114 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp14.png" width="120"> | comp14 | [`comp14.glb`](muzzles/comp14.glb) | 0.7 MB | 846 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp15.png" width="120"> | comp15 | [`comp15.glb`](muzzles/comp15.glb) | 1.2 MB | 1,016 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp16.png" width="120"> | comp16 | [`comp16.glb`](muzzles/comp16.glb) | 0.3 MB | 1,076 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp17.png" width="120"> | comp17 | [`comp17.glb`](muzzles/comp17.glb) | 2.5 MB | 2,160 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp18.png" width="120"> | comp18 | [`comp18.glb`](muzzles/comp18.glb) | 0.6 MB | 1,742 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp19.png" width="120"> | comp19 | [`comp19.glb`](muzzles/comp19.glb) | 0.5 MB | 762 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp20.png" width="120"> | comp20 | [`comp20.glb`](muzzles/comp20.glb) | 0.7 MB | 1,472 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp21.png" width="120"> | comp21 | [`comp21.glb`](muzzles/comp21.glb) | 0.7 MB | 1,620 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp22.png" width="120"> | comp22 | [`comp22.glb`](muzzles/comp22.glb) | 0.6 MB | 1,324 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp23.png" width="120"> | comp23 | [`comp23.glb`](muzzles/comp23.glb) | 0.7 MB | 2,114 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp24.png" width="120"> | comp24 | [`comp24.glb`](muzzles/comp24.glb) | 0.7 MB | 2,012 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp25.png" width="120"> | comp25 | [`comp25.glb`](muzzles/comp25.glb) | 1.5 MB | 3,734 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp26.png" width="120"> | comp26 | [`comp26.glb`](muzzles/comp26.glb) | 0.8 MB | 2,982 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp27.png" width="120"> | comp27 | [`comp27.glb`](muzzles/comp27.glb) | 0.7 MB | 2,220 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp28.png" width="120"> | comp28 | [`comp28.glb`](muzzles/comp28.glb) | 2.1 MB | 2,602 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp29.png" width="120"> | comp29 | [`comp29.glb`](muzzles/comp29.glb) | 0.8 MB | 2,058 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp30.png" width="120"> | comp30 | [`comp30.glb`](muzzles/comp30.glb) | 0.7 MB | 2,190 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp31.png" width="120"> | comp31 | [`comp31.glb`](muzzles/comp31.glb) | 0.8 MB | 1,632 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp32.png" width="120"> | comp32 | [`comp32.glb`](muzzles/comp32.glb) | 0.7 MB | 1,916 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp33.png" width="120"> | comp33 | [`comp33.glb`](muzzles/comp33.glb) | 0.6 MB | 1,258 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp34.png" width="120"> | comp34 | [`comp34.glb`](muzzles/comp34.glb) | 0.7 MB | 1,530 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp35.png" width="120"> | comp35 | [`comp35.glb`](muzzles/comp35.glb) | 0.6 MB | 510 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp36.png" width="120"> | comp36 | [`comp36.glb`](muzzles/comp36.glb) | 2.4 MB | 1,462 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp37.png" width="120"> | comp37 | [`comp37.glb`](muzzles/comp37.glb) | 0.6 MB | 3,764 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp38.png" width="120"> | comp38 | [`comp38.glb`](muzzles/comp38.glb) | 0.4 MB | 1,198 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__comp_1.png" width="120"> | comp 1 | [`comp_1.glb`](muzzles/comp_1.glb) | 0.6 MB | 1,550 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__flash1.png" width="120"> | flash1 | [`flash1.glb`](muzzles/flash1.glb) | 0.8 MB | 1,810 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash2.png" width="120"> | flash2 | [`flash2.glb`](muzzles/flash2.glb) | 0.7 MB | 1,463 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash3.png" width="120"> | flash3 | [`flash3.glb`](muzzles/flash3.glb) | 0.7 MB | 1,332 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash4.png" width="120"> | flash4 | [`flash4.glb`](muzzles/flash4.glb) | 0.8 MB | 2,002 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash5.png" width="120"> | flash5 | [`flash5.glb`](muzzles/flash5.glb) | 0.6 MB | 1,090 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash6.png" width="120"> | flash6 | [`flash6.glb`](muzzles/flash6.glb) | 0.7 MB | 2,476 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash7.png" width="120"> | flash7 | [`flash7.glb`](muzzles/flash7.glb) | 0.5 MB | 1,288 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash8.png" width="120"> | flash8 | [`flash8.glb`](muzzles/flash8.glb) | 0.6 MB | 1,392 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash9.png" width="120"> | flash9 | [`flash9.glb`](muzzles/flash9.glb) | 0.7 MB | 1,742 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash10.png" width="120"> | flash10 | [`flash10.glb`](muzzles/flash10.glb) | 0.8 MB | 2,056 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash11.png" width="120"> | flash11 | [`flash11.glb`](muzzles/flash11.glb) | 0.7 MB | 1,984 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash12.png" width="120"> | flash12 | [`flash12.glb`](muzzles/flash12.glb) | 0.6 MB | 994 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash13.png" width="120"> | flash13 | [`flash13.glb`](muzzles/flash13.glb) | 1.0 MB | 3,388 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash14.png" width="120"> | flash14 | [`flash14.glb`](muzzles/flash14.glb) | 0.6 MB | 1,397 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash15.png" width="120"> | flash15 | [`flash15.glb`](muzzles/flash15.glb) | 0.7 MB | 1,660 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash16.png" width="120"> | flash16 | [`flash16.glb`](muzzles/flash16.glb) | 1.4 MB | 3,912 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash17.png" width="120"> | flash17 | [`flash17.glb`](muzzles/flash17.glb) | 0.9 MB | 2,752 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash18.png" width="120"> | flash18 | [`flash18.glb`](muzzles/flash18.glb) | 0.7 MB | 2,940 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__flash19.png" width="120"> | flash19 | [`flash19.glb`](muzzles/flash19.glb) | 1.3 MB | 2,641 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__shotgun_choke3.png" width="120"> | shotgun choke3 | [`shotgun_choke3.glb`](muzzles/shotgun_choke3.glb) | 0.5 MB | 642 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__shotgun_choke_1.png" width="120"> | shotgun choke 1 | [`shotgun_choke_1.glb`](muzzles/shotgun_choke_1.glb) | 0.5 MB | 616 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__shotgun_choke_2.png" width="120"> | shotgun choke 2 | [`shotgun_choke_2.glb`](muzzles/shotgun_choke_2.glb) | 0.5 MB | 616 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__shotgun_choke_4.png" width="120"> | shotgun choke 4 | [`shotgun_choke_4.glb`](muzzles/shotgun_choke_4.glb) | 0.5 MB | 652 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/muzzles__silencer1.png" width="120"> | silencer1 | [`silencer1.glb`](muzzles/silencer1.glb) | 2.3 MB | 856 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sub3.png" width="120"> | sub3 | [`sub3.glb`](muzzles/sub3.glb) | 2.1 MB | 2,535 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup2.png" width="120"> | sup2 | [`sup2.glb`](muzzles/sup2.glb) | 2.3 MB | 4,663 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup4.png" width="120"> | sup4 | [`sup4.glb`](muzzles/sup4.glb) | 1.4 MB | 4,876 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup6.png" width="120"> | sup6 | [`sup6.glb`](muzzles/sup6.glb) | 2.1 MB | 1,892 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup7.png" width="120"> | sup7 | [`sup7.glb`](muzzles/sup7.glb) | 2.7 MB | 4,128 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup8.png" width="120"> | sup8 | [`sup8.glb`](muzzles/sup8.glb) | 2.5 MB | 2,516 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup9.png" width="120"> | sup9 | [`sup9.glb`](muzzles/sup9.glb) | 2.3 MB | 2,420 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup10.png" width="120"> | sup10 | [`sup10.glb`](muzzles/sup10.glb) | 1.7 MB | 2,454 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup11.png" width="120"> | sup11 | [`sup11.glb`](muzzles/sup11.glb) | 2.7 MB | 3,008 | 1 | 3 | – | `tag_flash_silenced` |
| <img src="previews/muzzles__sup12.png" width="120"> | sup12 | [`sup12.glb`](muzzles/sup12.glb) | 4.2 MB | 2,409 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup13.png" width="120"> | sup13 | [`sup13.glb`](muzzles/sup13.glb) | 3.8 MB | 3,369 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup14.png" width="120"> | sup14 | [`sup14.glb`](muzzles/sup14.glb) | 2.0 MB | 4,883 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup15.png" width="120"> | sup15 | [`sup15.glb`](muzzles/sup15.glb) | 9.6 MB | 12,515 | 2 | 6 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup16.png" width="120"> | sup16 | [`sup16.glb`](muzzles/sup16.glb) | 0.9 MB | 1,285 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup17.png" width="120"> | sup17 | [`sup17.glb`](muzzles/sup17.glb) | 2.1 MB | 2,754 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup18.png" width="120"> | sup18 | [`sup18.glb`](muzzles/sup18.glb) | 2.5 MB | 5,120 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup19.png" width="120"> | sup19 | [`sup19.glb`](muzzles/sup19.glb) | 2.4 MB | 3,486 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup20.png" width="120"> | sup20 | [`sup20.glb`](muzzles/sup20.glb) | 2.3 MB | 3,553 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup21.png" width="120"> | sup21 | [`sup21.glb`](muzzles/sup21.glb) | 1.6 MB | 2,839 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup22.png" width="120"> | sup22 | [`sup22.glb`](muzzles/sup22.glb) | 1.6 MB | 2,329 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup23.png" width="120"> | sup23 | [`sup23.glb`](muzzles/sup23.glb) | 0.8 MB | 2,909 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup24.png" width="120"> | sup24 | [`sup24.glb`](muzzles/sup24.glb) | 0.8 MB | 5,776 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup25.png" width="120"> | sup25 | [`sup25.glb`](muzzles/sup25.glb) | 2.3 MB | 3,868 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup26.png" width="120"> | sup26 | [`sup26.glb`](muzzles/sup26.glb) | 1.6 MB | 1,470 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup27.png" width="120"> | sup27 | [`sup27.glb`](muzzles/sup27.glb) | 1.7 MB | 3,135 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup28.png" width="120"> | sup28 | [`sup28.glb`](muzzles/sup28.glb) | 2.2 MB | 4,097 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup29.png" width="120"> | sup29 | [`sup29.glb`](muzzles/sup29.glb) | 2.1 MB | 2,142 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup30.png" width="120"> | sup30 | [`sup30.glb`](muzzles/sup30.glb) | 2.2 MB | 2,892 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup31.png" width="120"> | sup31 | [`sup31.glb`](muzzles/sup31.glb) | 4.8 MB | 4,955 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup32.png" width="120"> | sup32 | [`sup32.glb`](muzzles/sup32.glb) | 1.7 MB | 9,876 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup33.png" width="120"> | sup33 | [`sup33.glb`](muzzles/sup33.glb) | 0.4 MB | 2,914 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup34.png" width="120"> | sup34 | [`sup34.glb`](muzzles/sup34.glb) | 0.4 MB | 2,065 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/muzzles__sup35.png" width="120"> | sup35 | [`sup35.glb`](muzzles/sup35.glb) | 0.5 MB | 1,942 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |

</details>

<details><summary><b>Magazines</b> (40): extended and drum magazines</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/magazines__50xs_xmag.png" width="120"> | 50xs xmag | [`50xs_xmag.glb`](magazines/50xs_xmag.glb) | 3.4 MB | 5,409 | 3 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__basp_drummag.png" width="120"> | basp drummag | [`basp_drummag.glb`](magazines/basp_drummag.glb) | 6.5 MB | 6,383 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__bryson_890_xmag.png" width="120"> | bryson 890 xmag | [`bryson_890_xmag.glb`](magazines/bryson_890_xmag.glb) | 3.2 MB | 4,624 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__chimera_xmag.png" width="120"> | chimera xmag | [`chimera_xmag.glb`](magazines/chimera_xmag.glb) | 7.1 MB | 7,001 | 3 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__ebr_xmag.png" width="120"> | EBR xmag | [`ebr_xmag.glb`](magazines/ebr_xmag.glb) | 1.1 MB | 1,780 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__fennec45_drum.png" width="120"> | fennec45 drum | [`fennec45_drum.glb`](magazines/fennec45_drum.glb) | 5.9 MB | 8,909 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__ftac_xmag.png" width="120"> | ftac xmag | [`ftac_xmag.glb`](magazines/ftac_xmag.glb) | 3.1 MB | 4,656 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__icarus_xmag.png" width="120"> | icarus xmag | [`icarus_xmag.glb`](magazines/icarus_xmag.glb) | 6.3 MB | 10,308 | 3 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__kastov545_xmag.png" width="120"> | kastov545 xmag | [`kastov545_xmag.glb`](magazines/kastov545_xmag.glb) | 5.5 MB | 3,441 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__kastov762_xmag.png" width="120"> | kastov762 xmag | [`kastov762_xmag.glb`](magazines/kastov762_xmag.glb) | 6.2 MB | 3,579 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lachman556_drummag.png" width="120"> | lachman556 drummag | [`lachman556_drummag.glb`](magazines/lachman556_drummag.glb) | 5.9 MB | 3,274 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lachman762_drummag.png" width="120"> | lachman762 drummag | [`lachman762_drummag.glb`](magazines/lachman762_drummag.glb) | 8.2 MB | 7,101 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lachman_556_xmag.png" width="120"> | lachman 556 xmag | [`lachman_556_xmag.glb`](magazines/lachman_556_xmag.glb) | 4.6 MB | 2,836 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lachman_762_xmag.png" width="120"> | lachman 762 xmag | [`lachman_762_xmag.glb`](magazines/lachman_762_xmag.glb) | 5.5 MB | 3,245 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lap_300_xmag.png" width="120"> | LAP 300 xmag | [`lap_300_xmag.glb`](magazines/lap_300_xmag.glb) | 3.0 MB | 2,989 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__lms_xmag.png" width="120"> | lms xmag | [`lms_xmag.glb`](magazines/lms_xmag.glb) | 2.6 MB | 2,570 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__m4_xmag.png" width="120"> | m4 xmag | [`m4_xmag.glb`](magazines/m4_xmag.glb) | 3.1 MB | 3,933 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__m13b_xmag.png" width="120"> | m13b xmag | [`m13b_xmag.glb`](magazines/m13b_xmag.glb) | 7.1 MB | 6,519 | 3 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__mcpr3000_xmag.png" width="120"> | mcpr3000 xmag | [`mcpr3000_xmag.glb`](magazines/mcpr3000_xmag.glb) | 1.2 MB | 2,078 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__minibak_xmag.png" width="120"> | minibak xmag | [`minibak_xmag.glb`](magazines/minibak_xmag.glb) | 11.1 MB | 6,856 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__mp5_drummag.png" width="120"> | mp5 drummag | [`mp5_drummag.glb`](magazines/mp5_drummag.glb) | 5.5 MB | 6,048 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__mp5_xmag.png" width="120"> | mp5 xmag | [`mp5_xmag.glb`](magazines/mp5_xmag.glb) | 2.4 MB | 2,431 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__mx9_xmag.png" width="120"> | mx9 xmag | [`mx9_xmag.glb`](magazines/mx9_xmag.glb) | 2.5 MB | 4,046 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__p890_xmag.png" width="120"> | p890 xmag | [`p890_xmag.glb`](magazines/p890_xmag.glb) | 2.6 MB | 3,947 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__raal_mg_xmag.png" width="120"> | raal mg xmag | [`raal_mg_xmag.glb`](magazines/raal_mg_xmag.glb) | 2.6 MB | 13,606 | 3 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__raap_xmag.png" width="120"> | raap xmag | [`raap_xmag.glb`](magazines/raap_xmag.glb) | 9.8 MB | 7,349 | 4 | 12 | – | `tag_mag_attach` |
| <img src="previews/magazines__rpk_xmag.png" width="120"> | rpk xmag | [`rpk_xmag.glb`](magazines/rpk_xmag.glb) | 5.6 MB | 6,998 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__signal_50_xmag.png" width="120"> | signal 50 xmag | [`signal_50_xmag.glb`](magazines/signal_50_xmag.glb) | 2.9 MB | 2,183 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__so14_drummag.png" width="120"> | so14 drummag | [`so14_drummag.glb`](magazines/so14_drummag.glb) | 4.3 MB | 6,572 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__so14_xmag.png" width="120"> | so14 xmag | [`so14_xmag.glb`](magazines/so14_xmag.glb) | 3.0 MB | 2,137 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__stb_xmag.png" width="120"> | STB xmag | [`stb_xmag.glb`](magazines/stb_xmag.glb) | 10.5 MB | 13,052 | 4 | 9 | – | `tag_mag_attach` |
| <img src="previews/magazines__taq56_xmag.png" width="120"> | taq56 xmag | [`taq56_xmag.glb`](magazines/taq56_xmag.glb) | 3.3 MB | 4,786 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__taqm_xmag.png" width="120"> | taqm xmag | [`taqm_xmag.glb`](magazines/taqm_xmag.glb) | 1.6 MB | 3,073 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__taqv_drummag.png" width="120"> | taqv drummag | [`taqv_drummag.glb`](magazines/taqv_drummag.glb) | 5.3 MB | 4,324 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__taqv_xmag.png" width="120"> | taqv xmag | [`taqv_xmag.glb`](magazines/taqv_xmag.glb) | 3.1 MB | 2,918 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__vaznev9k_xmag.png" width="120"> | vaznev9k xmag | [`vaznev9k_xmag.glb`](magazines/vaznev9k_xmag.glb) | 11.7 MB | 3,226 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__vel46_xmag.png" width="120"> | vel46 xmag | [`vel46_xmag.glb`](magazines/vel46_xmag.glb) | 5.7 MB | 4,650 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__victus_xmag.png" width="120"> | Victus xmag | [`victus_xmag.glb`](magazines/victus_xmag.glb) | 1.5 MB | 4,198 | 3 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__x12_drummag.png" width="120"> | x12 drummag | [`x12_drummag.glb`](magazines/x12_drummag.glb) | 11.0 MB | 5,238 | 2 | 6 | – | `tag_mag_attach` |
| <img src="previews/magazines__x12_xmag.png" width="120"> | x12 xmag | [`x12_xmag.glb`](magazines/x12_xmag.glb) | 2.6 MB | 2,640 | 2 | 6 | – | `tag_mag_attach` |

</details>

<details><summary><b>Lasers & lights</b> (30): lasers, laser mounts, flashlights</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/lasers_lights__flashlight_1.png" width="120"> | flashlight 1 | [`flashlight_1.glb`](lasers_lights/flashlight_1.glb) | 2.7 MB | 6,661 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__flashlight_2.png" width="120"> | flashlight 2 | [`flashlight_2.glb`](lasers_lights/flashlight_2.glb) | 2.7 MB | 3,411 | 2 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__flashlight_mounted2.png" width="120"> | flashlight mounted2 | [`flashlight_mounted2.glb`](lasers_lights/flashlight_mounted2.glb) | 2.1 MB | 2,575 | 2 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__flashlight_mounted.png" width="120"> | flashlight mounted | [`flashlight_mounted.glb`](lasers_lights/flashlight_mounted.glb) | 2.1 MB | 2,473 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser1.png" width="120"> | laser1 | [`laser1.glb`](lasers_lights/laser1.glb) | 2.5 MB | 4,434 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser2.png" width="120"> | laser2 | [`laser2.glb`](lasers_lights/laser2.glb) | 1.5 MB | 4,616 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser3.png" width="120"> | laser3 | [`laser3.glb`](lasers_lights/laser3.glb) | 0.8 MB | 3,750 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser4.png" width="120"> | laser4 | [`laser4.glb`](lasers_lights/laser4.glb) | 2.7 MB | 4,488 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser5.png" width="120"> | laser5 | [`laser5.glb`](lasers_lights/laser5.glb) | 2.2 MB | 3,750 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser6.png" width="120"> | laser6 | [`laser6.glb`](lasers_lights/laser6.glb) | 2.7 MB | 5,068 | 2 | 5 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser7.png" width="120"> | laser7 | [`laser7.glb`](lasers_lights/laser7.glb) | 2.3 MB | 5,878 | 2 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser8.png" width="120"> | laser8 | [`laser8.glb`](lasers_lights/laser8.glb) | 2.2 MB | 7,785 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser9.png" width="120"> | laser9 | [`laser9.glb`](lasers_lights/laser9.glb) | 2.4 MB | 4,245 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser10.png" width="120"> | laser10 | [`laser10.glb`](lasers_lights/laser10.glb) | 3.1 MB | 6,734 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser11.png" width="120"> | laser11 | [`laser11.glb`](lasers_lights/laser11.glb) | 2.6 MB | 4,238 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser12.png" width="120"> | laser12 | [`laser12.glb`](lasers_lights/laser12.glb) | 2.4 MB | 3,816 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser13.png" width="120"> | laser13 | [`laser13.glb`](lasers_lights/laser13.glb) | 3.1 MB | 6,135 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser14.png" width="120"> | laser14 | [`laser14.glb`](lasers_lights/laser14.glb) | 2.7 MB | 5,876 | 2 | 5 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__laser15.png" width="120"> | laser15 | [`laser15.glb`](lasers_lights/laser15.glb) | 2.8 MB | 5,068 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount1.png" width="120"> | lasermount1 | [`lasermount1.glb`](lasers_lights/lasermount1.glb) | 2.5 MB | 3,279 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount2.png" width="120"> | lasermount2 | [`lasermount2.glb`](lasers_lights/lasermount2.glb) | 2.8 MB | 2,520 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount3.png" width="120"> | lasermount3 | [`lasermount3.glb`](lasers_lights/lasermount3.glb) | 2.2 MB | 4,507 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount4.png" width="120"> | lasermount4 | [`lasermount4.glb`](lasers_lights/lasermount4.glb) | 2.2 MB | 5,909 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount5.png" width="120"> | lasermount5 | [`lasermount5.glb`](lasers_lights/lasermount5.glb) | 2.1 MB | 4,558 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount6.png" width="120"> | lasermount6 | [`lasermount6.glb`](lasers_lights/lasermount6.glb) | 2.6 MB | 3,988 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount7.png" width="120"> | lasermount7 | [`lasermount7.glb`](lasers_lights/lasermount7.glb) | 2.2 MB | 4,786 | 1 | 3 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount8.png" width="120"> | lasermount8 | [`lasermount8.glb`](lasers_lights/lasermount8.glb) | 2.3 MB | 5,501 | 2 | 5 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__lasermount9.png" width="120"> | lasermount9 | [`lasermount9.glb`](lasers_lights/lasermount9.glb) | 2.4 MB | 4,282 | 2 | 5 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__psflashlight2.png" width="120"> | psflashlight2 | [`psflashlight2.glb`](lasers_lights/psflashlight2.glb) | 3.0 MB | 4,801 | 2 | 4 | – | `tag_laser_attach` |
| <img src="previews/lasers_lights__psflashlight.png" width="120"> | psflashlight | [`psflashlight.glb`](lasers_lights/psflashlight.glb) | 0.7 MB | 3,680 | 2 | 4 | – | `tag_laser_attach` |

</details>

<details><summary><b>Underbarrel</b> (24): angled and vertical grips, bipods</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/underbarrel__bipod3.png" width="120"> | bipod3 | [`bipod3.glb`](underbarrel/bipod3.glb) | 2.2 MB | 5,116 | 1 | 3 | – | `tag_bipod_attach` |
| <img src="previews/underbarrel__bipod_1.png" width="120"> | bipod 1 | [`bipod_1.glb`](underbarrel/bipod_1.glb) | 2.8 MB | 5,811 | 1 | 3 | – | `tag_bipod_attach` |
| <img src="previews/underbarrel__bipod_2.png" width="120"> | bipod 2 | [`bipod_2.glb`](underbarrel/bipod_2.glb) | 2.8 MB | 3,852 | 1 | 3 | – | `tag_bipod_attach` |
| <img src="previews/underbarrel__gripang1.png" width="120"> | gripang1 | [`gripang1.glb`](underbarrel/gripang1.glb) | 2.6 MB | 2,692 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang2.png" width="120"> | gripang2 | [`gripang2.glb`](underbarrel/gripang2.glb) | 3.1 MB | 2,658 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang3.png" width="120"> | gripang3 | [`gripang3.glb`](underbarrel/gripang3.glb) | 2.5 MB | 2,966 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang4.png" width="120"> | gripang4 | [`gripang4.glb`](underbarrel/gripang4.glb) | 1.9 MB | 1,794 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang5.png" width="120"> | gripang5 | [`gripang5.glb`](underbarrel/gripang5.glb) | 3.0 MB | 2,659 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang6.png" width="120"> | gripang6 | [`gripang6.glb`](underbarrel/gripang6.glb) | 2.7 MB | 3,741 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripang7.png" width="120"> | gripang7 | [`gripang7.glb`](underbarrel/gripang7.glb) | 1.3 MB | 2,052 | 1 | 3 | – | `tag_grip_attach` |
| <img src="previews/underbarrel__gripbipod.png" width="120"> | gripbipod | [`gripbipod.glb`](underbarrel/gripbipod.glb) | 0.9 MB | 4,753 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripvert2.png" width="120"> | gripvert2 | [`gripvert2.glb`](underbarrel/gripvert2.glb) | 2.9 MB | 2,066 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripvert3.png" width="120"> | gripvert3 | [`gripvert3.glb`](underbarrel/gripvert3.glb) | 2.9 MB | 2,107 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripvert4.png" width="120"> | gripvert4 | [`gripvert4.glb`](underbarrel/gripvert4.glb) | 2.2 MB | 2,361 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripvert5.png" width="120"> | gripvert5 | [`gripvert5.glb`](underbarrel/gripvert5.glb) | 2.3 MB | 1,829 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts1.png" width="120"> | gripverts1 | [`gripverts1.glb`](underbarrel/gripverts1.glb) | 3.0 MB | 2,766 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts2.png" width="120"> | gripverts2 | [`gripverts2.glb`](underbarrel/gripverts2.glb) | 2.9 MB | 1,948 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts3.png" width="120"> | gripverts3 | [`gripverts3.glb`](underbarrel/gripverts3.glb) | 2.5 MB | 2,364 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts4.png" width="120"> | gripverts4 | [`gripverts4.glb`](underbarrel/gripverts4.glb) | 2.6 MB | 2,873 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts5.png" width="120"> | gripverts5 | [`gripverts5.glb`](underbarrel/gripverts5.glb) | 2.9 MB | 3,153 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts6.png" width="120"> | gripverts6 | [`gripverts6.glb`](underbarrel/gripverts6.glb) | 2.3 MB | 3,674 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__gripverts7.png" width="120"> | gripverts7 | [`gripverts7.glb`](underbarrel/gripverts7.glb) | 2.4 MB | 3,157 | 1 | 3 | – | `tag_folding_grip` |
| <img src="previews/underbarrel__harbinger_d20.png" width="120"> | Harbinger d20 | [`harbinger_d20.glb`](underbarrel/harbinger_d20.glb) | 6.8 MB | 7,146 | 1 | 3 | – | `tag_flash_silenced`, `tag_silencer` |
| <img src="previews/underbarrel__merc_foregrip.png" width="120"> | Merc Foregrip | [`merc_foregrip.glb`](underbarrel/merc_foregrip.glb) | 2.5 MB | 2,904 | 1 | 3 | – | `tag_folding_grip` |

</details>

<details><summary><b>Melee</b> (9): striking / melee muzzle brakes</summary>

| Preview | Name in source library | File | Size | Triangles | Materials | Textures | Lens | Mount tag |
|---|---|---|---:|---:|---:|---:|:-:|---|
| <img src="previews/melee__melee1.png" width="120"> | melee1 | [`melee1.glb`](melee/melee1.glb) | 0.7 MB | 1,854 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee2.png" width="120"> | melee2 | [`melee2.glb`](melee/melee2.glb) | 0.7 MB | 1,182 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee3.png" width="120"> | melee3 | [`melee3.glb`](melee/melee3.glb) | 0.7 MB | 1,312 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee4.png" width="120"> | melee4 | [`melee4.glb`](melee/melee4.glb) | 0.6 MB | 1,096 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee5.png" width="120"> | melee5 | [`melee5.glb`](melee/melee5.glb) | 0.7 MB | 1,122 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee6.png" width="120"> | melee6 | [`melee6.glb`](melee/melee6.glb) | 0.7 MB | 1,924 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee7.png" width="120"> | melee7 | [`melee7.glb`](melee/melee7.glb) | 1.4 MB | 1,750 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee8.png" width="120"> | melee8 | [`melee8.glb`](melee/melee8.glb) | 0.8 MB | 1,662 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |
| <img src="previews/melee__melee9.png" width="120"> | melee9 | [`melee9.glb`](melee/melee9.glb) | 0.7 MB | 1,217 | 1 | 3 | – | `tag_flash_muzzle`, `tag_silencer` |

</details>

## Verification

| Check | Result |
|---|---|
| KTX2 vs pre-compression export (hierarchy, skins, vertices, indices) | 250/250 identical, transforms within 1e-4 ([`ktx2_verification.txt`](ktx2_verification.txt)) |
| Every texture is KTX2 | 1,008/1,008 |
| three.js load test with GPU transcoding | All files load; every texture is a compressed GPU texture |

## Tools

[`../tools/export_attachments.py`](../tools/export_attachments.py) (Blender exporter and material baker), then [`../tools/ktx2_pack.mjs`](../tools/ktx2_pack.mjs) and [`../tools/verify_pack.mjs`](../tools/verify_pack.mjs). The tables are generated by [`../tools/build_readme.py`](../tools/build_readme.py).

Unofficial fan conversion. Call of Duty assets belong to their respective rights holders; no license is granted.
