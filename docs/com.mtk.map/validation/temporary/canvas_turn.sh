#!/bin/sh
# From the checkout root, after validation/temporary/build.sh.
set -eu
[ "$#" -eq 3 ] || { echo 'canvas_turn.sh TOOL NEW_DIRECTORY BUILD' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
sh lmx-dev/libraries/check/build.sh "$1" "$2" 'CanvasProbe.start\run()' "$here/canvas_turn.lm2" >&2
work=$(mktemp -d)
pid=
cleanup() {
    if [ -n "$pid" ]; then
        kill -INT "$pid" 2>/dev/null || true
        n=0
        while kill -0 "$pid" 2>/dev/null && [ "$n" -lt 30 ]; do
            n=$((n+1))
            sleep .1
        done
        if [ "$n" -eq 30 ]; then kill -KILL "$pid" 2>/dev/null || true; fi
        wait "$pid" 2>/dev/null || true
    fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
# Restore SIGINT in the background process so web.py closes its engine on exit.
TMPDIR=$work env --default-signal=INT python3 -B "$here/web.py" "$3" --example >"$work/url" &
pid=$!
n=0
while [ ! -s "$work/url" ]; do
    n=$((n+1))
    [ "$n" -le 150 ] && kill -0 "$pid" 2>/dev/null || { echo 'Canvas did not start' >&2; exit 1; }
    sleep .1
done
port=$(sed -n 's|^http://127\.0\.0\.1:\([0-9][0-9]*\)/$|\1|p' "$work/url")
[ -n "$port" ] || { echo 'Unexpected Canvas URL' >&2; exit 1; }
CANVAS_PORT=$port CANVAS_CASES=$here/canvas_turn.jsonl "$2/product/lmx"
