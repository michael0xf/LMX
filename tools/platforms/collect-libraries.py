"""Keep the target link inputs, including static libraries on unfinished ports."""
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'full'))
from identifiers import canonical, validate_files

def collect(target, root, output):
    names = set(canonical())
    output.mkdir(parents=True, exist_ok=True)
    copied = set()
    def keep(src):
        if src.is_file():
            dest = output / src.name
            if dest.exists() and src.read_bytes() != dest.read_bytes():
                raise ValueError(f"Conflicting copies of {src.name}")
            shutil.copyfile(src, dest)
            copied.add(src.name)
    if (root / 'native/inputs.txt').is_file():
        inputs = (root / 'native/inputs.txt').read_text().splitlines()
    elif (root / 'build.ninja').is_file():
        exe = 'full_inventory.exe' if target.startswith('windows-') else 'full_inventory'
        inputs = shlex.split(subprocess.check_output(
            ['ninja', '-t', 'commands', '-s', exe], cwd=root, text=True))
    else:
        inputs = [str(root / 'objects' / name / name) for name in names]
    for token in inputs:
        if Path(token).name in names:
            src = (root / token).resolve()
            if root in src.parents:
                keep(src)
    # The L2 client runs beside the stripped DLL and its MinGW runtimes.
    # Verify duplicate files via keep() and ship the same set together.
    for pattern in ('native/package/liblmx_full.*', 'native/*.json', 'dll/*.dll', 'l2/*.dll',
                    'dll/*.dll.a', 'dll/*.json', 'liblmx_full.so', 'inventory.json',
                    'report.json', 'liblmx_partial.so'):
        for file in root.glob(pattern):
            keep(file)
    manifest = dict(target=target, present=sorted(names & copied),
                    missing=sorted(names - copied), files=sorted(copied))
    if target == 'freedos-x86':
        from verify_freedos import SERVICES
        for service in SERVICES:
            keep(root/'objects'/service/service)
        if manifest['missing'] or not SERVICES <= copied or len(names) != 198:
            raise ValueError('Incomplete FreeDOS libraries or runtime')
        manifest.update(services=sorted(SERVICES), files=sorted(copied))
    manifest['archiveSHA256'] = validate_files(output, target, manifest, staged=True)
    (output / 'contents.json').write_text(json.dumps(manifest, indent=2)+'\n')
    print(target, len(names & copied), 'archives, missing', manifest['missing'])

if __name__ == '__main__':
    collect(sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]))
