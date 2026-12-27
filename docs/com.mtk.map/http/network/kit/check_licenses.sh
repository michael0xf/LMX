#!/bin/sh
# Exercise staging only. No compiler, SDK, network or running Commander needed.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../../.." && pwd -P)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
unset OPENSSL_ROOT_DIR LMX_OPENSSL_NOTICE LMX_ZSTD_NOTICE
export HOMEBREW_PREFIX="$tmp/brew"
mkdir -p "$tmp/old/terminal" "$tmp/new/terminal" "$tmp/mac/window" "$tmp/bad/terminal"
mkdir -p "$HOMEBREW_PREFIX/opt/openssl@3"
printf 'Test OpenSSL notice\n' > "$HOMEBREW_PREFIX/opt/openssl@3/LICENSE.txt"

# A repacked binary may have been built with different options.
printf '\000SQLite\000' > "$tmp/old/terminal/lmx_commander"
LMX_DB_CLIENTS=1 sh "$here/licenses.sh" "$tmp/old" linux
test ! -e "$tmp/old/licenses/DB-NOTICES.txt"
grep -Fq '"Trilogy ' "$root/lmx-dev/libraries/db/clients/clients.c"
grep -Fq 'c-ares SRV/TXT lookup' "$root/third_party/lmx_c99_compact/extensions/databases/cmake/mongoc_cares.h"
printf '\000Trilogy sample\000c-ares SRV/TXT lookup\000' > "$tmp/new/terminal/lmx_commander"
LMX_DB_CLIENTS=0 LMX_OPENSSL_NOTICE="$HOMEBREW_PREFIX/opt/openssl@3/LICENSE.txt" \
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
sh "$here/licenses.sh" "$tmp/mac" mac
grep -Fq 'Test OpenSSL notice' "$tmp/mac/licenses/DB-NOTICES.txt"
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
