"""Re-run material baking + Blender export for already-decompiled models.

usage: python rebuild_all.py [--only SUBSTR[,SUBSTR...]] [--workers N] [--no-package]
"""
import csv
import json
import re
import subprocess
import sys
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIPE = ROOT / 'glb_pipeline'
SOURCE_ROOT = PIPE / 'sources'
OUTPUT_ROOT = PIPE / 'converted'
MATERIAL_ROOT = PIPE / 'materials'
LOG_ROOT = PIPE / 'logs'
BLENDER = ROOT / 'blender_runtime' / 'blender-4.5.17-windows-x64' / 'blender.exe'
CONVERTER = ROOT / 'convert_model.py'
MANIFEST_SCRIPT = ROOT / 'make_material_manifest.py'
MAIN_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-main.zip'
SHARED_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-Shared-main.zip'
FINAL_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-Weapon-GLBs.zip'
LOCK = threading.Lock()


def rebuild(row):
    started = time.time()
    source = Path(row['source'])
    model_path = SOURCE_ROOT / row['label'] / source
    qc_path = model_path.parent / (model_path.stem + '_decompiled') / (model_path.stem + '.qc')
    manifest_path = MATERIAL_ROOT / f"{row['label']}_{model_path.stem}.json"
    output_path = OUTPUT_ROOT / row['glb']
    log_path = LOG_ROOT / f"{row['label']}_{model_path.stem}.log"
    zips = [MAIN_ZIP, SHARED_ZIP] if row['label'] == 'main' else [SHARED_ZIP, MAIN_ZIP]
    if not qc_path.is_file():
        raise RuntimeError(f'missing QC for {row["glb"]}')
    tmp_out = output_path.with_suffix('.new.glb')
    with log_path.open('w', encoding='utf-8') as log:
        log.write(f'REBUILD {row["source"]}\n')
        log.flush()
        with LOCK:
            m = subprocess.run([sys.executable, str(MANIFEST_SCRIPT), str(qc_path), str(manifest_path), *map(str, zips)],
                               stdout=log, stderr=subprocess.STDOUT, timeout=900, check=False)
        if m.returncode:
            raise RuntimeError(f'manifest failed for {row["glb"]}; see {log_path}')
        b = subprocess.run([str(BLENDER), '--background', '--factory-startup', '--python', str(CONVERTER), '--',
                            str(qc_path), str(tmp_out), str(manifest_path)],
                           stdout=log, stderr=subprocess.STDOUT, timeout=2400, check=False)
    if b.returncode or not tmp_out.is_file() or tmp_out.stat().st_size < 1000:
        raise RuntimeError(f'Blender failed for {row["glb"]}; see {log_path}')
    tmp_out.replace(output_path)
    text = log_path.read_text(encoding='utf-8', errors='replace')
    sel = re.search(r'SELECTED_CLIPS\s+(\d+)', text)
    tex = re.search(r'MATERIALS\s+\d+\s+TEXTURES\s+(\d+)', text)
    row.update(size_bytes=output_path.stat().st_size, clips=int(sel.group(1)) if sel else 0,
               textures=int(tex.group(1)) if tex else 0, seconds=round(time.time() - started, 1), status='ok', error='')
    return row


def main():
    rows = json.loads((PIPE / 'conversion_manifest.json').read_text(encoding='utf-8'))
    only = None
    if '--only' in sys.argv:
        only = [s.casefold() for s in sys.argv[sys.argv.index('--only') + 1].split(',')]
    workers = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 3
    targets = [r for r in rows if not only or any(s in r['glb'].casefold() for s in only)]
    print(f'REBUILDING {len(targets)} GLBs with {workers} workers', flush=True)
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    failed = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(rebuild, row): row for row in targets}
        for i, fut in enumerate(as_completed(futures), 1):
            row = futures[fut]
            try:
                fut.result()
                print(f'PROGRESS {i}/{len(targets)} ok {row["glb"]} clips={row["clips"]} {row["seconds"]}s', flush=True)
            except Exception as exc:
                row.update(status='error', error=str(exc))
                failed.append(row['glb'])
                print(f'PROGRESS {i}/{len(targets)} FAILED {row["glb"]}: {exc}', flush=True)

    rows.sort(key=lambda r: r['glb'].casefold())
    (PIPE / 'conversion_manifest.json').write_text(json.dumps(rows, indent=2), encoding='utf-8')
    with (PIPE / 'conversion_manifest.csv').open('w', newline='', encoding='utf-8') as f:
        fields = ['source', 'label', 'glb', 'size_bytes', 'clips', 'textures', 'seconds', 'status', 'error']
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
    print(f'FAILED {len(failed)} {failed}', flush=True)
    if '--no-package' in sys.argv:
        return
    good = [r for r in rows if r['status'] == 'ok']
    readme = PIPE / 'README.txt'
    readme.write_text(
        'ARC9 COD2019 GLB weapon models\n'
        f'Models converted: {len(good)}\n'
        f'Named animation clips exported: {sum(r["clips"] for r in good)}\n'
        'c_* = viewmodels (rig + animation clips), w_* = world models.\n'
        'Materials are glTF PBR: opaque base color (Source base-alpha masks are no longer used as opacity),\n'
        'OpenGL-style normal maps, and metallic/roughness derived from the Source phong exponent maps.\n'
        'Only materials flagged $translucent/$additive ($alphatest) in their VMT use BLEND (MASK).\n',
        encoding='utf-8')
    with zipfile.ZipFile(FINAL_ZIP, 'w', compression=zipfile.ZIP_STORED) as zf:
        zf.write(readme, 'README.txt')
        zf.write(PIPE / 'conversion_manifest.csv', 'conversion_manifest.csv')
        for r in good:
            zf.write(OUTPUT_ROOT / r['glb'], r['glb'])
    print(f'PACKAGED {len(good)} GLBs to {FINAL_ZIP}', flush=True)


if __name__ == '__main__':
    main()
