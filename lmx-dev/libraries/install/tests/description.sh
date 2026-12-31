#!/bin/sh
# Run from any directory. No signing key or network needed.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export LMX_SITE_APPS=1 LMX_VERSION=233-r15
LMX_SERIAL=$(awk '$1=="serial:" {print $2+1;exit}' "$here/modules.lmx")
export LMX_SERIAL
cd "$work"
python3 - <<'PY'
from zipfile import ZipFile
description = '''package:
    name: "lmx"
    version: "233-r15"
    platform: "freedos-i386"
    entry: "LMX/LMX.EXE"
'''
for name, desc in [('custom', description),
                   ('missing', description.replace('LMX.EXE','OTHER.EXE')),
                   ('badpath', description.replace('LMX/LMX.EXE','../EXE')),
                   ('extra', description+'    hello: "world"\n'),
                   ('large', description+' '*1025)]:
    with ZipFile(name+'.zip','w') as z:
        z.writestr('LMX/PACKAGE.LMX', desc)
        z.writestr('LMX/LMX.EXE',b'fixture')
with ZipFile('LMX-Compact-233-r4-windows-x64.zip','w') as z:
    z.writestr('LMX/lmx.exe',b'fixture')
PY
sh "$here/prepare.sh" published custom.zip LMX-Compact-*.zip
grep -Fxq '        platform: "freedos-i386"' published/modules.unsigned
grep -Fxq '        entry: "LMX/LMX.EXE"' published/modules.unsigned
grep -Fxq '        path: "apps/custom.zip"' published/modules.unsigned
grep -Fxq '        entry: "LMX/lmx.exe"' published/modules.unsigned
(cd published && sha256sum -c SHA256SUMS)
for test in missing badpath extra large; do
    if sh "$here/prepare.sh" "$test" "$test.zip" >log 2>&1; then
        echo "Accepted bad package $test" >&2
        exit 1
    fi
    test ! -e "$test"
done
