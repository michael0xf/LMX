#!/bin/sh
# dev/k3-work/mac-haiku/http/run_http_app.sh (mac-haiku, 24 December 2026): the http app of docs/com.mtk.map/http/app run on this Mac as its
# README gives it, with the tool of one commit (its b folder: lmx, lmx.lmx, lmx.build) and TinyCC in place of GCC.
#   1 the tool translates check/program.lm2 with check/recipe.lm2 and the modules http.lm2 and site.lm2;
#   2 TinyCC builds the vendor sources llhttp and dyad as they are (no -Werror for them), then the product with the Mac switches of the tool;
#   3 the program starts on 127.0.0.1 with the port the system gives and prints it;
#   4 one exchange: GET /hello with curl (the port of this run only);
#   5 the stop is the app's own: POST /finish, whose handler calls http.control\drain;
#   6 the program must end with 0; if it does not end, this script kills it and reports it;
#   7 nothing is left: the process and its port are checked, and a trap kills the process if the script stops early.
# Only 127.0.0.1 is used. Nothing under docs/ is changed.
#   sh dev/k3-work/mac-haiku/http/run_http_app.sh <Tool b folder> <work folder, outside the repository, not there yet>
set -u
ROOT=$(pwd)
T=$(cd "${1:?the Tool folder}" && pwd) || exit 2
P=${2:?the work folder, outside the repository, not there yet}
case "$P" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $P" >&2; exit 2 ;; esac
[ ! -e "$P" ] || { echo "the work folder is there already: $P" >&2; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
APP=docs/com.mtk.map/http/app
V=third_party/lmx_c99_compact/vendor
mkdir -p "$P/src/modules" "$P/out" "$P/clib" || exit 2
cp "$APP/http.lm2" "$APP/check/site.lm2" "$P/src/modules/" || exit 2
( cd "$P/out" && "$T/lmx" "$ROOT/$APP/check/recipe.lm2" "$P/src" "$ROOT/$APP/check/program.lm2" "$P/out" ) > "$P/translate.out" 2> "$P/translate.err"
t=$?
echo "1 translate by the Tool: exit $t"
[ "$t" = 0 ] || { head -n 4 "$P/translate.err"; exit "$t"; }
SW=$(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')
LIBS=$(sed -n 's/^mac\.libraries=//p' "$T/lmx.build" | tr -d '\r')
for f in "$V/llhttp/src/api.c" "$V/llhttp/src/http.c" "$V/llhttp/src/llhttp.c" "$V/dyad/src/dyad.c"; do
    n=$(basename "$f" .c)
    "$TCC" -pthread -D_GNU_SOURCE -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 -I"$V/llhttp/include" -I"$V/dyad/src" -c "$f" -o "$P/clib/$n.o" > "$P/clib/$n.out" 2>&1
    c=$?
    [ "$c" = 0 ] || { echo "2 vendor $n: exit $c"; head -n 4 "$P/clib/$n.out"; exit "$c"; }
done
echo "2 vendor sources llhttp and dyad: built"
"$TCC" $SW -I"$V/llhttp/include" -I"$V/dyad/src" $LIBS -o "$P/out/app" "$P/out/lmx.c" "$P/clib/api.o" "$P/clib/http.o" "$P/clib/llhttp.o" "$P/clib/dyad.o" > "$P/cc.out" 2>&1
c=$?
echo "2 product built by TinyCC: exit $c"
[ "$c" = 0 ] || { head -n 6 "$P/cc.out"; exit "$c"; }
# the program reads its text beside the executable, under the executable's name with the ending .lmx
cp "$P/out/lmx.lmx" "$P/out/app.lmx" || exit 2
"$P/out/app" < /dev/null > "$P/run.out" 2> "$P/run.err" &
pid=$!
trap 'kill $pid 2>/dev/null' EXIT
PORT=
i=0
while [ "$i" -lt 100 ] && [ -z "$PORT" ]; do
    kill -0 "$pid" 2>/dev/null || break
    sleep 0.2
    PORT=$(head -n 1 "$P/run.out" 2>/dev/null | tr -d '\r')
    i=$((i + 1))
done
case "$PORT" in
    ''|*[!0-9]*) echo "3 no port printed by the program (pid $pid)"; kill "$pid" 2>/dev/null; exit 3 ;;
esac
echo "3 started on 127.0.0.1: port $PORT (pid $pid), printed by the program"
curl -sS -i --max-time 10 "http://127.0.0.1:$PORT/hello" > "$P/get-hello.http" 2> "$P/curl1.err"
echo "4 GET /hello: curl exit $?"
cat "$P/get-hello.http"
echo
curl -sS -i --max-time 10 -X POST -H 'Content-Length: 0' "http://127.0.0.1:$PORT/finish" > "$P/post-finish.http" 2> "$P/curl2.err"
echo "5 POST /finish (the app's own stop, http.control\drain): curl exit $?"
cat "$P/post-finish.http"
echo
i=0
while kill -0 "$pid" 2>/dev/null && [ "$i" -lt 100 ]; do
    sleep 0.1
    i=$((i + 1))
done
if kill -0 "$pid" 2>/dev/null; then
    echo "6 NOT ENDED after the drain: killing pid $pid"
    kill "$pid" 2>/dev/null
    wait "$pid" 2>/dev/null
    exit 4
fi
wait "$pid"
r=$?
trap - EXIT
echo "6 program exit: $r"
echo "program output:"; cat "$P/run.out"
[ -s "$P/run.err" ] && { echo "stderr:"; head -n 5 "$P/run.err"; }
echo "7 process left: $(kill -0 "$pid" 2>/dev/null && echo yes || echo no); listener left on port $PORT: $(lsof -nP -iTCP:"$PORT" -sTCP:LISTEN 2>/dev/null | wc -l | tr -d ' ') line(s)"
exit "$r"
