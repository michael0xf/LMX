#!/usr/bin/env python3
"""Apply the supplied delta to an LMX directory; reject conflicting file edits."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, shutil

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def safe(root, name):
    rel = PurePosixPath(name)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError('Unsafe relative path: ' + name)
    path = root.joinpath(*rel.parts)
    for parent in (root, *root.parents, *path.parents):
        if (parent.exists() or parent.is_symlink()) and not parent.is_dir():
            raise ValueError('A file occupies a required directory: ' + str(parent))
    if path.is_symlink() or root.resolve() not in path.resolve().parents:
        raise ValueError('Unsafe target path: ' + name)
    return path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path, help='Existing LMX directory containing docs and tests')
    parser.add_argument('--check', action='store_true', help='Validate without copying or retiring files')
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    target = args.target.resolve()
    manifest = json.loads((source / 'PATCH_MANIFEST.json').read_text(encoding='utf-8'))
    conflicts = []
    for row in manifest['files']:
        src = safe(source, row['path'])
        dst = safe(target, row['path'])
        if not src.is_file() or digest(src) != row['sha256']:
            conflicts.append('Patch payload mismatch: ' + row['path'])
        if dst.exists() and (not dst.is_file() or digest(dst) not in {row['sha256'], row.get('before_sha256')}):
            conflicts.append('Local modification: ' + row['path'])
    for row in manifest['removed']:
        dst = safe(target, row['path'])
        if dst.exists() and (not dst.is_file() or digest(dst) != row['before_sha256']):
            conflicts.append('Modified retired source: ' + row['path'])
        preserved = [safe(source, name) for name in row['preserved_at']]
        preserved += [safe(target, name) for name in row['preserved_at']]
        if not any(p.is_file() and digest(p) == row['before_sha256'] for p in preserved):
            conflicts.append('Missing historical source: ' + row['path'])
    if conflicts:
        raise SystemExit('\n'.join(conflicts) + '\nNo files were changed.')
    if args.check:
        print(json.dumps({'status': 'PREFLIGHT_PASS', 'payload_files': len(manifest['files']), 'retired_paths': len(manifest['removed'])}))
        return
    copied = removed = 0
    for row in manifest['files']:
        src = safe(source, row['path']); dst = safe(target, row['path'])
        if dst.is_file() and digest(dst) == row['sha256']:
            continue
        if dst.exists() and (not dst.is_file() or digest(dst) != row.get('before_sha256')):
            raise SystemExit('Target changed during apply: ' + row['path'])
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied += 1
    for row in manifest['removed']:
        dst = safe(target, row['path'])
        if not dst.exists():
            continue
        if not dst.is_file() or digest(dst) != row['before_sha256']:
            raise SystemExit('Retired source changed during apply: ' + row['path'])
        if not any((p := safe(target, name)).is_file() and digest(p) == row['before_sha256'] for name in row['preserved_at']):
            raise SystemExit('Historical copy is missing after apply: ' + row['path'])
        dst.unlink()
        removed += 1
    print(json.dumps({'status': 'APPLIED', 'copied_files': copied, 'retired_paths_removed': removed}))

if __name__ == '__main__':
    main()
