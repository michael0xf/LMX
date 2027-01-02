"""Build and audit target archives. No host libraries or object reuse."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import json
import os
import shlex
import subprocess
import sys

target, path = sys.argv[1:]
out = Path(path).resolve()
build = (out / 'recipe').resolve()
cc, ar, nm = [os.environ[key] for key in ('CC', 'AR', 'NM')]
archives = Path('tools/full/archives.txt').read_text().splitlines()
expected = b'\x00asm' if target == 'wasm-wasi-node' else b'\x4c\x01'
flags = ['-std=gnu99', '-Os'] + (['-march=i386'] if target == 'freedos-x86' else [])
env = dict(os.environ, LC_ALL='C')
for key in ('CPATH', 'C_INCLUDE_PATH', 'LIBRARY_PATH'):
    env.pop(key, None)

# Separate build systems need target-specific configure checks, not an
# inherited list of host-built objects.
external = {
    'libapr-1.a': 'APR configure/make needs a platform runtime port',
    'libaprutil-1.a': 'APR-util needs the matching APR port',
    'libcrypto.a': 'OpenSSL Configure needs a target platform description',
    'libssl.a': 'OpenSSL TLS depends on the matching libcrypto cross build',
    'libhdf5.a': 'External HDF5 requires target type-size and feature checks',
    'libhdf5_hl.a': 'High-level HDF5 depends on the matching HDF5 port',
    'liblmx_pq.a': 'The collection libpq recipe requires native POSIX tools',
    'libnetcdf.a': 'External NetCDF needs matching HDF5 and PnetCDF builds',
    'libpnetcdf.a': 'External PnetCDF requires a target MPI implementation',
    'libsodium.a': 'External libsodium configure needs a target host tuple',
    'libxml2.a': 'External libxml2 has a separate configure step',
}


def run(args, log):
    print(shlex.join(map(str, args)), file=log, flush=True)
    result = subprocess.run(args, cwd=build, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, errors='replace')
    # In particular, llvm-nm emits "no symbols" on stderr for empty
    # translation units. Merging streams can split actual symbol rows.
    print(result.stdout, result.stderr, sep='\n', file=log, flush=True)
    if result.returncode or (args[0] == nm and any(
            s and not s.endswith('no symbols') for s in result.stderr.splitlines())):
        lines = (result.stderr or result.stdout).splitlines()
        error = next((line for line in lines if 'error:' in line.lower()), '')
        raise ValueError(error or (lines[-1] if lines else f'{args[0]}: exit {result.returncode}'))
    return result.stdout.splitlines()


def recipes():
    commands = {}
    for row in json.loads((build / 'compile_commands.json').read_text()):
        fields = shlex.split(row['command'])
        commands[str((build / fields[fields.index('-o') + 1]).relative_to(build))] = row
    plans = {}
    for line in (build / 'build.ninja').read_text().splitlines():
        if not line.startswith('build ') or '.a: C_STATIC_LIBRARY_LINKER' not in line:
            continue
        name = Path(line.split(':', 1)[0]).name
        objects = [s for s in line.split(' |', 1)[0].split()[3:] if s.endswith('.o')]
        if objects and all(s in commands for s in objects):
            plans[name] = [commands[s] for s in objects]
    return plans


def compile_object(row, obj, log, port):
    # Keep the collection's local include paths and feature definitions,
    # never host system paths, compiler, linker or architecture switches.
    args = [cc, *flags]
    fields = iter(shlex.split(row['command'])[1:])
    for part in fields:
        if part.startswith(('-D', '-U')):
            args.append(part)
        elif part.startswith('-I') or part == '-isystem':
            system = part == '-isystem'
            inc = Path(next(fields) if system else part[2:]).resolve()
            if inc == build or build in inc.parents or Path.cwd() in inc.parents:
                args.extend(['-isystem', str(inc)] if system else [part])
    if target == 'wasm-wasi-node':
        # wasi-libc's actual emulation interfaces, including EH-based setjmp.
        # A final WASI image needs these companion archives and engine features.
        args.extend(['-D_WASI_EMULATED_SIGNAL', '-D_WASI_EMULATED_MMAN',
                     '-D_WASI_EMULATED_PROCESS_CLOCKS'])
        if obj.parent.name in ('liblmx_minizip.a', 'liblmx_ns_svgtiny.a',
                               'liblmx_stc.a', 'liblmx_tess2.a'):
            args.extend(['-mexception-handling', '-mllvm', '-wasm-enable-sjlj'])
    elif obj.parent.name == 'liblmx_ns_parserutils.a':
        args.append('-DWITHOUT_ICONV_FILTER')
    elif obj.parent.name in ('liblmx_wavelib.a', 'liblmx_documents_pdfgen.a'):
        args.extend(['-include', str(Path(__file__).resolve().with_name('dos-math.h'))])
    source = Path(row['file'])
    if target == 'freedos-x86':
        import djgpp
        source = djgpp.adapt(source, obj.parent)
        args[1:1] = [f for f in port if f.startswith('-I')]
        args.extend(f for f in port if not f.startswith('-I'))
        if source != Path(row['file']):
            args.append('-I'+str(Path(row['file']).parent))
    run([*args, '-c', source, '-o', obj], log)
    with obj.open('rb') as stream:
        if stream.read(len(expected)) != expected:
            raise ValueError('wrong object format for '+target)


def symbols(paths, log):
    output = run([nm, '-P', '-g', *paths], log)
    result = set()
    for line in output:
        fields = line.split()
        if len(fields) >= 3 and fields[1] in ('A', 'B', 'C', 'D', 'G', 'I', 'R', 'S', 'T'):
            result.add(fields[0])
    return result


def check(name):
    units = plans.get(name, [])
    if target == 'freedos-x86' and name == 'libexpat.a':
        # Only getentropy is provided by the DOS random driver.
        units = [u for u in units if Path(u['file']).name not in
                 ('random_arc4random.c', 'random_arc4random_buf.c', 'random_getrandom.c')]
    row = dict(archive=name, units=len(units), compiled=0, strong=0,
               status='unattempted', reason='')
    if not units:
        row['reason'] = external.get(name, 'No complete C translation list in the CMake graph')
        return row
    work = out / 'objects' / name
    work.mkdir(parents=True, exist_ok=True)
    objects = []
    archive = work / name
    archive.unlink(missing_ok=True)
    with (out / (name+'.log')).open('w') as log:
        try:
            port = []
            if target == 'freedos-x86':
                import djgpp
                port = djgpp.configure(name, work, build)
            for i, unit in enumerate(units):
                source = Path(unit['file'])
                if not source.exists():
                    row.update(status='blocked', reason='Build-time source missing: '+str(source))
                    return row
                obj = work / f'{i}.o'
                compile_object(unit, obj, log, port)
                objects.append(obj)
                row['compiled'] += 1
            archive.unlink(missing_ok=True)
            run([ar, 'rcs', archive, *objects], log)
            if run([ar, 't', archive], log) != [p.name for p in objects]:
                raise ValueError('ar member inventory mismatch')
            before = symbols(objects, log)
            after = symbols([archive], log)
            if not before:
                raise ValueError('No strong global definitions in target objects to compare')
            if before != after:
                raise ValueError(f'Object/archive symbols: {len(before)} / {len(after)}, missing {sorted(before-after)[:20]}')
            row.update(status='archive_verified', strong=len(after))
        except ValueError as exc:
            row.update(status='failed', reason=str(exc))
    return row


plans = recipes()
ready = []
if target == 'freedos-x86':
    import djgpp
    if len(archives) != 198 or len(set(archives)) != len(archives):
        raise ValueError('Expected 198 distinct identifiers')
    os.environ.update(LMX_DOS_WATT=str(out.parent/'watt'), LMX_DOS_OPENSSL=str(out.parent/'netlib'))
    ready = [check('libz.a'), check('libexpat.a')]
    ready += djgpp.install(out, archives, ready, symbols)
done = {row['archive'] for row in ready}
with ThreadPoolExecutor(max_workers=int(os.getenv('JOBS', '4'))) as pool:
    rows = ready + list(pool.map(check, [a for a in archives if a not in done]))
rows.sort(key=lambda r: r['archive'])
verified = sum(r['status'] == 'archive_verified' for r in rows)
report = dict(target=target, full=False, verifiedArchives=verified, expectedArchives=len(archives),
              scope='Archive diagnostics only. Native CMake configuration, target objects. '
                    'Stops each archive at first failure. No final link, adapters or runtime check.',
              libraries=rows)
(out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
with (out / 'report.tsv').open('w') as f:
    writer = csv.DictWriter(f, list(rows[0]), delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print(f'{target}: {verified}/{len(rows)} target archives verified. Not a Full image.')
if target == 'freedos-x86' and verified != 198:
    for row in rows:
        if row['status'] != 'archive_verified':
            print(row['archive'], row['reason'])
    sys.exit(1)
if not verified:
    sys.exit(1)
