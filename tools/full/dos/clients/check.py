"""Link one DJGPP application per archive and run the applications in FreeDOS."""
import argparse
import concurrent.futures
import difflib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from headers import GENERATED, PORTS
from verify_freedos import EXPECTED, FULL, ROOT, verify, require, object_count

VENDOR = ROOT / 'third_party/lmx_c99_compact/vendor'
THREADS = ROOT / 'dev/k3-work/astra-web/x86/dos/threads'
WASI = ROOT / 'tools/embedded/wasi'
CC = os.environ.get('DOS_CC', 'i586-pc-msdosdjgpp-gcc')
RUNTIME = ('libsupport.a', 'libpthread.a', 'libwatt.a')
FLAGS = ['-DLMX_DOS_FULL_THREADS=1', '-std=gnu99', '-march=i386', '-Os', '-Werror=implicit-function-declaration',
         '-Werror=incompatible-pointer-types', '-Werror=int-conversion', '-Werror=format', '-Wformat']
# FAT16 in threads/boot.sh has 63 MiB. Reserve room for scratch files.
BATCH_LIMIT = 40 * 1024 * 1024


def read_cases():
    tests = {}
    for row in (HERE / 'cases.tsv').read_text().splitlines():
        name, expected, flags = row.split('\t')
        require(name in EXPECTED and name not in tests, f'Invalid or duplicate test for {name}')
        source = HERE / 'cases' / (Path(name).stem + '.c')
        require(source.is_file(), f'Missing client {source}')
        tests[name] = source, json.loads(expected), ([] if flags == '-' else flags.split())
    require(set(tests) == set(EXPECTED), f'Missing cases: {sorted(set(EXPECTED) - set(tests))}')
    return tests


def archives(args):
    """Use only ZIP members in release mode. Diagnostic overlays have explicit provenance."""
    info = verify(args.zip, allow_partial=args.diagnostic)
    folder = args.output / 'archives'
    folder.mkdir(exist_ok=True)
    data = {}
    provenance = {}
    packaged = set(info['mapping']) & (set(EXPECTED) | set(RUNTIME))
    if not args.diagnostic:
        require(set(RUNTIME) <= packaged, 'Missing packaged runtime')
    if args.fat16:
        from extract import extract
        extracted = extract(args.zip, args.output / 'fat16', info)
        require(set(extracted) == packaged, 'FAT16 extraction changed archive names')
    with ZipFile(args.zip) as z:
        for name in sorted(packaged):
            alias = info['mapping'][name]
            if args.fat16:
                path = extracted[name]
                require(path.read_bytes() == z.read(FULL + alias), f'File changed on FAT16: {name}')
            else:
                path = folder / alias
                path.write_bytes(z.read(FULL + alias))
            data[name] = path
            provenance[name] = f"{info['file']}!{FULL}{alias}"
    for overlay in args.overlay:
        require(args.diagnostic, '--overlay requires --diagnostic')
        require(overlay.is_dir(), f'Missing directory {overlay}')
        for i, name in enumerate(EXPECTED, 1):
            src = overlay / name
            if src.is_dir():
                src = src / name
            if src.is_file():
                content = src.read_bytes()
                object_count(name, content)
                path = folder / f'D{i:03}.A'
                path.write_bytes(content)
                data[name] = path
                provenance[name] = str(src)
    (args.output / 'sources.json').write_text(json.dumps(provenance, indent=2) + '\n')
    support = [data.pop(n) for n in RUNTIME if n in data]
    if args.diagnostic and 'libsupport.a' not in packaged:
        subprocess.run(['sh', HERE.parent / 'support/build.sh', args.output], check=True)
        support.append(args.output / 'libsupport.a')
    return data, support + args.support


def client_flags(flags, args):
    generated = args.collection.resolve()
    includes = [HERE, VENDOR.parent, VENDOR, VENDOR.parent / 'include', WASI]
    includes += [generated / path for path in GENERATED]
    if args.headers:
        includes += [args.headers / path for path in PORTS]
        includes += [ROOT / 'tools/full/pnetcdf', THREADS, THREADS.parent / 'full/net']
    includes += args.include
    options = []
    for flag in flags:
        if flag.startswith('-D'):
            options.append(flag)
        else:
            includes.append(VENDOR / flag)
    return options + ['-I' + str(path) for path in includes]


def build(i, args, data, tests, support):
    name = EXPECTED[i - 1]
    source, _, flags = tests[name]
    prefix = args.output / f'T{i:03}'
    exe = prefix.with_suffix('.exe')
    linkmap = prefix.with_suffix('.map')
    exe.unlink(missing_ok=True)
    linkmap.unlink(missing_ok=True)
    command = [CC, *FLAGS, *client_flags(flags, args), source, '-Wl,-Map=' + str(linkmap),
               '-Wl,--start-group', data[name], *(p for a, p in data.items() if a not in (name, "libz.a")),
               *([data["libz.a"]] if "libz.a" in data and name != "libz.a" else []),
               *support, '-Wl,--end-group', '-lm', '-lemu', '-o', exe]
    res = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    prefix.with_suffix('.log').write_bytes(res.stdout)
    if res.returncode:
        return 'link failed' if b'undefined reference' in res.stdout else 'build failed'
    # Listing an archive on the command line is insufficient. Require a member
    # of this archive to satisfy a reference from the client on the ld map.
    text = linkmap.read_text(errors='replace')
    archive = re.escape(str(data[name]))
    if not re.search(r'^' + archive + r'\([^)\n]+\)\s+[^()\n]+\.o \([^\n]+\)', text, re.M):
        return 'no direct archive reference'
    return 'linked'


