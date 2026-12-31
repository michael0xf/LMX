#!/bin/sh
# Build-time inputs only. A populated LMX_WASI_CACHE also works offline.
set -eu
tmp=$1 out=$2 vendor=$3
cache=${LMX_WASI_CACHE:-$tmp}
mkdir -p "$cache" "$out/licenses" "$out/host/x11/node_modules/os-homedir"
asset() {
    if [ ! -f "$cache/$1" ]; then
        curl --fail --location --silent --show-error --retry 3 "$3" -o "$tmp/$1.part"
        printf '%s  %s\n' "$2" "$tmp/$1.part" | sha256sum -c -
        mv "$tmp/$1.part" "$cache/$1"
    fi
    printf '%s  %s\n' "$2" "$cache/$1" | sha256sum -c -
}
asset fonts.deb 8892669e51aab4dc56682c8e39d8ddb7d70fad83c369344e1e240bf3ca22bb76 \
    https://deb.debian.org/debian/pool/main/f/fonts-dejavu/fonts-dejavu-core_2.37-6_all.deb
asset x11.tgz c757865c9f833fa66e027ceb319aafb2895e1bf7d7f3408cc4fbcee38764c31b \
    https://registry.npmjs.org/x11/-/x11-2.3.0.tgz
asset home.tgz 0ee885c8afec352b70b7b65f7ab8e54a912f8ba4c309ae1c106aa4b67cb24475 \
    https://registry.npmjs.org/os-homedir/-/os-homedir-1.0.2.tgz

dpkg-deb -x "$cache/fonts.deb" "$tmp/font"
python3 - "$tmp/font/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf" "$tmp/mono.h" <<'PY'
from pathlib import Path
import sys
font = Path(sys.argv[1]).read_bytes()
with open(sys.argv[2], 'w') as header:
    print('static const unsigned char mono[] = {', file=header)
    for pos in range(0, len(font), 32):
        print(','.join(map(str, font[pos:pos+32])) + ',', file=header)
    print('};', file=header)
PY
cp "$tmp/font/usr/share/doc/fonts-dejavu-core/copyright" "$out/licenses/DejaVu.txt"
cp "$vendor/stb/LICENSE" "$out/licenses/stb.txt"
cp "$vendor/utf8/LICENSE" "$out/licenses/utf8.txt"
tar xzf "$cache/x11.tgz" --strip-components=1 -C "$out/host/x11" package/lib package/package.json package/LICENSE
tar xzf "$cache/home.tgz" --strip-components=1 -C "$out/host/x11/node_modules/os-homedir" \
    package/index.js package/package.json package/license
