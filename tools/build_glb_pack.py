import csv
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAIN_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-main.zip'
SHARED_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-Shared-main.zip'
CROWBAR = ROOT / 'CrowbarCommandLineDecomp.exe'
BLENDER = ROOT / 'blender_runtime' / 'blender-4.5.17-windows-x64' / 'blender.exe'
MANIFEST_SCRIPT = ROOT / 'make_material_manifest.py'
BLENDER_SCRIPT = ROOT / 'convert_model.py'
PIPELINE = ROOT / 'glb_pipeline'
SOURCE_ROOT = PIPELINE / 'sources'
OUTPUT_ROOT = PIPELINE / 'converted'
LOG_ROOT = PIPELINE / 'logs'
FINAL_ZIP = ROOT.parent / 'outputs' / 'ARC9-COD2019-Weapon-GLBs.zip'
TEXTURE_LOCK = threading.Lock()


def list_and_extract_models():
    models = []
    sources = [('main', MAIN_ZIP, SHARED_ZIP), ('shared', SHARED_ZIP, MAIN_ZIP)]
    for label, source_zip, other_zip in sources:
        root = SOURCE_ROOT / label
        root.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(source_zip) as zf:
            names = zf.namelist()
            prefix = next(n.split('/', 1)[0] for n in names if '/models/weapons/cod2019/' in n)
            index = {n[len(prefix) + 1:].casefold(): n for n in names if n.startswith(prefix + '/')}
            selected = []
            for name in names:
                relative = name[len(prefix) + 1:] if name.startswith(prefix + '/') else ''
                parts = relative.split('/')
                if len(parts) != 4 or parts[:3] != ['models', 'weapons', 'cod2019']:
                    continue
                file_name = parts[-1]
                if not file_name.lower().endswith('.mdl') or not file_name.lower().startswith(('c_', 'w_')):
                    continue
                if 'hitbox' in file_name.lower():
                    continue
                selected.append((relative, file_name[:-4]))

            for relative, stem in sorted(selected):
                rel_base = relative[:-4]
                companion_keys = [rel_base + '.mdl', rel_base + '.vvd']
                vtx_key = next((key for key in (rel_base + '.dx90.vtx', rel_base + '.dx80.vtx', rel_base + '.sw.vtx', rel_base + '.vtx') if key.casefold() in index), None)
                if vtx_key:
                    companion_keys.append(vtx_key)
                for optional in (rel_base + '.ani', rel_base + '.phy'):
                    if optional.casefold() in index:
                        companion_keys.append(optional)
                for key in companion_keys:
                    entry = index.get(key.casefold())
                    if not entry:
                        continue
                    target = root / key
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(zf.read(entry))
                model_path = root / relative
                if not model_path.exists():
                    continue
                models.append({
                    'label': label,
                    'source_zip': str(source_zip),
                    'other_zip': str(other_zip),
                    'model_path': str(model_path),
                    'stem': stem,
                    'relative': relative,
                    'vtx': vtx_key,
                })
    return models


