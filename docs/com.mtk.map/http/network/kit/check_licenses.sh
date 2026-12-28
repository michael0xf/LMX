#!/bin/sh
# Exercise staging only. No compiler, SDK, network or running Commander needed.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
unset LMX_OPENSSL_NOTICE LMX_ZSTD_NOTICE LMX_KIT_TARGET MUSL_COPYRIGHT
mkdir -p "$tmp/old/terminal" "$tmp/new/terminal" "$tmp/mac/window" "$tmp/bad/terminal"
printf 'Test OpenSSL notice\n' > "$tmp/other-LICENSE.txt"

# A repacked binary may have been built with different options.
printf '\000SQLite\000' > "$tmp/old/terminal/lmx_commander"
LMX_DB_CLIENTS=1 sh "$here/licenses.sh" "$tmp/old" linux
cmp "$root/third_party/lmx_c99_compact/vendor/libssh2/COPYING" "$tmp/old/licenses/libssh2.txt"
for name in qoi stb quirc dr_libs; do
    cmp "$root/third_party/lmx_c99_compact/vendor/$name/LICENSE" "$tmp/old/licenses/$name.txt"
done
cat "$root/third_party/lmx_c99_compact/vendor/kissfft/COPYING" \
    "$root/third_party/lmx_c99_compact/vendor/kissfft/LICENSES/BSD-3-Clause" | cmp - "$tmp/old/licenses/kissfft.txt"
test -s "$tmp/old/licenses/miniaudio.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/qrcodegen/LICENSE_NOTICE.txt" "$tmp/old/licenses/qrcodegen.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/libtiff/LICENSE.md" "$tmp/old/licenses/libtiff.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/pdfio/LICENSE" "$tmp/old/licenses/pdfio.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/pdfio/NOTICE" "$tmp/old/licenses/pdfio-NOTICE.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/xlsxio/LICENSE.txt" "$tmp/old/licenses/xlsxio.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/geodesic/LICENSE.txt" "$tmp/old/licenses/geodesic.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/expat/COPYING" "$tmp/old/licenses/expat.txt"
cmp "$root/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/LICENSE.Info-Zip" "$tmp/old/licenses/Info-Zip.txt"
grep -Fq 'Gilles Vollant' "$tmp/old/licenses/NOTICES.txt"
test ! -e "$tmp/old/licenses/DB-NOTICES.txt"
test ! -e "$tmp/old/licenses/musl.txt"
mkdir "$tmp/static"
LMX_KIT_TARGET=static sh "$here/licenses.sh" "$tmp/static" linux
cmp "$here/portability/musl-COPYRIGHT.txt" "$tmp/static/licenses/musl.txt"
grep -Fq '"Trilogy ' "$root/lmx-dev/libraries/db/clients/clients.c"
grep -Fq 'c-ares SRV/TXT lookup' "$root/third_party/lmx_c99_compact/extensions/databases/cmake/mongoc_cares.h"
printf '\000Trilogy sample\000c-ares SRV/TXT lookup\000' > "$tmp/new/terminal/lmx_commander"
LMX_DB_CLIENTS=0 LMX_OPENSSL_NOTICE="$tmp/other-LICENSE.txt" \
    sh "$here/licenses.sh" "$tmp/new" linux
db=$tmp/new/licenses/DB-NOTICES.txt
for text in 'MySQL (Trilogy)' 'PostgreSQL Database Management System' 'MongoDB, Inc.' \
    'END OF TERMS AND CONDITIONS' 'libmongoc' 'jsonsl' 'utf8proc' 'Test OpenSSL notice' \
    'c-ares (MIT)' 'cares/src/lib/inet_ntop.c' 'cares/src/lib/inet_net_pton.c' \
    'cares/src/lib/ares_sortaddrinfo.c' 'BSD-3-Clause' 'Brad House'; do
    grep -Fq "$text" "$db"
done
if grep -q '^Zstandard$' "$db"; then exit 1; fi
if grep -q 'cares/src/lib/thirdparty/apple' "$db"; then exit 1; fi
cmp "$tmp/old/licenses/NOTICES.txt" "$tmp/new/licenses/NOTICES.txt"

# The window installer stages just the new window, without the terminal.
printf '\000Trilogy sample\000Unknown frame descriptor\000' > "$tmp/mac/window/lmx_commander"
LMX_NO_AUDIO=1 sh "$here/licenses.sh" "$tmp/mac" mac
test -s "$tmp/mac/licenses/miniaudio.txt"
mkdir -p "$tmp/quiet/window"
printf '%s\n' 'Audio playback is disabled in this build' > "$tmp/quiet/window/lmx_commander.lmx"
mkdir "$tmp/quiet/terminal"
cp "$tmp/quiet/window/lmx_commander.lmx" "$tmp/quiet/terminal/"
LMX_NO_AUDIO=0 sh "$here/licenses.sh" "$tmp/quiet" win
test ! -e "$tmp/quiet/licenses/miniaudio.txt"
test -s "$tmp/quiet/licenses/SDL3.txt"
grep -Fxq 'OpenSSL 3' "$tmp/mac/licenses/DB-NOTICES.txt"
sed -n '/^OpenSSL 3$/,/^Zstandard$/p' "$tmp/mac/licenses/DB-NOTICES.txt" |
    sed '1,2d;$d' | sed '$d' | cmp - "$root/third_party/lmx_c99_compact/vendor/openssl/LICENSE.txt"
grep -Fq 'Zstandard' "$tmp/mac/licenses/DB-NOTICES.txt"
if grep -Fq 'c-ares (MIT)' "$tmp/mac/licenses/DB-NOTICES.txt"; then exit 1; fi
zstd_license=$root/third_party/lmx_c99_compact/vendor/zstd/LICENSE
tail -c "$(wc -c < "$zstd_license" | tr -d ' ')" "$tmp/mac/licenses/DB-NOTICES.txt" | cmp - "$zstd_license"
cp "$tmp/mac/window/lmx_commander" "$tmp/bad/terminal/"
if LMX_ZSTD_NOTICE="$tmp/missing" sh "$here/licenses.sh" "$tmp/bad" mac 2>"$tmp/error"; then
    exit 1
fi
grep -Fq "$tmp/missing" "$tmp/error"
echo 'PASS Commander database notices'
