#!/bin/sh
# Assemble the redistributable notices without drivers, unrelated desktop
# libraries, local certificates, toolchain executables or their build paths.
set -eu
[ "$#" = 2 ] || { echo "usage: notices.sh DEPS_DIR NOTICES.TXT" >&2; exit 2; }
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../.." && pwd)
deps=$(cd "$1" && pwd)
target=$2
kit=$root/docs/com.mtk.map/http/network/kit
bundle=$root/third_party/lmx_c99_compact
gcc=$bundle/prebuilt/windows-x86_64/licenses
dj=${DJDEV_ZIP:-$deps/djdev205.zip}
digest=4557dfb6c161d326680ae5fa71f0098ac49425a1b11b90a020b83162eb705dda
[ "$(sha256sum < "$dj" | cut -d' ' -f1)" = "$digest" ] ||
    { echo 'Expected https://www.delorie.com/pub/djgpp/current/v2/djdev205.zip' >&2; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP

# Reuse the standard terminal set, including source-level attributions,
# without the musl, SDL, native DB clients or Win32 platform conditions.
mkdir "$tmp/terminal"
LMX_KIT_TARGET=dos sh "$kit/licenses.sh" "$tmp" linux
licenses=$tmp/licenses
cmp "$deps/data/libsodium-LICENSE.txt" "$licenses/libsodium.txt"
cmp "$deps/data/sqlite3-PUBLIC-DOMAIN.txt" "$licenses/sqlite3.txt"
cp "$here/screen/FONT.TXT" "$licenses/DejaVu.txt"
cp "$bundle/LICENSE.integration" "$licenses/LMX-C99.txt"
for file in msf_gif-LICENSE.txt libwebp-COPYING.txt libwebp-PATENTS.txt yxml-COPYING.txt; do
    cp "$deps/libs/$file" "$licenses/"
done
sed -n '/^<pre>/,/^<\/pre>/{ /^</!p; }' "$licenses/ICU-license.html" > "$licenses/ICU-license.txt"
rm "$licenses/ICU-license.html"
for file in copying.dj copying copying.lib; do
    unzip -p "$dj" "$file" > "$licenses/DJGPP-$file.txt"
done
cp "$gcc/GPL-3.txt" "$licenses/"
sed -n '/^GCC RUNTIME LIBRARY EXCEPTION$/,/^requirements of the license of GCC\.$/p' \
    "$gcc/GCC_RUNTIME_AND_EXCEPTION.txt" > "$licenses/GCC-Runtime-Exception.txt"
grep -q '^requirements of the license of GCC\.$' "$licenses/GCC-Runtime-Exception.txt"
cp "$deps/watt/WATT.TXT" "$licenses/Watt-32.txt"
mv "$licenses/LMX.txt" "$tmp/"
{
    printf '%s\n' 'LMX Commander for FreeDOS' 'Third-party notices' '' \
      'DJGPP 2.05 runtime and libraries' \
      'https://www.delorie.com/djgpp/' \
      'https://www.delorie.com/pub/djgpp/current/v2/djdev205.zip' \
      'Watt-32 TCP/IP, built by dos/full/watt.sh' \
      'https://github.com/gvanem/Watt-32/tree/9dab1c237f5e3b2c3139aaf4248236cb6dec570c'
    if grep -q '^#define LI_EMBED_CERTS 1$' "$deps/net/install_ca.h"; then
        printf '%s\n' 'Mozilla CA Certificate Program' 'https://www.mozilla.org/en-US/about/governance/policies/security-group/certs/'
    fi
    for file in "$tmp/LMX.txt" "$licenses/"*; do
        test -s "$file"
        printf '\n===== %s =====\n\n' "${file##*/}"
        cat "$file"
    done
} > "$tmp/NOTICES.TXT"
mv "$tmp/NOTICES.TXT" "$target"
