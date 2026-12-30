#!/bin/sh
# Cross-compile the DB navigator, DOS VFS and the project's portable sodium.
set -eu
[ "$#" = 1 ] || { echo 'usage: build.sh OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../../.." && pwd)
lib=$root/lmx-dev/libraries
vendor=$root/third_party/lmx_c99_compact/vendor
sodium=$vendor/libsodium/src/libsodium
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
ar=${DOS_AR:-i586-pc-msdosdjgpp-ar}
if ! "$ar" --version >/dev/null 2>&1; then ar=ar; fi
mkdir -p "$1/inc"
out=$(cd "$1" && pwd)
work=$(mktemp -d "$out/.data.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
# The amalgamation has its own translation unit. Only declarations are needed
# when the original package asks for it from the generated application unit.
echo '#include <sqlite3.h>' >"$out/inc/lmx_sqlite3.c"
cp "$here/port_db_catalogue.h" "$out/inc/"
cp "$vendor/libsodium/LICENSE" "$out/libsodium-LICENSE.txt"
cp "$vendor/sqlite3/PUBLIC_DOMAIN_NOTICE.txt" "$out/sqlite3-PUBLIC-DOMAIN.txt"
python3 "$here/adapt.py" "$root" "$out"
inc="-I$out/inc -I$lib/db -I$lib/db/clients -I$vendor/sqlite3 -I$lib/crypto/include -I$lib/crypto/include/sodium -I$sodium/include -I$sodium/include/sodium -DCONFIGURED=1"
echo "$inc" >"$out/cflags"
compile() {
    "$cc" -std=gnu99 -march=i386 -Os -DNDEBUG -fno-strict-aliasing -I"$here/../../threads" $inc "$@"
}
compile -Wall -Wextra -Werror -c "$here/sqlite_dos.c" -o "$work/vfs.o"
compile -Wall -Wextra -Werror -c "$here/random_dos.c" -o "$work/entropy.o"
for name in page navigator rows transfer; do
    case "$name" in
        page|navigator) file=$out/$name.c ;;
        *) file=$lib/db/$name.c ;;
    esac
    compile -c "$file" -o "$work/$name.o"
done
# This archive and DJGPP libc are called synchronously, with no scheduler
# probes. SQLite does not call the scheduler from inside a transaction.
compile -DSQLITE_OS_OTHER=1 -DSQLITE_THREADSAFE=0 -DSQLITE_DQS=0 -DSQLITE_DISABLE_INTRINSIC=1 \
    -DSQLITE_OMIT_LOAD_EXTENSION=1 -DSQLITE_ENABLE_8_3_NAMES=2 -DSQLITE_TEMP_STORE=3 \
    -DSQLITE_OMIT_WAL=1 -DSQLITE_DEFAULT_MEMSTATUS=0 -DSQLITE_MAX_MMAP_SIZE=0 \
    -c "$vendor/sqlite3/sqlite3.c" -o "$work/sqlite.o"
cat "$lib/crypto/crypto.sources" "$lib/install/install.sources" >"$work/sources"
i=0
while IFS= read -r path || [ -n "$path" ]; do
    case "$path" in
        ''|'#'*|*/randombytes_sysrandom.c) continue ;;
    esac
    src=$vendor/$path
    set --
    case "$path" in
        */sodium/core.c) set -- -Dsodium_init=lmx_dos_sodium_init_native ;;
        */blake2b-compress-ref.c) set -- -I"$(dirname "$src")"; src=$out/blake2b-compress-ref.c ;;
    esac
    i=$((i+1))
    compile "$@" -c "$src" -o "$work/sodium$i.o"
done < "$work/sources"
"$ar" rcs "$work/libdata.a" "$work"/*.o
mv "$work/libdata.a" "$out/"
echo "$out/libdata.a" >"$out/libs"
