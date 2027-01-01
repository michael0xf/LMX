"""Exercise the OS loader for every exported name, without calling arbitrary code."""
import argparse
import ctypes
import json
import os
from pathlib import Path
from hashlib import sha256
import sys

import audit


def resolve(args):
    path = args.library.resolve(strict=True)
    fmt, _ = audit.image(path)
    exports = audit.exports(args, path, fmt)
    if not exports:
        raise ValueError('No public names')
    # Use lookup by handle, never the default process search scope. The export
    # table already restricts the set to names owned by this particular file.
    handle = ctypes.CDLL(str(path))
    if os.name == 'nt':
        loader = ctypes.WinDLL('kernel32', use_last_error=True)
        lookup = loader.GetProcAddress
    else:
        loader = ctypes.CDLL(None)
        lookup = loader.dlsym
    lookup.argtypes = ctypes.c_void_p, ctypes.c_char_p
    lookup.restype = ctypes.c_void_p
    missing = sorted(s for s in exports if not lookup(handle._handle, s.encode()))
    result = dict(sha256=sha256(path.read_bytes()).hexdigest(), format=fmt,
                  checked=len(exports), resolved=len(exports)-len(missing), missing=missing)
    if args.inputs:
        rows = {}
        visible = exports.difference(missing)
        for file in audit.lines(args.inputs):
            if file.endswith('.a'):
                name = Path(file).name
                if name in rows:
                    raise ValueError('Duplicate archive name: '+name)
                rows[name] = len(audit.symbols(args.nm, file, fmt, inputs=True) & visible)
        result['resolvedByArchive'] = rows
        result['withoutPublicName'] = sorted(k for k, count in rows.items() if not count)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('library', type=Path)
    parser.add_argument('--inputs', type=Path, action='append')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--objdump', default='objdump')
    parser.add_argument('--nm', default='nm')
    args = parser.parse_args()
    result = resolve(args)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(result['resolved'], 'of', result['checked'], 'exports resolved by name')
    return int(bool(result['missing'] or result.get('withoutPublicName')))


if __name__ == '__main__':
    sys.exit(main())
