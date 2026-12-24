#!/bin/bash
# diag-http.sh (haiku, 24 December 2026): a DIAGNOSTIC compile of the http check application for win32, to list every name the win32 build
# does not have. The first failure of build-http.sh is the missing <strings.h>; here an EMPTY strings.h is put first on the include path of a
# scratch copy (never under docs/), and the warnings of implicit declarations are printed without -Werror, with the linker's undefined names.
# Usage (WSL): bash diag-http.sh <folder made by build-http.sh>
set -u
ROOT=/mnt/c/Nyasha_Planet/LMX
VENDOR=$ROOT/third_party/lmx_c99_compact/vendor
W32=/home/mtk/.local/opt/lmx-tcc-win32
OUT=${1:?folder made by build-http.sh}
mkdir -p "$OUT/stubs" && : > "$OUT/stubs/strings.h" || exit 2
INC="-I$VENDOR/llhttp/include -I$VENDOR/dyad/src"
"$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$OUT/stubs" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" $INC \
  -Wimplicit-function-declaration -Wl,-stack=8388608 -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
  -o "$OUT/diag.exe" "$OUT/out/lmx.c" "$VENDOR"/llhttp/src/*.c "$VENDOR/dyad/src/dyad.c" -lws2_32 > "$OUT/diag.log" 2>&1
echo "diagnostic exit $?"
echo "== implicit declarations (names):"
grep -o "implicit declaration of function '[^']*'" "$OUT/diag.log" | sort | uniq -c | head -n 40
echo "== undefined references (names):"
grep -o "undefined[^:]*: *[^ ]*\|undefined symbol '[^']*'\|undefined reference to .*" "$OUT/diag.log" | sort | uniq -c | head -n 40
echo "== error lines (first 25):"
grep -n "error" "$OUT/diag.log" | head -n 25 | cut -c1-220
echo "log: $(wc -l < "$OUT/diag.log") lines"
