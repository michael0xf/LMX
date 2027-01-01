#!/bin/sh
# Run from any directory. No signing key or network needed.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export LMX_SITE_APPS=1 LMX_VERSION=233-r15
LMX_SERIAL=$(awk '$1=="serial:" {print $2+1;exit}' "$here/modules.v2.lmx")
export LMX_SERIAL
cd "$work"
python3 - <<'PY'
import tarfile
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
with ZipFile('LMX-Compact-233-r4-macos-arm64.zip','w') as z:
    z.writestr('LMX/lmx',b'fixture')

for name in ('LMX-233-r4-android.apk', 'LMX-Compact-233-r4-android.apk',
             'LMX-Compact-Terminal-233-r4-android-arm64.zip',
             'LMX-Preview-233-r4-wasm-wasi-node.zip', 'LMX-Embedded-233-abi1-r4-macos-arm64.zip'):
    with ZipFile(name,'w') as z:
        z.writestr('fixture',b'fixture')
with tarfile.open('LMX-Libraries-233-r4.tar.gz','w:gz') as archive:
    archive.add('custom.zip')

# macos_launch.sh places the CLI outside the application, while older kits
# used a single LMX directory. Keep both layouts in the same release.
bundle = 'LMX Commander.app/Contents/'
parts = [c+s for c in ('terminal/lmx','client/lmx','tree/lmx','pair/lmx-pair',
                       'check/lmx','window/lmx') for s in ('','.lmx')]
with ZipFile('LMX-233-r15-macos-x86_64.zip','w') as z:
    for f in ['lmx'] + parts:
        z.writestr('LMX/'+f,b'fixture')
files = ['lmx',bundle+'Info.plist',bundle+'MacOS/LMX Commander']
files += [bundle+'Resources/'+f for f in ['lmx'] + parts]
for revision, missing in [('r15',None), ('nostub','lmx'),
                          ('noapp',bundle+'MacOS/LMX Commander'),
                          ('nograph',bundle+'Resources/window/lmx.lmx')]:
    with ZipFile('LMX-233-'+revision+'-macos-arm64.zip','w') as z:
        for f in files:
            if f != missing:
                z.writestr(f,b'fixture')
PY
sh "$here/prepare.sh" published custom.zip LMX-233-r15-macos-*.zip LMX-Compact-*.zip LMX-*.apk LMX-Embedded-*.zip LMX-Preview-*.zip LMX-*.tar.gz
grep -Fxq '        platform: "freedos-i386"' published/modules.unsigned
grep -Fxq '        entry: "LMX/LMX.EXE"' published/modules.unsigned
grep -Fxq '        path: "apps/custom.zip"' published/modules.unsigned
grep -Fxq '        entry: "LMX-Compact-233-r4-windows-x64.zip"' published/modules.unsigned
for module in lmx-compact-terminal lmx-apk lmx-compact-apk lmx-embedded lmx-preview lmx-libraries; do
    grep -Fxq "        name: \"$module\"" published/modules.unsigned
done
test "$(grep -Fxc '        archive: "file"' published/modules.unsigned)" -ge 8
awk -F '"' '
    /^        path:/ { path=$2 }
    /^        entry:/ {
        if (path=="apps/LMX-233-r15-macos-arm64.zip" && $2=="lmx") bundle++
        if (path=="apps/LMX-233-r15-macos-x86_64.zip" && $2=="LMX/lmx") flat++
        if (path=="apps/LMX-Compact-233-r4-macos-arm64.zip" && $2=="LMX-Compact-233-r4-macos-arm64.zip") compact++
    }
    END { exit !(bundle==1 && flat==1 && compact==1) }
' published/modules.unsigned
(cd published && if command -v sha256sum >/dev/null; then sha256sum -c SHA256SUMS; else shasum -a 256 -c SHA256SUMS; fi)
for test in nostub noapp nograph; do
    if sh "$here/prepare.sh" "$test" "LMX-233-$test-macos-arm64.zip" >log 2>&1; then
        echo "Accepted incomplete Mac bundle: $test" >&2
        exit 1
    fi
    grep -Fq 'Missing or duplicate' log
    test ! -e "$test"
done
for test in missing badpath extra large; do
    if sh "$here/prepare.sh" "$test" "$test.zip" >log 2>&1; then
        echo "Accepted bad package $test" >&2
        exit 1
    fi
    test ! -e "$test"
done
