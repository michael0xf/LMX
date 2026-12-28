#!/bin/sh
# tcc (helper, 28 December 2026; mended the same day after opus's checks and the two reviewers' findings): the launcher of the Linux wheel's tcc. Install
# it as the file `tcc` beside the folder `tcc_dist`, which is the wheel's tccbox-2025.10.27.data/purelib/tccbox/tcc_dist copied as it is (bin/, include/,
# lib/). Then `tcc hello.c -o hello` works with NO flags.
# What it adds, found on this system at run time:
#   -B   the tcc's own library folder (its stddef.h and libtcc1.a), which the wheel's tcc does not find by itself;
#   -I   the multiarch include folder, when it exists (/usr/include/<arch>-linux-gnu), unless -nostdinc is given;
#   -L   the folder of the start files and the C library: the first usual folder with crt1.o, crti.o, crtn.o and libc.so.
# The mode is chosen by the arguments. An input file is an argument that is not an option and not the value of one (-o, -I, -D, -U, -L, -B, -x, -bt, ...).
#   pass    the arguments go to the wheel's tcc unchanged: the tool mode -ar (first argument), and every run without an input file (-v, -h,
#           --version, -print-search-dirs, no arguments), which build nothing and must print what the wheel prints;
#   link    an input file, and none of -c, -E, -S, -run, -r, -nostdlib: -nostdlib with crt1.o and crti.o by full path, the user's arguments,
#           libtcc1.a, -lc, crtn.o;
#   shared  an input file, -shared, and none of the others: the same with crti.o only (a library has no main);
#   other   an input file, and one of -c, -E, -S, -run, -r, -nostdlib: only -B, -I and -L are added.
# Tested on Ubuntu jammy only (see the table, section 3.9).
set -u
SELF=$(readlink -f "$0" 2>/dev/null || echo "$0")
HERE=$(cd "$(dirname "$SELF")" && pwd)
TCC="$HERE/tcc_dist/bin/tcc"
TCCLIB="$HERE/tcc_dist/lib/tcc"
if [ ! -x "$TCC" ]; then
    echo "tcc: no compiler at $TCC" >&2
    exit 2
fi
# the tool mode -ar takes its arguments as they are
case "${1-}" in
    -ar) exec "$TCC" "$@" ;;
esac
MULTI=$(uname -m)-linux-gnu
CRT=
for d in "/usr/lib/$MULTI" /usr/lib64 /usr/lib /lib64 /lib; do
    if [ -f "$d/crt1.o" ] && [ -f "$d/crti.o" ] && [ -f "$d/crtn.o" ] && [ -f "$d/libc.so" ]; then
        CRT=$d
        break
    fi
done
NOSTD=0
NOSTDINC=0
SHARED=0
INPUT=0
SKIP=0
for a in "$@"; do
    if [ "$SKIP" = 1 ]; then
        SKIP=0
        continue
    fi
    case "$a" in
        -o|-I|-D|-U|-L|-B|-x|-bt|-include|-isystem|-idirafter|-iprefix|-iwithprefix|-MF|-MT) SKIP=1 ;;
        -c|-E|-S|-run|-r|-nostdlib) NOSTD=1 ;;
        -nostdinc) NOSTDINC=1 ;;
        -shared) SHARED=1 ;;
        -*) ;;
        *) INPUT=1 ;;
    esac
done
# without an input file tcc builds nothing: the arguments go to it unchanged
if [ "$INPUT" = 0 ]; then
    exec "$TCC" "$@"
fi
EXTRA=
if [ "$NOSTDINC" = 0 ] && [ -d "/usr/include/$MULTI" ]; then EXTRA="-I/usr/include/$MULTI"; fi
if [ -n "$CRT" ]; then EXTRA="$EXTRA -L$CRT"; fi
if [ "$NOSTD" = 0 ]; then
    if [ -z "$CRT" ]; then
        echo "tcc: no crt1.o, crti.o, crtn.o and libc.so in the usual folders; install the C library's development files" >&2
        exit 2
    fi
    if [ "$SHARED" = 1 ]; then
        exec "$TCC" "-B$TCCLIB" $EXTRA -nostdlib "$CRT/crti.o" "$@" "$TCCLIB/libtcc1.a" -lc "$CRT/crtn.o"
    fi
    exec "$TCC" "-B$TCCLIB" $EXTRA -nostdlib "$CRT/crt1.o" "$CRT/crti.o" "$@" "$TCCLIB/libtcc1.a" -lc "$CRT/crtn.o"
fi
exec "$TCC" "-B$TCCLIB" $EXTRA "$@"
