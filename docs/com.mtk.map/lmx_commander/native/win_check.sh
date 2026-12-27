#!/bin/sh
# Native with Git Bash or cross-build on a POSIX host. Only run PE on Windows.
set -eu
. "$(dirname "$0")/build_options.sh"
[ "$#" = 2 ] || { echo "usage: sh win_check.sh [--no-graphics] [--no-audio] TOOL NEW_DIRECTORY" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
case $(uname -s) in
    MINGW*|MSYS*|CYGWIN*) native=1; CC=${CC:-tcc} ;;
    *) native=0; CC=${CC:-x86_64-win32-tcc} ;;
esac
export CC TARGET=win
mkdir "$2"
out=$(cd "$2" && pwd)
sh "$here/build.sh" -- "$1" "$out"
for test in files sessions console; do
    "$CC" -Wimplicit-function-declaration -Werror -I"$here/win" \
        "$here/win/test_$test.c" -o "$out/test_$test.exe" -lkernel32
done
cp "$here/win/check.cmd" "$out/"
test -s "$out/lmx_commander.lmx"
if [ "$native" = 1 ]; then
    (cd "$out"; MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c check.cmd)
else
    for exe in "$out"/*.exe; do
        # Follow e_lfanew to the PE signature and IMAGE_FILE_MACHINE_AMD64.
        offset=$(od -An -tu4 -j60 -N4 "$exe" | tr -d " ")
        signature=$(od -An -tx1 -j "$offset" -N6 "$exe" | tr -d ' \n')
        [ "$signature" = 504500006486 ] || { echo "Not PE x64: $exe" >&2; exit 1; }
    done
    echo "PASS PE x64 build and file headers"
    echo "SKIP execution on $(uname -s). Run check.cmd in $out on Windows."
fi
