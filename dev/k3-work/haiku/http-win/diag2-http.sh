#!/bin/bash
# diag2-http.sh (haiku, 24 December 2026): the next step of the diagnostic compile of the http application for win32. In a SCRATCH copy of the
# generated lmx.c, <winsock2.h> is put first (the name SOCKET of dyad.h is declared there and not by the win32 <windows.h>); the stub
# strings.h of diag-http.sh stays first on the include path. Prints the implicit declarations, the undefined names and the first errors.
# Usage (WSL): bash diag2-http.sh <folder made by build-http.sh>
set -u
ROOT=/mnt/c/Nyasha_Planet/LMX
VENDOR=$ROOT/third_party/lmx_c99_compact/vendor
W32=/home/mtk/.local/opt/lmx-tcc-win32
OUT=${1:?folder made by build-http.sh}
mkdir -p "$OUT/diag2" || exit 2
{ echo '#include <winsock2.h>'; cat "$OUT/out/lmx.c"; } > "$OUT/diag2/lmx.c" || exit 2
INC="-I$VENDOR/llhttp/include -I$VENDOR/dyad/src"
"$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$OUT/stubs" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" $INC \
  -Wimplicit-function-declaration -Wl,-stack=8388608 -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
  -D'__builtin_unreachable()=((void)0)' \
  -o "$OUT/diag2/diag.exe" "$OUT/diag2/lmx.c" "$VENDOR"/llhttp/src/*.c "$VENDOR/dyad/src/dyad.c" -lws2_32 > "$OUT/diag2/diag.log" 2>&1
echo "diagnostic 2 exit $?"
echo "== implicit declarations (names):"
grep -o "implicit declaration of function '[^']*'" "$OUT/diag2/diag.log" | sort | uniq -c | head -n 40
echo "== undefined names:"
grep -o "undefined[^']*'[^']*'" "$OUT/diag2/diag.log" | sort | uniq -c | head -n 40
echo "== error lines (first 25):"
grep -n "error" "$OUT/diag2/diag.log" | head -n 25 | cut -c1-220
echo "log: $(wc -l < "$OUT/diag2/diag.log") lines"
