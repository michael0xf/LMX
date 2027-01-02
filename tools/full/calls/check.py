"""Exercise the 198 native APIs in the shared image delivered by Full.

    python3 -B check.py KIT.zip OUT --target linux-x86_64
    python3 -B check.py KIT.apk OUT --target android-arm64 --cc /path/to/clang --adb
    python3 -B check.py KIT.zip OUT --target windows-x64 --cc x86_64-w64-mingw32-gcc --build-only
    python -B check.py OUT --target windows-x64 --run-only

Transfer build.json, calls.exe and the libraries in build.json together when
splitting build and execution across hosts. A build alone never emits results.
"""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import struct
import subprocess
import tempfile
from zipfile import ZipFile

from build import build, clients
from identifiers import exact

ANDROID = {'android-arm64': 'arm64-v8a', 'android-x86_64': 'x86_64'}
TARGETS = {
    'linux-x86_64': 62, 'linux-arm64': 183, 'linux-riscv64-musl': 243,
    'android-x86_64': 62, 'android-arm64': 183,
    'macos-x86_64': 0x1000007, 'macos-arm64': 0x100000c,
    'windows-nt4-x86': 0x14c, 'windows-x64': 0x8664,
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n', encoding='utf8')


def image_name(target):
    if target.startswith('windows-'):
        return 'lmx_full.dll'
    return 'liblmx_full.dylib' if target.startswith('macos-') else 'liblmx_full.so'


def payload_files(target):
    names = [image_name(target)]
    if target in ANDROID:
        names.append('libc++_shared.so')
    if target == 'windows-x64':
        names.extend(['libgcc_s_seh-1.dll', 'libwinpthread-1.dll'])
    return names


def check_machine(target, data):
    cpu = TARGETS[target]
    if target.startswith('windows-'):
        pos, = struct.unpack_from('<I', data, 60)
        valid = data.startswith(b'MZ') and data[pos:pos+6] == b'PE\0\0' + struct.pack('<H', cpu)
    elif target.startswith('macos-'):
        valid = data[:8] == struct.pack('<II', 0xfeedfacf, cpu)
    else:
        valid = data.startswith(b'\x7fELF\x02\x01') and struct.unpack_from('<H', data, 18)[0] == cpu
    if not valid:
        raise ValueError('Shared library does not match ' + target)


def unpack(args):
    """Read only named shared libraries, never archive paths supplied as destinations."""
    target, package, out = args.target, args.package, args.output
    name = image_name(target)
    files = payload_files(target)
    if package.is_dir():
        contents = {p: (package / p).read_bytes() for p in files if (package / p).is_file()}
        root = package
        static = [p.name for p in root.glob('*.a') if p.name != 'liblmx_full.dll.a']
        index = root / 'inventory.json'
        manifest = json.loads(index.read_bytes()) if index.is_file() else None
    else:
        with ZipFile(package) as z:
            names = z.namelist()
            if len(names) != len(set(names)):
                raise ValueError('Duplicate ZIP entry')
            if package.suffix.lower() == '.apk':
                abi = ANDROID[target]
                prefix = 'lib/' + abi + '/'
                index = 'assets/full/' + abi + '/inventory.json'
                manifest = json.loads(z.read(index))
            else:
                candidates = [n for n in names if ('/' + n).endswith('/abi/full/' + name)]
                if len(candidates) != 1:
                    raise ValueError(f'Expected one abi/full/{name} in {package}')
                prefix = candidates[0][:-len(name)]
                index = prefix + 'inventory.json'
                manifest = json.loads(z.read(index)) if index in names else None
            contents = {p: z.read(prefix + p) for p in files if prefix + p in names}
            static = [n[len(prefix):] for n in names if n.startswith(prefix) and n.endswith('.a')
                      and n != prefix + 'liblmx_full.dll.a']
    if static:
        exact(static, 'Full static libraries')
    elif manifest is None:
        raise ValueError('Missing Full library inventory')
    if manifest is not None:
        if (manifest['target'] != target or manifest['binary'] != name or
                digest(contents[name]) != manifest['sha256']):
            raise ValueError('Mismatched Full inventory or image hash')
        rows = manifest['libraries']
        exact([r['library'] if 'library' in r else Path(r['path']).name for r in rows], str(index))
        if any(not (r.get('members') or r.get('objects')) for r in rows):
            raise ValueError('Missing archive in Full inventory')
    if set(contents) != set(files):
        raise ValueError('Missing shared libraries: ' + str(sorted(set(files) - set(contents))))
    for data in contents.values():
        check_machine(target, data)
    for filename, data in contents.items():
        (out / filename).write_bytes(data)
    return {filename: digest(data) for filename, data in contents.items()}


def run_local(args, count):
    out = args.output
    env = dict(os.environ, UCX_VFS_ENABLE='n', LC_ALL='C', LANG='C')
    key = 'DYLD_LIBRARY_PATH' if args.target.startswith('macos-') else 'LD_LIBRARY_PATH'
    if not args.target.startswith('windows-'):
        env[key] = os.pathsep.join(filter(None, [str(out), env.get(key)]))
    runner = shlex.split(args.runner)

    def one(i):
        with tempfile.TemporaryDirectory(prefix=f'run{i}-', dir=out) as work:
            try:
                result = subprocess.run([*runner, out / 'calls.exe', str(i)], env=env,
                                        cwd=work, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                        timeout=args.timeout)
                if result.stderr:
                    (out / f'stderr-{i}.log').write_bytes(result.stderr)
                return result.returncode, result.stdout
            except subprocess.TimeoutExpired as error:
                return -1, b'timeout: ' + (error.stdout or b'')

    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        return list(pool.map(one, range(count)))


def run_adb(args, files, count):
    """Use one shell invocation, but isolate every client in a fresh process."""
    nonce = secrets.token_hex(12)
    remote = '/data/local/tmp/lmx-' + nonce

    def adb(*argv, timeout=180):
        return subprocess.run(['adb', *argv], check=True, timeout=timeout,
                              stdout=subprocess.PIPE).stdout

    adb('shell', 'mkdir', remote)
    try:
        adb('push', *(args.output / f for f in files), remote + '/')
        script = f'''set -e
cd {remote}
chmod 700 calls.exe
export LD_LIBRARY_PATH={remote}
export TMPDIR={remote}
i=0
while [ "$i" -lt {count} ]; do
    mkdir "$i"
    rc=0
    (cd "$i" && timeout {args.timeout} {remote}/calls.exe "$i") || rc=$?
    printf '{nonce}%s=%s\\n' "$i" "$rc"
    i=$((i+1))
done'''
        response = adb('shell', '-T', script, timeout=count * args.timeout + 60)
        (args.output / 'adb.log').write_bytes(response)
        fields = re.split(nonce.encode() + rb'(\d+)=(\d+)\r?\n', response)
        if len(fields) != count * 3 + 1 or fields[-1]:
            raise ValueError('Incomplete adb result stream')
        replies = []
        for i in range(count):
            body, index, code = fields[3*i:3*i+3]
            if int(index) != i:
                raise ValueError('Duplicate or missing adb result')
            replies.append((int(code), body))
        return replies
    finally:
        adb('shell', 'rm', '-rf', remote)


def execute(args):
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    results = out / 'results.json'
    results.unlink(missing_ok=True)
    cases = clients()
    expected = {name: exp for name, (_, exp, _) in cases.items()}
    if args.target.startswith('windows-'):
        # cwalk joins and normalizes with the target's native separator.
        expected['liblmx_cwalk.a'] = r'\tmp\b'
    record = out / 'build.json'
    image = image_name(args.target)
    if not args.run_only:
        record.unlink(missing_ok=True)
        files = unpack(args)
        build(args, out / image, cases)
        files['calls.exe'] = digest((out / 'calls.exe').read_bytes())
        write_json(record, dict(target=args.target, files=files, tests=list(expected.items())))
        print('Built', args.target, len(cases), 'clients', flush=True)
        if args.build_only:
            return 0

    saved = json.loads(record.read_bytes())
    if (saved['target'] != args.target or saved['tests'] != [list(v) for v in expected.items()] or
            set(saved['files']) != {'calls.exe', *payload_files(args.target)}):
        raise ValueError('Wrong target, files or client order in build.json')
    for filename, checksum in saved['files'].items():
        if digest((out / filename).read_bytes()) != checksum:
            raise ValueError('Build file changed: ' + filename)

    replies = (run_adb(args, saved['files'], len(cases)) if args.adb else run_local(args, len(cases)))
    calls = {}
    for (name, exp), (rc, data) in zip(expected.items(), replies):
        actual = data.replace(b'\r\n', b'\n')
        passed = rc == 0 and actual == exp.encode('utf8')
        calls[name] = dict(status='passed' if passed else 'failed', exit=rc,
                           actual=actual.decode('utf8', errors='replace'), expected=exp)
        if not passed:
            print(name, calls[name], flush=True)
    exact(list(calls), 'completed calls')
    write_json(results, dict(target=args.target, image=image, sha256=saved['files'][image], calls=calls))
    passed = sum(r['status'] == 'passed' for r in calls.values())
    print(f'{args.target}: {passed}/{len(cases)} clients passed')
    return int(passed != len(cases))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package', nargs='?', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--target', choices=TARGETS, required=True)
    parser.add_argument('--cc', default=os.environ.get('CC', 'cc'))
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--timeout', type=int, default=60)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--build-only', action='store_true')
    mode.add_argument('--run-only', action='store_true')
    method = parser.add_mutually_exclusive_group()
    method.add_argument('--runner', default='')
    method.add_argument('--adb', action='store_true')
    args = parser.parse_args()
    if (args.package is None) != args.run_only:
        parser.error('Supply one package unless using --run-only')
    if args.adb and args.target not in ANDROID:
        parser.error('--adb requires Android')
    if args.jobs <= 0 or args.timeout <= 0:
        parser.error('Require positive --jobs and --timeout')
    args.output = args.output.resolve()
    return execute(args)


if __name__ == '__main__':
    raise SystemExit(main())
