#!/bin/sh
# build-x86_64.sh (haiku, 28 December 2026; opus: the same C for android-x86_64, API 21: compile and link only, then a native try of the static start).
# The C is /tmp/k3-coder-haiku-android/lmx.c (SHA-1 710f530070fa2e795672c1756e51db3aad6ffb49, seed of main, unchanged). The switches are those of
# compile-android.sh. The text of the tool is the one of the arm64 binary (lmx-android.lmx), copied beside the x86_64 binary as its own text.
J=/tmp/k3-coder-haiku-android
NDK=/home/mtk/.local/opt/android-ndk
CC=$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/x86_64-linux-android21-clang
cd "$J" || { echo "no job folder"; exit 2; }
test -x "$CC" || { echo "no clang: $CC"; exit 2; }
test "$(sha1sum lmx.c | cut -d' ' -f1)" = 710f530070fa2e795672c1756e51db3aad6ffb49 || { echo "lmx.c is not the seed of main"; exit 2; }
echo "clang: $("$CC" --version | head -n 1)"
SW="-O1 -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1"
mkdir -p x86_64 || exit 2
cd x86_64 || exit 2
s=$(date +%s)
"$CC" $SW -c ../lmx.c -o lmx.o > compile.err 2>&1 < /dev/null
rc=$?
echo "compile exit $rc in $(( $(date +%s) - s )) s; error lines $(grep -c 'error:' compile.err); warning lines $(grep -c 'warning:' compile.err); object $(stat -c %s lmx.o 2>/dev/null) bytes"
s=$(date +%s)
"$CC" -static -o lmx-android-x86_64 lmx.o -lm > link.err 2>&1 < /dev/null
rc=$?
echo "link exit $rc in $(( $(date +%s) - s )) s; binary $(stat -c %s lmx-android-x86_64 2>/dev/null) bytes; $(readelf -h lmx-android-x86_64 2>/dev/null | grep -E 'Machine' | sed 's/  */ /g')"
cp ../lmx-android.lmx lmx-android-x86_64.lmx || { echo "no text copy"; exit 2; }
s=$(date +%s)
timeout 120 ./lmx-android-x86_64 > run.out 2> run.err < /dev/null
rc=$?
echo "native start, no arguments: exit $rc after $(( $(date +%s) - s )) s; stdout $(wc -c < run.out) bytes; stderr $(wc -c < run.err) bytes"
head -c 300 run.out | tr -d '\r'
head -c 300 run.err | tr -d '\r'
echo "build x86_64 done $(date '+%H:%M:%S')"
