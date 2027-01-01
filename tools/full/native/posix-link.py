"""Link the cross diagnostic ELF and check retained definitions. No package is produced."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import audit


def link():
    with open('shared.log', 'w') as log:
        build = subprocess.run(['cmake', '--build', '.', '--target', 'lmx_partial'],
                               stdout=log, stderr=subprocess.STDOUT)
    if build.returncode:
        return dict(linked=False, error='See shared.log')
    library = Path('liblmx_partial.so')
    nm = os.environ['NM']
    fmt, _ = audit.image(library)
    expected = audit.symbols(nm, 'partial.o', fmt, inputs=True)
    for path in audit.lines(['partial-ports.txt']):
        expected.update(audit.symbols(nm, path, fmt, inputs=True))
    definitions = audit.symbols(nm, library, fmt)
    exports = audit.symbols(nm, library, fmt, dynamic=True)
    return dict(linked=True, image=library.name, sha256=sha256(library.read_bytes()).hexdigest(),
                strong=len(expected), missing=sorted(expected - definitions), exports=len(exports),
                internalOnly=len((expected & definitions) - exports))


if __name__ == '__main__':
    os.chdir(sys.argv[1])
    inventory = Path('inventory.json')
    report = json.loads(inventory.read_text())
    if 'relocatableMissing' in report:
        report['sharedDiagnostic'] = link()
        inventory.write_text(json.dumps(report, indent=2) + '\n')
        summary = dict(report['sharedDiagnostic'])
        summary['missing'] = len(summary.get('missing', [])) if summary['linked'] else None
        print(json.dumps(summary))
