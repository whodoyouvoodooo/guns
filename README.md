# ARC9 COD2019 GLB conversions

This repository contains GLB conversions of the weapon and equipment models from the [ARC9 COD2019 pack](https://github.com/Seulyy/ARC9-COD2019).

## Download

Download the full bundle from the [latest GitHub release](https://github.com/whodoyouvoodooo/guns/releases/latest/download/ARC9-COD2019-Weapon-GLBs.zip). The release archive contains 179 GLB files plus a conversion manifest.

## Contents

- 179 GLB models, including first-person `c_` and world `w_` variants.
- 1,663 named animation clips across the exported models.
- 902 embedded images/textures.
- 91 static world-model previews in [`previews/`](previews/), with a [contact sheet](previews/contact-sheet.png).
- A per-model [conversion manifest](conversion_manifest.csv).

The compact animation export keeps primary actions where available, including idle, fire, reload, draw, holster, inspect, melee, jam/unjam, mode changes, and underbarrel actions. Source blend helpers, collision meshes, and secondary reload variants are omitted.

## Visual spot-check

The idle, fire, and reload clips were imported and rendered for one representative shotgun (725), handgun (50GS), rifle (M4A1), SMG (MP5), LMG (Bruen Mk9), and sniper (AX-50). This was a representative check; every clip was not reviewed frame by frame. The static previews show the corresponding world-model GLBs.

Some Source models use separate parts and game-side attachment behavior. Those parts can appear offset in a standalone glTF viewer because the original game runtime logic is not included in GLB.

## Conversion notes and attribution

Source: [Seulyy/ARC9-COD2019](https://github.com/Seulyy/ARC9-COD2019) and its shared weapon assets. The models were converted with Blender and Blender Source Tools, with resolved base-color textures embedded in the GLBs.

The upstream repository has no `LICENSE` file. This repository does not grant a license to the underlying Call of Duty assets; Call of Duty and related names and content belong to their respective rights holders. This is an unofficial fan conversion.
