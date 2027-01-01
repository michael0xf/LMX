"""Link the ELF payload and audit definitions before and after stripping."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import audit


def link():
    library = Path('liblmx_full.so')
    library.unlink(missing_ok=True)
    with open('shared.log', 'w') as log:
        build = subprocess.run(['cmake', '--build', '.', '--target', 'lmx_partial'],
                               stdout=log, stderr=subprocess.STDOUT)
    if build.returncode:
        return dict(linked=False, error='See shared.log')
    raw = Path('unstripped') / library
    nm = os.environ['NM']
    fmt, sections = audit.image(raw)
    expected = audit.symbols(nm, 'partial.o', fmt, inputs=True)
    for path in audit.lines(['partial-ports.txt']):
        expected.update(audit.symbols(nm, path, fmt, inputs=True))
    definitions = audit.symbols(nm, raw, fmt)
    exports = audit.symbols(nm, raw, fmt, dynamic=True)
    subprocess.run([os.environ['STRIP'], '--strip-unneeded', '-o', library, raw], check=True)
    if (audit.image(library) != (fmt, sections) or
            audit.symbols(nm, library, fmt, dynamic=True) != exports):
        library.unlink()
        raise ValueError('ELF sections or exports changed during strip')
    return dict(linked=True, image=library.name, sha256=sha256(library.read_bytes()).hexdigest(),
                strong=len(expected), missing=sorted(expected - definitions), exports=len(exports),
                internalOnly=len((expected & definitions) - exports))


if __name__ == '__main__':
    os.chdir(sys.argv[1])
    inventory = Path('inventory.json')
    report = json.loads(inventory.read_text())
    if 'relocatableMissing' not in report:
        raise SystemExit(report.get('linkError', 'Missing combined object'))
    shared = link()
    report['shared'] = shared
    if shared['linked']:
        report.update(binary=shared['image'], sha256=shared['sha256'],
                      full=report['built'] == report['expected'] and
                      not report['relocatableMissing'] and not shared['missing'])
    inventory.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(shared, missing=len(shared.get('missing', [])), full=report.get('full'))))
    if not shared['linked']:
        raise SystemExit('Failed to link the ELF payload, see shared.log')
