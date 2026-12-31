"""Publish the corresponding sources next to the optional binaries."""
import hashlib
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo

here = Path(__file__).resolve().parent
work, dos, abi = map(Path, sys.argv[1:])
assets = work/'tools'
files = {'LMX/SOURCE.ZIP': dos/'SOURCE.ZIP',
         'LMX/NOTICES.TXT': dos/'COMPACT/NOTICES.TXT',
         'LMX/LICENSE.TXT': dos/'LICENSE.TXT', 'tools.tsv': assets/'tools.tsv',
         'x86/native-tools.sh': here.parent/'native-tools.sh',
         'x86/dos/full/standalone.py': here.parent/'dos/full/standalone.py'}
for row in (here/'sources.tsv').read_text().splitlines():
    sha, name, url = row.split('\t')
    file = work/'sources'/name
    if hashlib.sha256(file.read_bytes()).hexdigest() != sha:
        raise ValueError(name)
    files['sources/'+name] = file
for prefix, directory in [('x86/toolpacks/', here), ('LMX/ABI/MPY/', dos/'ABI/MPY'),
                          ('nt/python24/', abi/'python24')]:
    for file in directory.iterdir():
        if file.is_file() and file.suffix.lower() in ('.md','.tsv','.py','.c','.sh','.h','.txt'):
            files[prefix+file.name] = file
with ZipFile(assets/'LMX-x86-tool-sources-r1.zip', 'w') as out:
    for name, file in sorted(files.items()):
        out.writestr(ZipInfo(name), file.read_bytes())
