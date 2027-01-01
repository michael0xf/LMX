"""Inventory the archives produced by the target compiler and their retained symbols."""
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
config = Path('config.log').read_text(errors='replace').splitlines()
mpi = next((line.removeprefix('-- ') for line in config if 'LMX target MPI-IO unavailable:' in line), '')
if mpi:
    reasons['libpnetcdf.a'] = mpi
if target == 'windows-nt4-x86':
    reasons['libcurl.a'] = 'curl 8.23 requires Windows Vista+ (freeaddrinfo, getaddrinfo, if_nametoindex)'
for group, reason in [
        ('libapr-1 libaprutil-1', 'APR / APR-util need a target configure profile'),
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
    if not Path('build.ninja').is_file() or not Path('build.log').is_file():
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
    external = ''
    lines = Path('build.log').read_text(errors='replace').splitlines()
    for index, line in enumerate(lines):
        if line.startswith('FAILED:'):
            unit = re.sub(r'^FAILED: (?:\[code=\d+\] )?', '', line).split()[0]
            if ('lmx_' in unit and '_build-prefix/' in unit) or unit.endswith('.a'):
                external = unit
        if unit and re.search(r'error:|CMake Error|FAILED|Error [12]\b', line) and not line.startswith('FAILED:'):
            if 'CMake Error' in line:
                line = ' '.join(s.strip() for s in lines[index:index+3])
            errors[unit] = line.replace(str(root), '$BUILD')[:350]
            if external:
                errors.setdefault(external, errors[unit])
                external = ''
            unit = ''
    missing = {Path(path).name: cause for path, cause in errors.items() if path.endswith('.a')}
    if 'libapr-1.a' in missing:
        missing.setdefault('libaprutil-1.a', 'APR dependency failed: ' + missing['libapr-1.a'])
    for line in Path('build.ninja').read_text().splitlines():
        if not line.startswith('build ') or '.a: ' not in line:
            continue
        name = Path(line.split()[1].rstrip(':')).name
        for obj in line.split()[3:]:
            if obj in errors:
                missing[name] = errors[obj]
                break
    for package, names in [('hdf5', ['libhdf5.a', 'libhdf5_hl.a']), ('netcdf', ['libnetcdf.a']),
                           ('pnetcdf', ['libpnetcdf.a'])]:
        for unit, cause in errors.items():
            if 'scientific_' + package + '/' in unit or 'lmx_' + package + '_build' in unit:
                missing.update(dict.fromkeys(names, cause))
                break
    if 'libhdf5.a' in missing:
        for name in ('libnetcdf.a', 'liblmx_matio.a'):
            missing.setdefault(name, 'HDF5 dependency failed: ' + missing['libhdf5.a'])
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
            row.update(members=len(objects), strong=len(strong[name]), path=str(path.relative_to(root)))
            if mpi and name in ('libhdf5.a', 'libhdf5_hl.a', 'libnetcdf.a'):
                row.update(profile='serial', reasonParallel=mpi)
            inputs.append(str(path))
        except ValueError as exc:
            row['reason'] = str(exc)
result = dict(target=target, libraries=rows, built=len(inputs), expected=len(manifest), full=None)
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
for row in rows:
    if 'reason' in row:
        print(f"{target} {row['library']}: {row['reason']}")
print(json.dumps({k:v for k,v in result.items() if k != 'libraries'}))
if failure:
    raise SystemExit(failure)
if not inputs:
    raise SystemExit('No archives built')
