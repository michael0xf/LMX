#!/bin/sh
# compile-android.sh (haiku, 28 Dec 2026; opus: step 2 of the Android trial). The C is seed/linux/lmx.c of main (blob f2a663eac, SHA-1
# 710f530070fa2e795672c1756e51db3aad6ffb49), copied unchanged to /tmp/k3-coder-haiku-android/lmx.c. Compiled by the NDK r30 clang for API 21 (-O1), only
# to an object here (-c): the errors are listed and grouped by hand. The switches are those of seed/linux/lmx.build for Linux, without the ones that
# only Linux needs (the libraries are for the link step). The C is not changed. Heavy: runs through room_wsl_q.sh only (wait-and-compile.sh waits for the load).
J=/tmp/k3-coder-haiku-android
NDK=/home/mtk/.local/opt/android-ndk
CC=$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android21-clang
cd "$J" || { echo "no job folder $J"; exit 2; }
test -x "$CC" || { echo "no clang: $CC"; exit 2; }
test -f lmx.c || { echo "no lmx.c"; exit 2; }
echo "lmx.c sha1: $(sha1sum lmx.c | cut -d' ' -f1)"
echo "clang: $("$CC" --version | head -n 1)"
SW="-O1 -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1"
echo "switches: $SW"
start=$(date +%s)
"$CC" $SW -c lmx.c -o lmx.o > compile.err 2>&1
rc=$?
echo "compile exit $rc in $(( $(date +%s) - start )) s; error lines: $(grep -c 'error:' compile.err); warning lines: $(grep -c 'warning:' compile.err)"
test -f lmx.o && echo "object: $(ls -l lmx.o | cut -c1-90)"
echo "compile done $(date '+%H:%M:%S')"
