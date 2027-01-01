"""Record explicitly incomplete cross builds, including errors and symbol losses."""
from pathlib import Path
import os
import json
import re
import subprocess
import sys
import audit

target, directory = sys.argv[1:]
manifest = Path(__file__).with_name('archives.txt').read_text().splitlines()
root = Path(directory).resolve()
os.chdir(root)
reasons = {}
if target == 'windows-nt4-x86':
    reasons['libcurl.a'] = 'curl 8.23 requires Windows Vista+ (freeaddrinfo, getaddrinfo, if_nametoindex)'
for group, reason in [
        ('libapr-1 libaprutil-1', 'APR / APR-util need a target configure profile'),
        ('libhdf5 libhdf5_hl libpnetcdf libnetcdf', 'MPI C compiler and target MPI runtime required'),
        ('libxml2', 'built by the netCDF external project, no standalone target in this profile'),
        ('liblmx_db_trilogy libssl libcrypto', 'Trilogy and bundled OpenSSL need a matching target profile'),
        ('libsodium', 'Sodium.cmake requires upstream --host for this cross toolchain'),
        ('liblmx_pq', 'libpq requires a POSIX host triplet or the Windows DLL build'),
        ('liblmx_klib_posix liblmx_klib_threads', 'klib target depends on POSIX feature probes'),
        ('liblmx_graphics_sokol', 'target has no configured GL backend')]:
    for name in group.split():
        reasons[name + '.a'] = reason

def diagnostic(log):
    lines = Path(log).read_text(errors='replace').splitlines()
    for i, line in enumerate(lines):
        if 'CMake Error' in line:
            return ' '.join(s.strip() for s in lines[i:i+3])
    return ' '.join(lines[-2:])[:400]

def collect():
    # Only count archives on the actual transitive link line. Intermediate
    # libraries and host files from nested builds cannot fill holes.
    if not Path('build.ninja').is_file():
        return {}, {}, diagnostic('config.log')
    import shlex
    image = 'full_inventory.exe' if target.startswith('windows-') else 'full_inventory'
    tokens = shlex.split(subprocess.check_output(
        ['ninja', '-t', 'commands', '-s', image], text=True))
    libs = {}
    for token in tokens:
        path = Path(token).resolve()
        if root in path.parents and path.suffix == '.a':
            libs[path.name] = path
    errors = {}
    unit = ''
    for line in Path('build.log').read_text(errors='replace').splitlines():
        if line.startswith('FAILED:'):
            unit = line.split('] ')[-1].replace('FAILED: ', '').strip().split(' ')[0]
        if unit and re.search(r'error:|CMake Error|FAILED|Error [12]\b', line) and not line.startswith('FAILED:'):
            errors[unit] = line.replace(str(root), '$BUILD')[:350]
            unit = ''
    missing = {}
    for line in Path('build.ninja').read_text().splitlines():
        if not line.startswith('build ') or '.a: ' not in line:
            continue
        name = Path(line.split()[1].rstrip(':')).name
        for obj in line.split()[3:]:
            if obj in errors:
                missing[name] = errors[obj]
                break
    return libs, missing, ''

libs, errors, failure = collect()
rows, inputs, strong = [], [], {}
for name in manifest:
    path = libs.get(name)
    row = {'library': name}
    rows.append(row)
    if not path:
        row['reason'] = failure or reasons.get(name, 'no matching archive on the target link line')
    elif not path.is_file():
        row['reason'] = errors.get(name, 'failed build or dependency, see build.log')
    else:
        try:
            objects = audit.run(os.environ['AR'], 't', path)
            if not objects:
                raise ValueError('empty archive')
            strong[name] = audit.symbols(os.environ['NM'], path, 'ELF', inputs=True)
            row.update(members=len(objects), strong=len(strong[name]))
            inputs.append(str(path))
        except ValueError as exc:
            row['reason'] = str(exc)
result = dict(target=target, libraries=rows, built=len(inputs), expected=len(manifest), full=False)
if inputs:
    cmd = [os.environ['LD'], '-r', '-Map=partial.map', '--whole-archive', *inputs,
           '--no-whole-archive', '-o', 'partial.o']
    with open('partial.log', 'w') as log:
        rc = subprocess.call(cmd, stdout=log, stderr=log)
    if rc:
        result['linkError'] = diagnostic('partial.log')
    else:
        names = audit.symbols(os.environ['NM'], 'partial.o', 'ELF')
        result['relocatableMissing'] = len(set.union(*strong.values()) - names)
        for row in rows:
            if 'members' in row:
                row['missing'] = sorted(strong[row['library']] - names)
Path('inventory.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'libraries'}))
if failure:
    raise SystemExit(failure)
if not inputs:
    raise SystemExit('No archives built')
