"""Create an offline, test-only mirror. Neither release keys nor published catalogues are modified."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
RECIPE = runpy.run_path(str(HERE.parent/'ntgcc/package.py'))


def sign(body, output, key):
    raw = key.parent/'body'
    raw.write_bytes(body)
    signature = subprocess.check_output(['openssl','pkeyutl','-sign','-rawin','-inkey',key,'-in',raw])
    output.write_bytes(b'# ed25519 '+signature.hex().encode('ascii')+b'\n'+body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    mirror = args.out/'mirror'
    tools = mirror/'tools'
    tools.mkdir(parents=True)
    name = RECIPE['KIT']
    version = RECIPE['VERSION']
    rows = json.loads((ROOT/'tools/platforms/catalog.json').read_text())['x86_tools']
    row, = [r for r in rows if r['name']=='gcc' and r['platform']=='windows-i686']
    digest = sha256(args.package.read_bytes()).hexdigest()
    if args.package.name != name or f'{digest}  {name}' not in args.package.with_name('SHA256SUMS').read_text().splitlines():
        raise ValueError('Mismatched candidate')
    row.update(version=version, path='tools/'+name, bytes=args.package.stat().st_size, sha256=digest)
    # Use the same serializer as a real release. Keep just the test compiler.
    template = (ROOT/'lmx-dev/libraries/install/modules.v2.lmx').read_text()
    data = runpy.run_path(str(ROOT/'tools/platforms/x86_tools.py'))['merge'](template, rows)
    blocks = data.split('    module:\n')
    block, = [b for b in blocks if '        path: "tools/'+name+'"' in b]
    prefix = 'catalogue:\n    format: 1\n    serial: {}\n    date: "2027-01-02"\n    module:\n'
    with TemporaryDirectory() as tmp:
        key = Path(tmp)/'test.pem'
        subprocess.run(['openssl','genpkey','-algorithm','ED25519','-out',key],check=True)
        public = subprocess.check_output(['openssl','pkey','-in',key,'-pubout','-outform','DER'])[-32:]
        (args.out/'test.pub').write_text(public.hex()+'\n',encoding='ascii')
        sign((prefix.format(1)+block).encode('utf8'),args.out/'builtin.lmx',key)
        sign((prefix.format(2)+block).encode('utf8'),mirror/'modules.lmx',key)
    shutil.copyfile(args.package,tools/name)
    for file in ['run.cmd','probe.c']:
        (args.out/file).write_bytes((HERE/file).read_text('ascii').replace('\n','\r\n').encode('ascii'))
    (args.out/'TEST-ONLY.txt').write_text(
        'OFFLINE NT 4.0 SP6a x86 TEST ONLY. This Compact uses an ephemeral test key.\r\n'
        'Never install this test loader over a production copy. Disable the VM network adapter.\r\n'
        'From the test folder, with Full r34 in C:\\LMX and D:\\GCCTEST absent, run\r\n'
        'run.cmd E:\\compact C:\\LMX\\abi\\full E:\\mirror D:\\GCCTEST '+version+'\r\n', encoding='ascii')


if __name__ == '__main__':
    main()
