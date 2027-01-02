"""Fetch the shipped ABI, correlate the binary and client results, preserve evidence."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from zipfile import ZipFile
from inventory import (ROOT, HERE, DOS, WASI, ABI, canonical, catalog_rows,
                       checked_json, digest, exact, inspect, require, source)
import full_libraries

RELEASE = 'https://github.com/michael0xf/LMX/releases/download/lmx-downloads/'


def published(name, work):
    require(re.fullmatch(r'LMX-[a-zA-Z0-9_.-]+\.(zip|apk)', name), name)
    checksum, = [line.split()[0] for f in (ROOT/'html/downloads').glob('*/SHA256SUMS')
                 for line in f.read_text().splitlines() if line.split()[1:] == [name]]
    dest = work/name
    if not dest.exists():
        subprocess.run(['curl', '-qfsSL', '--retry', '4', '--proto', '=https',
                        '--proto-redir', '=https', '-o', dest, RELEASE+name], check=True)
    require(digest(dest.read_bytes()) == checksum, 'Wrong public digest '+name)
    return dest


def apk_probe(pin, work):
    """Use the exact signed APK before approving publication of the pair."""
    repo = os.environ['GITHUB_REPOSITORY']
    run = str(int(pin['run']))
    metadata = checked_json(subprocess.check_output(['gh','api',f'repos/{repo}/actions/runs/{run}']))
    require(metadata['head_branch'] == 'main' and metadata['head_sha'] == pin['commit'] and
            metadata['head_repository']['full_name'] == metadata['repository']['full_name'] == repo and
            metadata['path'] == '.github/workflows/android-release.yml' and
            metadata['conclusion'] == 'success', 'Android signing run')
    version = pin['version']
    require(re.fullmatch(r'\d+-r\d+',version),version)
    base = f'LMX-{version}-android'
    subprocess.run(['gh','run','download',run,'-n',base+'-signed','-D',work/'signed'],check=True)
    archive = work/'signed'/(base+'.apk')
    require(digest(archive.read_bytes()) == pin['sha256'][archive.name], 'Signed Android APK digest')
    return archive.rename(work/archive.name)


def acquired(args):
    group = source(args.target)
    if args.build:
        # Test new builds before making them release inputs.
        candidates = checked_json((HERE/'probes.json').read_bytes())
        if group in ABI and candidates.get('android'):
            yield apk_probe(candidates['android'], args.work)
        versions = [row for row in candidates['sources'] if group in row['targets']]
        if versions:
            producer, = versions
            full_libraries.fetch_code([dict(producer, targets=[group])],args.work)
            path = args.work/group
        else:
            path = full_libraries.deliver(args.work, group)
        if args.target in ABI:
            extra = 'libc++_shared.so'
            shutil.copyfile(Path(os.environ['ANDROID_ARM64_LIBS'])/extra, path/extra)
            manifest = checked_json((path/'contents.json').read_bytes())
            manifest['files'].append(extra)
            save(path/'contents.json', manifest)
        ref = args.work/'build.zip'
        with ZipFile(ref, 'x') as z:
            for p in path.iterdir():
                z.write(p, 'abi/full/'+p.name)
        yield ref
    else:
        for name in catalog_rows()[args.target]:
            yield published(name, args.work)


def dos_results(out, ids, expected):
    # A client may print a newline of its own. Frame by TESTS.TXT and
    # the exact expected byte length, never by counting output lines.
    calls = {}
    for guest in sorted(out.glob('boot*/actual.txt')):
        stream = guest.read_bytes()
        require(stream == (guest.parent/'expected.txt').read_bytes(), str(guest))
        for entry in (guest.parent/'TESTS.TXT').read_text().splitlines():
            i = int(entry)
            require(0 < i <= len(ids), entry)
            name = ids[i-1]
            prefix = f'T{i:03} '.encode()
            end = len(prefix) + len(expected[name].encode())
            require(name not in calls and stream.startswith(prefix) and stream[end:end+1] == b'\n', entry)
            actual = stream[len(prefix):end].decode()
            require(expected[name] == actual, name)
            calls[name] = dict(status='passed', expected=expected[name], actual=actual, exit=0)
            stream = stream[end+1:]
        require(stream == b'END 0\n', str(guest))
    exact(list(calls), 'FreeDOS results')
    return calls


def bare_calls(target, path, out, evidence):
    ids = canonical()
    if target == DOS:
        subprocess.run(['sh', HERE.parent/'dos/clients/check.sh', path,
                        Path(os.environ['DOS_HEADERS']), out, '--fat16'], check=True)
        expected = dict((name, json.loads(value)) for name,value,_ in
                        (s.split('\t') for s in (HERE.parent/'dos/clients/cases.tsv').read_text().splitlines()))
        states = checked_json((out/'status.json').read_bytes())
        require(states == dict.fromkeys(ids, 'linked'), 'Missing client link')
        calls = dos_results(out, ids, expected)
    else:
        out.mkdir()
        with ZipFile(path) as z:
            z.extractall(out/'kit')
        result = subprocess.run(['node','--no-addons','abi/full/check-all.mjs'], cwd=out/'kit',
                                check=True, stdout=subprocess.PIPE, text=True, timeout=360)
        print(result.stdout)
        require('PASS: 198/198 distinct library checks. WASM: 198. Node-only: 0.' in result.stdout,
                'WASI checks did not complete')
        # check-all asserts equality of the operations actually executed to providers.wasm.
        executed = checked_json((out/'kit/abi/full/providers.json').read_bytes())['wasm']
        exact(executed, 'WASI operations')
        calls = {name: dict(status='passed', exit=0, expected=name, actual=name) for name in executed}
    return dict(target=target, sha256=evidence['image'], calls=calls)


def save(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')


def test(args):
    args.work.mkdir(exist_ok=True, parents=True)
    args.output.mkdir(exist_ok=True, parents=True)
    index = args.output/'inventory.json'
    if args.run_only:
        packages = checked_json(index.read_bytes())
    else:
        packages = [inspect(path, args.target) for path in acquired(args)]
        save(index, packages)
    seen = set()
    for item in packages:
        require(item['target'] == args.target, 'Platform mismatch')
        key = item['image']
        if key in seen:
            continue  # A byte-identical image is run once per ABI.
        seen.add(key)
        out = args.work/key
        path = args.work/item['file']
        result = args.output/(key+'.json')
        if args.target in (WASI, DOS):
            save(result, bare_calls(args.target, path, out, item))
        else:
            cmd = [sys.executable, '-B', HERE.parent/'calls/check.py', path, out, '--target', source(args.target)]
            if args.run_only:
                cmd.remove(path)
            if args.cc:
                cmd.extend(['--cc',args.cc])
            if args.runner:
                cmd.extend(['--runner',args.runner])
            for flag in ('adb','build_only','run_only'):
                if getattr(args,flag):
                    cmd.append('--'+flag.replace('_','-'))
            proc = subprocess.run(cmd)
            if (out/'results.json').is_file():
                shutil.copyfile(out/'results.json',result)
            proc.check_returncode()
            if args.build_only:
                continue
        data = checked_json(result.read_bytes())
        require(data['target'] == source(args.target) and data['sha256'] == key, 'Unrelated client log')
        exact(list(data['calls']),args.target+' operations')
        require(all(passed(row) for row in data['calls'].values()), 'Call mismatch')
    require(seen, 'No binaries tested')


def passed(row):
    return (row.get('exit') == 0 and row.get('status') == 'passed'
            and 'expected' in row and row.get('actual') == row['expected'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target')
    parser.add_argument('work', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--cc')
    parser.add_argument('--runner')
    for flag in ('adb','build-only','run-only','build'):
        parser.add_argument('--'+flag,action='store_true')
    args = parser.parse_args()
    args.work = args.work.resolve()
    args.output = args.output.resolve()
    test(args)