def convert_one(model):
    label = model['label']
    model_path = Path(model['model_path'])
    decomp_dir = model_path.parent / (model['stem'] + '_decompiled')
    glb_name = f"{label}_{model['stem']}.glb"
    glb_path = OUTPUT_ROOT / glb_name
    manifest_path = PIPELINE / 'materials' / f"{label}_{model['stem']}.json"
    log_path = LOG_ROOT / f"{label}_{model['stem']}.log"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    started = time.time()

    try:
        with log_path.open('w', encoding='utf-8') as log:
            log.write(f"MODEL {model['relative']}\n")
            log.flush()
            decomp = subprocess.run(
                [str(CROWBAR), '-p', str(model_path), '-o', str(decomp_dir)],
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=300,
                check=False,
            )
            qc_path = decomp_dir / (model['stem'] + '.qc')
            if not qc_path.is_file():
                raise RuntimeError(f'Crowbar did not produce QC (exit {decomp.returncode})')

            with TEXTURE_LOCK:
                manifest_run = subprocess.run(
                    [sys.executable, str(MANIFEST_SCRIPT), str(qc_path), str(manifest_path), model['source_zip'], model['other_zip']],
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    timeout=300,
                    check=False,
                )
            if manifest_run.returncode:
                raise RuntimeError(f'material manifest failed with exit {manifest_run.returncode}')

            glb_path.parent.mkdir(parents=True, exist_ok=True)
            blender_run = subprocess.run(
                [str(BLENDER), '--background', '--factory-startup', '--python', str(BLENDER_SCRIPT), '--', str(qc_path), str(glb_path), str(manifest_path)],
                stdout=log,
                stderr=subprocess.STDOUT,
                timeout=1800,
                check=False,
            )
            if blender_run.returncode or not glb_path.is_file() or glb_path.stat().st_size < 1000:
                raise RuntimeError(f'Blender export failed (exit {blender_run.returncode})')

        log_text = log_path.read_text(encoding='utf-8', errors='replace')
        selected_match = re.search(r'SELECTED_CLIPS\s+(\d+)', log_text)
        textures_match = re.search(r'MATERIALS\s+\d+\s+TEXTURES\s+(\d+)', log_text)
        result = {
            'source': model['relative'],
            'label': label,
            'glb': glb_name,
            'size_bytes': glb_path.stat().st_size,
            'clips': int(selected_match.group(1)) if selected_match else 0,
            'textures': int(textures_match.group(1)) if textures_match else 0,
            'seconds': round(time.time() - started, 1),
            'status': 'ok',
            'error': '',
        }
    except Exception as exc:
        result = {
            'source': model['relative'],
            'label': label,
            'glb': glb_name,
            'size_bytes': glb_path.stat().st_size if glb_path.exists() else 0,
            'clips': 0,
            'textures': 0,
            'seconds': round(time.time() - started, 1),
            'status': 'error',
            'error': f'{type(exc).__name__}: {exc}',
        }
        with log_path.open('a', encoding='utf-8') as log:
            log.write('\nPIPELINE_ERROR ' + result['error'] + '\n')
    return result


def write_summary(results):
    summary_csv = PIPELINE / 'conversion_manifest.csv'
    fields = ['source', 'label', 'glb', 'size_bytes', 'clips', 'textures', 'seconds', 'status', 'error']
    with summary_csv.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
    (PIPELINE / 'conversion_manifest.json').write_text(json.dumps(results, indent=2), encoding='utf-8')


def package(results):
    good = [r for r in results if r['status'] == 'ok']
    readme = PIPELINE / 'README.txt'
    total_clips = sum(r['clips'] for r in good)
    readme.write_text(
        'ARC9 COD2019 GLB weapon models\n'
        f'Models converted: {len(good)}\n'
        f'Named animation clips exported: {total_clips}\n'
        'GLBs include the model rig, selected primary weapon actions, and base-color textures where the VMT/VTF sources could be resolved.\n'
        'Source movement blend helpers and secondary reload variants are omitted from this compact animation set.\n'
        'The models are organized by the source pack name in conversion_manifest.csv.\n',
        encoding='utf-8',
    )
    with zipfile.ZipFile(FINAL_ZIP, 'w', compression=zipfile.ZIP_STORED) as zf:
        zf.write(readme, 'README.txt')
        zf.write(PIPELINE / 'conversion_manifest.csv', 'conversion_manifest.csv')
        for result in good:
            glb = OUTPUT_ROOT / result['glb']
            zf.write(glb, result['glb'])
    return len(good)


def main():
    for needed in (MAIN_ZIP, SHARED_ZIP, CROWBAR, BLENDER, MANIFEST_SCRIPT, BLENDER_SCRIPT):
        if not needed.exists():
            raise SystemExit(f'missing required file: {needed}')
    PIPELINE.mkdir(parents=True, exist_ok=True)
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    models = list_and_extract_models()
    limit = None
    workers = min(3, max(1, os.cpu_count() or 2))
    if '--limit' in sys.argv:
        limit = int(sys.argv[sys.argv.index('--limit') + 1])
    if '--workers' in sys.argv:
        workers = max(1, int(sys.argv[sys.argv.index('--workers') + 1]))
    if limit is not None:
        models = models[:limit]
    print(f'Prepared {len(models)} weapon models', flush=True)
    results = []
    completed = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(convert_one, model): model for model in models}
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            completed += 1
            write_summary(results)
            print(f"PROGRESS {completed}/{len(models)} {result['status']} {result['glb']} clips={result['clips']} size={result['size_bytes']}", flush=True)
    results.sort(key=lambda r: r['glb'].casefold())
    write_summary(results)
    good = package(results)
    bad = [r for r in results if r['status'] != 'ok']
    print(f'PACKAGED {good} GLBs; FAILED {len(bad)}; output {FINAL_ZIP}', flush=True)


if __name__ == '__main__':
    main()
