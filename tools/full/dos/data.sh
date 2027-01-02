#!/bin/sh
# Reuse the Commander port with the native FreeDOS VFS and RANDOM$ driver.
# Keep the navigator code out of the standalone SQLite and sodium archives.
set -eu
[ "$#" -eq 1 ] || { echo 'usage: sh tools/full/dos/data.sh OUTPUT' >&2; exit 2; }
root=$(cd "$(dirname "$0")/../../.." && pwd)
mkdir -p "$1"
out=$(cd "$1" && pwd)
stage=$(mktemp -d "$out/.data.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
trap 'exit 1' INT TERM HUP
ar=${AR:-i586-pc-msdosdjgpp-ar}
DOS_CC=${CC:-i586-pc-msdosdjgpp-gcc} DOS_AR=$ar \
  sh "$root/dev/k3-work/astra-web/x86/dos/full/data/build.sh" "$stage"
cd "$stage"
"$ar" x libdata.a
test -f sodium1.o
"$ar" rcs libsodium.a entropy.o sodium[0-9]*.o
"$ar" rcs liblmx_sqlite3.a sqlite.o vfs.o
for name in libsodium.a liblmx_sqlite3.a; do
    "$ar" t "$name" > "$name.members"
    test -s "$name.members"
    mv "$name" "$out/"
done
