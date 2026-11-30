#!/usr/bin/env python3
"""Apply the accompanying LMX delta after checking the exact old/new bytes.

Default: report only. Use --apply to install after the complete preflight.
The argument is the existing LMX directory containing docs/ and tests/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import tempfile


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def relative_name(raw: str) -> Path:
    name = PurePosixPath(raw)
    if (name.is_absolute() or '..' in name.parts or '\\' in raw or ':' in raw
            or not name.parts or name.as_posix() != raw
            or any(part.endswith(('.', ' ')) for part in name.parts)):
        raise ValueError('Unsafe manifest path: ' + repr(raw))
    return Path(*name.parts)


def safe_target(root: Path, relative: Path) -> Path:
    cursor = root
    for index, part in enumerate(relative.parts):
        cursor = cursor / part
        if cursor.is_symlink() or (hasattr(cursor, 'is_junction') and cursor.is_junction()):
            raise ValueError('Link or junction in target path: ' + str(relative))
        if index < len(relative.parts) - 1 and cursor.exists() and not cursor.is_dir():
            raise ValueError('Non-directory in target path: ' + str(relative))
    if not cursor.resolve().is_relative_to(root.resolve()):
        raise ValueError('Path leaves target directory: ' + str(relative))
    return root / relative


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path, help='Existing LMX directory, containing docs and tests')
    parser.add_argument('--apply', action='store_true', help='Install after all checks succeed')
    args = parser.parse_args()
    bundle = Path(__file__).resolve().parent
    manifest = json.loads((bundle / 'CHANGE_MANIFEST.json').read_text(encoding='utf-8'))
    target = args.target.resolve()
    if not (target / 'docs').is_dir() or not (target / 'tests').is_dir():
        parser.error('target must be the existing LMX directory containing docs/ and tests/')
    payload = bundle / 'LMX'
    ready, already, conflicts = [], [], []
    seen = set()
    for item in manifest['files']:
        rel = relative_name(item['path'])
        identity = rel.as_posix().casefold()
        if identity in seen:
            raise ValueError('Duplicate manifest path: ' + item['path'])
        seen.add(identity)
        dest = safe_target(target, rel)
        source = safe_target(payload, rel)
        if not source.is_file() or sha(source) != item['sha256']:
            raise ValueError('Missing or altered package payload: ' + item['path'])
        if dest.exists() and not dest.is_file():
            conflicts.append({'path': item['path'], 'reason': 'target is not a regular file'})
            continue
        current = sha(dest) if dest.exists() else None
        if current == item['sha256']:
            already.append(item['path'])
        elif current == item.get('previous_sha256'):
            ready.append(('write', item, source, dest))
        else:
            conflicts.append({'path': item['path'], 'reason': 'target bytes differ from both baseline and update'})
    for item in manifest['removed']:
        rel = relative_name(item['path'])
        identity = rel.as_posix().casefold()
        if identity in seen:
            raise ValueError('Path is both written and removed: ' + item['path'])
        seen.add(identity)
        dest = safe_target(target, rel)
        if not dest.exists():
            already.append(item['path'])
        elif dest.is_file() and sha(dest) == item['previous_sha256']:
            ready.append(('remove', item, None, dest))
        else:
            conflicts.append({'path': item['path'], 'reason': 'retired file was locally changed'})
    report = {'mode': 'apply' if args.apply else 'check',
              'ready_writes': sum(action == 'write' for action, *_ in ready),
              'ready_removals': sum(action == 'remove' for action, *_ in ready),
              'already_applied': len(already), 'conflicts': conflicts}
    if conflicts:
        report['result'] = 'CONFLICT_NO_FILES_CHANGED'
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 2
    if not args.apply:
        report['result'] = 'READY' if ready else 'ALREADY_APPLIED'
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    # All writes (including preserved history) precede any removals. Individual
    # writes are atomic; the whole update is not claimed to be a transaction.
    for action, item, source, dest in ready:
        if action != 'write':
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(dir=dest.parent, prefix='.lmx-update-', delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(source.read_bytes())
                stream.flush()
                os.fsync(stream.fileno())
            temporary.chmod(item.get('mode', stat.S_IMODE(source.stat().st_mode)))
            os.replace(temporary, dest)
        finally:
            # The handle is closed before cleanup, including on Windows.
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    for action, item, source, dest in ready:
        if action == 'remove':
            dest.unlink()
    report['result'] = 'APPLIED' if ready else 'ALREADY_APPLIED'
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as error:
        print('Update stopped: ' + str(error), file=sys.stderr)
        sys.exit(2)
