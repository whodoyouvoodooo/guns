// Compare original vs KTX2 GLBs: everything except texture payloads must be identical.
// usage: node verify_pack.mjs ORIG_DIR KTX2_DIR [file ...]
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';

function parseGlb(path) {
  const b = readFileSync(path);
  const jsonLen = b.readUInt32LE(12);
  const json = JSON.parse(b.subarray(20, 20 + jsonLen).toString('utf8'));
  const binStart = 20 + jsonLen + 8;
  const bin = b.subarray(binStart, binStart + b.readUInt32LE(20 + jsonLen));
  return { json, bin };
}
function accessorBytes(g, i) {
  const a = g.json.accessors[i]; if (a.bufferView === undefined) return Buffer.alloc(0);
  const bv = g.json.bufferViews[a.bufferView];
  const comps = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[a.type];
  const size = { 5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4 }[a.componentType];
  const elem = comps * size, stride = bv.byteStride || elem, start = (bv.byteOffset || 0) + (a.byteOffset || 0);
  const out = Buffer.alloc(a.count * elem);
  for (let k = 0; k < a.count; k++) g.bin.copy(out, k * elem, start + k * stride, start + k * stride + elem);
  return out;
}
const h = (buf) => createHash('sha1').update(buf).digest('hex').slice(0, 12);
function fingerprint(g) {
  const j = g.json, acc = (i) => (i === undefined ? null : h(accessorBytes(g, i)));
  return {
    // hierarchy only; transforms are compared with a tolerance below
    nodes: (j.nodes || []).map((n) => [n.name, n.mesh ?? null, n.skin ?? null, n.children || [], n.matrix || null]),
    skins: (j.skins || []).map((s) => [s.joints, s.skeleton, acc(s.inverseBindMatrices)]),
    meshes: (j.meshes || []).map((m) => m.primitives.map((p) => [Object.fromEntries(Object.entries(p.attributes).map(([k, v]) => [k, acc(v)])), acc(p.indices), j.materials?.[p.material]?.name])),
    animations: (j.animations || []).map((a) => [a.name, a.channels.map((c) => [c.target.node, c.target.path, a.samplers[c.sampler].interpolation, acc(a.samplers[c.sampler].input), acc(a.samplers[c.sampler].output)])]),
    materials: (j.materials || []).map((m) => [m.name, m.alphaMode || 'OPAQUE', !!m.doubleSided, !!m.pbrMetallicRoughness?.baseColorTexture, !!m.normalTexture, !!m.pbrMetallicRoughness?.metallicRoughnessTexture]),
  };
}

const [origDir, ktxDir, ...only] = process.argv.slice(2);
const files = only.length ? only : readdirSync(origDir, { recursive: true }).map((f) => f.replaceAll('\\', '/')).filter((f) => f.endsWith('.glb') && !f.endsWith('.tmp.glb')).sort();
let bad = 0, totalAnims = 0;
for (const f of files) {
  if (!existsSync(join(ktxDir, f))) { console.log('MISSING', f); bad++; continue; }
  const A = parseGlb(join(origDir, f)), B = parseGlb(join(ktxDir, f));
  const fa = fingerprint(A), fb = fingerprint(B);
  const diffs = Object.keys(fa).filter((k) => JSON.stringify(fa[k]) !== JSON.stringify(fb[k]));
  // writers drop near-identity TRS values; allow float noise only
  const D = { translation: [0, 0, 0], rotation: [0, 0, 0, 1], scale: [1, 1, 1] };
  let trs = 0;
  (A.json.nodes || []).forEach((x, i) => { const y = B.json.nodes[i] || {};
    for (const k in D) (x[k] || D[k]).forEach((v, c) => { trs = Math.max(trs, Math.abs(v - (y[k] || D[k])[c])); }); });
  if (trs > 1e-4) diffs.push(`trs(${trs})`);
  const imgs = B.json.images || [];
  const nonKtx = imgs.filter((i) => i.mimeType !== 'image/ktx2').length;
  const usesExt = (B.json.extensionsRequired || []).includes('KHR_texture_basisu');
  totalAnims += fb.animations.length;
  const ok = !diffs.length && !nonKtx && (imgs.length === 0 || usesExt);
  if (!ok) bad++;
  console.log(ok ? 'OK  ' : 'BAD ', f, `nodes=${fb.nodes.length} joints=${fb.skins.map((s) => s[0].length).join('/') || 0} meshes=${fb.meshes.length} anims=${fb.animations.length} images=${imgs.length}(ktx2 ${imgs.length - nonKtx})`, diffs.length ? 'DIFF:' + diffs.join(',') : '');
}
console.log(`VERIFIED ${files.length - bad}/${files.length} files, ${totalAnims} animation clips, ${bad} problems`);
process.exitCode = bad ? 1 : 0;
