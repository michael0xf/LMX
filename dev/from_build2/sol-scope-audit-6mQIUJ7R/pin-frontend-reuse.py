from pathlib import Path
from hashlib import sha256
import sys
s = Path(sys.argv[1])
selected = 'l2_frontend_resolve'
def manifest(folders):
    entries = []
    for folder in folders:
        for path in sorted((s/folder).rglob('*')):
            rel = path.relative_to(s).as_posix()
            if path.is_file() and not path.name.startswith(selected + '.') and 'l2_driver_launch.' not in rel and 'lmx_unit_' not in rel:
                entries.append(f'{sha256(path.read_bytes()).hexdigest()}  {rel}\n')
    return ''.join(entries)
(s/'reuse.sha256').write_text(manifest(['src','headers','tools','reuse-frontend']), encoding='utf-8', newline='\n')
(s/'abi.sha256').write_text(manifest(['headers']), encoding='utf-8', newline='\n')
for x in ('reuse.sha256','abi.sha256'):
    p=s/x
    print(x, len(p.read_text().splitlines()), sha256(p.read_bytes()).hexdigest())
