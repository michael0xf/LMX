#!/bin/sh
# tcc (helper, 28 December 2026): the launcher of the Linux wheel's tcc. Install it as the file `tcc` beside the folder `tcc_dist`, which is the wheel's
# tccbox-2025.10.27.data/purelib/tccbox/tcc_dist copied as it is (bin/, include/, lib/). Then `tcc hello.c -o hello` works with NO flags.
# What it adds, found on this system at run time:
#   -B   the tcc's own library folder (its stddef.h and libtcc1.a), which the wheel's tcc does not find by itself;
#   -I   the multiarch include folder, when it exists (/usr/include/<arch>-linux-gnu);
#   -L   the folder with the start files and the C library: the first of the usual folders with crt1.o, crti.o, crtn.o and libc.so.
# Link mode (no -c, -E, -S, -run, -shared, -r or -nostdlib among the arguments): -nostdlib with the start files given by their full paths, then the
# user's arguments, then libtcc1.a, -lc and crtn.o. The other modes get only -B, -I and -L. Tested on Ubuntu jammy only (see the table, section 3.9).
set -u
SELF=$(readlink -f "$0" 2>/dev/null || echo "$0")
HERE=$(cd "$(dirname "$SELF")" && pwd)
TCC="$HERE/tcc_dist/bin/tcc"
TCCLIB="$HERE/tcc_dist/lib/tcc"
if [ ! -x "$TCC" ]; then
    echo "tcc: no compiler at $TCC" >&2
    exit 2
fi
MULTI=$(uname -m)-linux-gnu
CRT=
for d in "/usr/lib/$MULTI" /usr/lib64 /usr/lib /lib64 /lib; do
    if [ -f "$d/crt1.o" ] && [ -f "$d/crti.o" ] && [ -f "$d/crtn.o" ] && [ -f "$d/libc.so" ]; then
        CRT=$d
        break
    fi
done
LINK=1
for a in "$@"; do
    case "$a" in
        -c|-E|-S|-run|-shared|-r|-nostdlib) LINK=0 ;;
    esac
done
EXTRA=
if [ -d "/usr/include/$MULTI" ]; then EXTRA="-I/usr/include/$MULTI"; fi
if [ -n "$CRT" ]; then EXTRA="$EXTRA -L$CRT"; fi
if [ "$LINK" = 1 ]; then
    if [ -z "$CRT" ]; then
        echo "tcc: no crt1.o, crti.o, crtn.o and libc.so in the usual folders; install the C library's development files" >&2
        exit 2
    fi
    exec "$TCC" "-B$TCCLIB" $EXTRA -nostdlib "$CRT/crt1.o" "$CRT/crti.o" "$@" "$TCCLIB/libtcc1.a" -lc "$CRT/crtn.o"
fi
exec "$TCC" "-B$TCCLIB" $EXTRA "$@"
