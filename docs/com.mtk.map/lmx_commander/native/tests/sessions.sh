#!/bin/sh
# From the repository root. All commands run in the test's disposable directory.
set -eu
[ "$#" = 1 ] || { echo "usage: sessions.sh TOOL" >&2; exit 2; }
here=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$1")
vt=$root/third_party/lmx_c99_compact/vendor/libvterm
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT HUP TERM
mkdir -p "$tmp/src/modules" "$tmp/product" "$tmp/home"
cp "$here/sessions.lm2" "$here/extra_activity.lm2" "$here/../ports/vterm.lm2" "$here/tests/sessions_check.lm2" "$tmp/src/modules/"
cat "$here/ssh.lm2" >> "$tmp/src/modules/sessions.lm2"
printf '%s\n' 'SessionCheck.start\run()' > "$tmp/program.lm2"
"$tool" "$here/../../validation/native/recipe.lm2" "$tmp/src" "$tmp/program.lm2" "$tmp/product"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
vendor=$root/third_party/lmx_c99_compact/vendor
https=$root/lmx-dev/libraries/install/https
target=linux
if [ "$(uname -s)" = Darwin ]; then target=mac; fi
LMX_CHAT=1 sh "$https/build.sh" "$tmp/https"
sh "$here/ssh_build.sh" "$vendor" "$tmp/ssh" "$target" "$https"
${CC:-tcc} $CFLAGS -std=c99 -DLIBSSH2_STATIC -I"$here" -I"$vt/include" -I"$https" \
    -I"$tmp/ssh/include" -I"$vendor/mbedtls/include" -I"$vendor/curl/include" -I"$vendor/sqlite3" \
    -o "$tmp/product/lmx" "$tmp/product/lmx.c" "$vt/src/"*.c "$vendor/sqlite3/lmx_sqlite3.c" \
    "$tmp/ssh/"*.o $(cat "$tmp/https/libs") $LIBS
# All SSH checks run before the first TCP tick with an isolated database.
cd "$tmp/home"
printf '%s\n' 'include: fixture' > example.txt
export LMX_APP_DIR=$PWD HOME=$PWD LC_ALL=${LMX_TEST_UTF8:-C.UTF-8} LESS= LESSHISTFILE=- LESSSECURE=1
python3 -B -c 'import subprocess, sys; sys.exit(subprocess.run(["../product/lmx"], timeout=90).returncode)'
