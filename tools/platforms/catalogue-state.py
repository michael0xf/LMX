"""Verify the current catalogue before reusing its tools and advancing its serial."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

install = Path('lmx-dev/libraries/install')
key = (install/'modules.v2.pub').read_text('ascii').strip()
if key != os.environ['PUBLISHER'] or not re.fullmatch('[a-f0-9]{64}', key):
    raise SystemExit('Publisher does not match the deployed clients')
header, body = (install/'modules.v2.lmx').read_bytes().split(b'\n', 1)
if not re.fullmatch(b'# ed25519 [a-f0-9]{128}', header):
    raise SystemExit('Invalid catalogue header')
with tempfile.TemporaryDirectory() as folder:
    d = Path(folder)
    (d/'key').write_bytes(bytes.fromhex('302a300506032b6570032100' + key))
    (d/'signature').write_bytes(bytes.fromhex(header[10:].decode('ascii')))
    (d/'body').write_bytes(body)
    subprocess.run(['openssl','pkeyutl','-verify','-pubin','-keyform','DER','-inkey','key',
                    '-rawin','-in','body','-sigfile','signature'], cwd=d, stdout=subprocess.DEVNULL, check=True)

hashes = {}
for manifest in subprocess.check_output(['git','ls-files','--','html/downloads/*/SHA256SUMS'],text=True).splitlines():
    for line in Path(manifest).read_text('ascii').splitlines():
        digest, name = line.split()
        if name in hashes or not re.fullmatch('[a-f0-9]{64}', digest):
            raise SystemExit('Invalid or repeated digest for ' + name)
        hashes[name] = digest
expected = set()
catalog = json.loads(Path('tools/platforms/catalog.json').read_text('utf8'))
for t in catalog['targets']:
    for view, module in [('window','lmx'),('terminal','lmx-terminal')]:
        file = t.get(view, '')
        if file.endswith('.zip'):
            for platform in t['loader']:
                expected.add((file, hashes[file], platform, module))
if not expected:
    raise SystemExit('Expected at least one Commander module')
real = set()
# APKs, SDKs, Compact, Preview and portable libraries are signed as
# downloadable files, with no native entry point for the loader to run.
downloads = set(hashes.items()) - {(name, digest) for name, digest, _, _ in expected}
listed = set()
# The cleanup job checks out only this script, catalog.json and the digests.
def identity(row):
    return tuple(str(row[k]) for k in ('platform','name','version','path','sha256','bytes','entry','license'))

pending = {identity(row) for row in catalog['x86_tools']}
update_tools = False
for row in body.decode().split('    module:\n')[1:]:
    fields = dict(re.findall(r'^        (\w+): "([^"]*)"$', row, re.M))
    if (fields.get('path', '').startswith('tools/tccbox-2025.10.27-')
            and fields.get('entry', '').startswith('tccbox/tcc_dist/')):
        update_tools = True
    if re.fullmatch(r'tools/xpack-clang-21\.1\.8-1-(darwin|linux)-(arm64|x64)\.tar\.gz', fields.get('path', '')):
        update_tools = True
    if (fields.get('kind') == 'tool' and fields['platform'] in ('freedos-i386', 'windows-i686')
            and fields['name'] in ('gcc', 'python')):
        fields['bytes'] = re.search(r'^        bytes: ([0-9]+)$', row, re.M).group(1)
        if identity(fields) not in pending:
            update_tools = True
        pending.discard(identity(fields))
    if fields.get('archive') == 'file' and fields['path'].startswith('apps/'):
        listed.add((fields['path'].removeprefix('apps/'), fields['sha256']))
    if fields.get('kind') == 'app':
        real.add((fields['path'].removeprefix('apps/'), fields['sha256'], fields['platform'], fields['name']))
print('changed=' + ('yes' if pending or update_tools or expected != real or listed != downloads else 'no'))
