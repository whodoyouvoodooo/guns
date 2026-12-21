// Re-encode every texture of every GLB to KTX2 / Basis UASTC (KHR_texture_basisu).
// Geometry, skins, nodes and animations are passed through untouched.
// usage: node ktx2_pack.mjs IN_DIR OUT_DIR WORKER_INDEX WORKER_COUNT
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { ktx2 } from 'ktx2-encoder/gltf-transform';
import sharp from 'sharp';
import { readdirSync, statSync, existsSync, mkdirSync, renameSync } from 'node:fs';
import { join, dirname } from 'node:path';

const [inDir, outDir, wi = '0', wn = '1'] = process.argv.slice(2);
mkdirSync(outDir, { recursive: true });
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const imageDecoder = async (buffer) => {
  const { data, info } = await sharp(buffer).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  return { data: new Uint8Array(data), width: info.width, height: info.height };
};
// No RDO: it only trades encode time for a smaller download; GPU format/VRAM are the same.
const q = { isUASTC: true, uastcLDRQualityLevel: 2, enableRDO: false, needSupercompression: true,
  generateMipmap: true, imageDecoder, enableDebug: false };

// Silence the encoder's per-slice stdout chatter, keep our own lines.
const realLog = console.log;
console.log = () => {};
const say = (...a) => process.stderr.write(a.join(' ') + '\n');

const files = readdirSync(inDir, { recursive: true }).map((f) => f.replaceAll('\\', '/')).filter((f) => f.endsWith('.glb') && !f.endsWith('.tmp.glb')).sort();
for (let i = 0; i < files.length; i++) {
  if (i % +wn !== +wi) continue;
  const f = files[i], src = join(inDir, f), dst = join(outDir, f);
  mkdirSync(dirname(dst), { recursive: true });
  if (existsSync(dst) && statSync(dst).mtimeMs > statSync(src).mtimeMs) { say('SKIP', f); continue; }
  const t0 = Date.now();
  try {
    const doc = await io.read(src);
    await doc.transform(ktx2({ ...q, slots: /baseColorTexture|emissiveTexture/, isPerceptual: true, isSetKTX2SRGBTransferFunc: true }));
    await doc.transform(ktx2({ ...q, slots: /normalTexture/, isNormalMap: true, isPerceptual: false, isSetKTX2SRGBTransferFunc: false }));
    await doc.transform(ktx2({ ...q, isPerceptual: false, isSetKTX2SRGBTransferFunc: false })); // metallicRoughness + anything left
    const left = doc.getRoot().listTextures().filter((t) => t.getMimeType() !== 'image/ktx2');
    if (left.length) throw new Error(`${left.length} textures not converted`);
    const tmp = dst.replace(/\.glb$/i, '.tmp.glb'); // extension must stay .glb or NodeIO writes .gltf JSON
    await io.write(tmp, doc);
    renameSync(tmp, dst);
    say('OK', f, (statSync(dst).size / 1048576).toFixed(2) + 'MB', ((Date.now() - t0) / 1000).toFixed(1) + 's');
  } catch (e) {
    say('FAIL', f, e.message);
  }
}
say('WORKER_DONE', wi);
