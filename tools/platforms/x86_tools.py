"""Refresh the two legacy tool pairs before signing a release catalogue."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def merge(body, tools):
    marker = '    module:\n'
    head, *blocks = body.split(marker)
    pending = {(r['platform'], r['name']) for r in tools}
    if len(pending) != len(tools) or pending != {
            (p, t) for p in ('windows-i686', 'freedos-i386') for t in ('gcc', 'python')}:
        raise ValueError('Expected GCC and Python for both x86 ports')
    other = []
    for block in blocks:
        row = dict(re.findall(r'^        (\w+): "([^"]*)"$', block, re.M))
        if row.get('kind') != 'tool' or (row.get('platform'), row.get('name')) not in pending:
            other.append(block)
    at = next(i for i, b in enumerate(other) if '        kind: "app"\n' in b)
    records = []
    for tool in tools:
        asset = tool['path'].removeprefix('tools/')
        if not re.fullmatch(r'[a-z0-9]{1,8}\.zip', asset):
            raise ValueError(asset)
        fields = dict(name=tool['name'], version=tool['version'], kind='tool',
                      platform=tool['platform'], needs='-', bytes=tool['bytes'],
                      path='tools/'+asset, primary=URL+asset, mirror='-',
                      sha256=tool['sha256'], license=tool['license'], lmx=233,
                      archive='zip', entry=tool['entry'])
        records.append(''.join(f'        {k}: {json.dumps(v)}\n' for k, v in fields.items()))
    return marker.join([head] + other[:at] + records + other[at:])


URL = 'https://github.com/michael0xf/LMX/releases/download/lmx-downloads/'
if __name__ == '__main__':
    path = Path(sys.argv[1])
    cache = sys.argv[2]
    tools = json.loads(Path(__file__).with_name('catalog.json').read_text())['x86_tools']
    text = merge(path.read_text(), tools)
    with TemporaryDirectory() as folder:
        for tool in tools:
            name = Path(tool['path']).name
            file = Path(cache or folder)/name
            if not cache:
                subprocess.run(['curl', '--proto', '=https', '-fsSL', '--retry', '3',
                                URL+name, '-o', str(file)], check=True)
            if (file.stat().st_size != tool['bytes']
                    or hashlib.sha256(file.read_bytes()).hexdigest() != tool['sha256']):
                raise ValueError('Wrong size or SHA-256 for '+name)
            with ZipFile(file) as archive:
                if not archive.read(tool['entry']).startswith(b'MZ') or archive.testzip():
                    raise ValueError('Invalid executable or ZIP for '+name)
    path.write_text(text)