def batches(ids, out):
    batch, size = [], 0
    for i in ids:
        n = (out / f'T{i:03}.exe').stat().st_size
        require(n < BATCH_LIMIT, f'Client T{i:03} exceeds disk budget')
        # Give the two offline TLS handshakes a fresh VM timeout budget.
        if batch and (size + n > BATCH_LIMIT or EXPECTED[i - 1] == 'libssl.a'):
            yield batch
            batch, size = [], 0
        batch.append(i)
        size += n
    if batch:
        yield batch


def execute(ids, output, tests, number):
    expected = ''.join(f'T{i:03} {tests[EXPECTED[i-1]][1]}\n' for i in ids) + 'END 0\n'
    work = output / f'boot{number}'
    work.mkdir(exist_ok=True)
    (work / 'expected.txt').write_bytes(expected.encode())
    listing = work / 'TESTS.TXT'
    listing.write_bytes(''.join(f'{i}\r\n' for i in ids).encode())
    env = dict(os.environ)
    env.setdefault('MEM', '48')
    env.setdefault('TIMEOUT', '240')
    files = [output / f'T{i:03}.exe' for i in ids]
    res = subprocess.run(['sh', THREADS / 'boot.sh', 'RUN', output / 'RUN.exe', listing, *files],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    (work / 'boot.log').write_bytes(res.stdout + b'\n---stderr---\n' + res.stderr)
    transcript = res.stdout.replace(b'\r\n', b'\n')
    marker = f'T{ids[0]:03} '.encode()
    start = transcript.find(marker)
    require(start >= 0 and b'FreeDOS kernel' in transcript[:start], f'FreeDOS boot failed, see {work}/boot.log')
    actual = transcript[start:]
    (work / 'actual.txt').write_bytes(actual)
    if res.returncode or actual != expected.encode():
        delta = difflib.unified_diff(expected.splitlines(True), actual.decode(errors='replace').splitlines(True))
        print(''.join(delta), file=sys.stderr)
        return False
    print(f'FreeDOS batch {number}: exact match, {len(ids)} clients, {len(actual)} bytes', flush=True)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip', type=Path)
    parser.add_argument('collection', type=Path, help='Configured bare/recipe/collection with generated headers')
    parser.add_argument('output', type=Path)
    parser.add_argument('-j', type=int, default=3)
    parser.add_argument('--fat16', action='store_true', help='Extract on a guest FAT16 disk before linking')
    parser.add_argument('--diagnostic', action='store_true', help='Run a subset and record gaps')
    parser.add_argument('--overlay', type=Path, action='append', default=[], help='Directory of development archives')
    parser.add_argument('--headers', type=Path, help='Root of the restored generated headers')
    parser.add_argument('--include', type=Path, action='append', default=[])
    parser.add_argument('--support', type=Path, action='append', default=[], help='Non-catalogue runtime dependency')
    parser.add_argument('--only', nargs='+', default=[], help='Archive names for diagnostic mode')
    args = parser.parse_args()
    args.output = args.output.resolve()
    args.output.mkdir(exist_ok=True, parents=True)
    require(args.collection.is_dir(), f'Missing configured collection {args.collection}')
    require(not args.only or args.diagnostic, '--only requires --diagnostic')
    require(all(f.name not in EXPECTED and f.is_file() for f in args.support), 'Invalid support files')
    tests = read_cases()
    require(not args.support or args.diagnostic, '--support requires --diagnostic')
    data, support = archives(args)
    all_ids = set(EXPECTED)
    selected = set(args.only or EXPECTED)
    require(selected <= all_ids, f'Unknown names {selected - all_ids}')
    missing = selected - (data.keys() & tests.keys())
    if missing:
        print(f'Unavailable: {len(missing)} ({", ".join(sorted(missing))})', flush=True)
    require(not missing or args.diagnostic, 'Incomplete release')
    ids = [i for i, name in enumerate(EXPECTED, 1) if name in selected - missing]
    require(ids, 'No clients available')
    with concurrent.futures.ThreadPoolExecutor(args.j) as pool:
        statuses = dict(zip(ids, pool.map(lambda i: build(i, args, data, tests, support), ids)))
    linked = [i for i in ids if statuses[i] == 'linked']
    report = {EXPECTED[i-1]: s for i, s in statuses.items()}
    for name in missing:
        report[name] = 'missing archive' if name not in data else 'missing client'
    (args.output / 'status.json').write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    for i in ids:
        if i not in linked:
            print(f'{EXPECTED[i-1]}: {statuses[i]}, see T{i:03}.log', flush=True)
    print(f'Linked {len(linked)}/{len(selected)}', flush=True)
    subprocess.run([CC, *FLAGS, HERE / 'run.c', '-o', args.output / 'RUN.exe'], check=True)
    passed = 0
    for number, batch in enumerate(batches(linked, args.output), 1):
        if execute(batch, args.output, tests, number):
            passed += len(batch)
    kind = 'Diagnostic' if args.diagnostic else 'Release'
    print(f'{kind}: {passed}/{len(selected)} clients in matching batches')
    return 0 if passed == len(selected) else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
