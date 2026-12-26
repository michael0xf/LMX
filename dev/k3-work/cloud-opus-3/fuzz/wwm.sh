#!/bin/sh
# wwm.sh <the service's binary> <first number> <how many> [<folder of the run>]: starts the service /wwm on 127.0.0.1 in a new folder, sends it the letters of door7.lm2 and says how both ended.
# Build the service by docs/com.mtk.map/http/shared/README.md; for the sanitizers with CC="gcc -g -w -fsanitize=address,undefined -fno-sanitize=alignment".
set -u
REPO=$(cd "$(dirname "$0")/../../../.." && pwd); BIN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
W=${4:-$(mktemp -d)}; mkdir -p "$W"; cd "$W" || exit 2
CO3_TOKEN=000102030405060708090a0b0c0d0e0f1011121314151617; export CO3_TOKEN
export ASAN_OPTIONS=detect_leaks=${LEAKS:-0}:exitcode=99 UBSAN_OPTIONS=halt_on_error=1:exitcode=98:print_stacktrace=1
LMX_WWM_LOCAL=1 LMX_WWM_SERVICE=board LMX_WWM_PORT=0 LMX_WWM_TOKEN=$CO3_TOKEN "$BIN" > port 2> err & S=$!
n=0; while [ ! -s port ] && [ $n -lt 100 ]; do sleep 0.2; n=$((n + 1)); done
r0=$(awk '/VmRSS/{print int($2/1024)}' /proc/$S/status)
CO3_PORT=$(head -1 port) CO3_FROM=$2 CO3_COUNT=$3 timeout "${LIMIT:-50}" "$REPO/build/cloud-opus-3/door7/plain.d/lmx" > client; c=$?
if kill -0 $S 2>/dev/null; then echo "the service lives; memory $r0 -> $(awk '/VmRSS/{print int($2/1024)}' /proc/$S/status) MiB"; kill $S; wait $S 2>/dev/null; else wait $S; echo "THE SERVICE ENDED: $?"; fi
echo "client $c: $(grep -a SENT client); $(grep -a '^COUNT' client | awk '$2>=200 || $2==3{printf "%s %s; ", $2, $3}')"; grep -a '^BAD' client | head -5 | cut -c1-160
grep -a -E 'ERROR: Addr|runtime error|^    #[0-6] ' err | sed 's/0x[0-9a-f]* in //' | cut -c1-170 | head -9; echo "$W"
