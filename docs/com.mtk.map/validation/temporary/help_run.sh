#!/bin/sh
# From the checkout root. Keep every write, including the SQLite downloads,
# in a fresh copy of the articles and the service's private launch files.
set -eu
[ "$#" -eq 3 ] || { echo 'help_run.sh DRIVER APP DIRECTORY' >&2; exit 2; }
driver=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
app=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
pid=
cleanup() {
    if [ -n "$pid" ]; then kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
cp docs/com.mtk.map/lmx_commander/examples/keys.lmx docs/com.mtk.map/lmx_commander/examples/endpoint.md \
    docs/runtime_server/fixtures/catalogue/queries/00_validate.sql \
    "$3/keys.sqlite" "$3/build.sqlite" "$here/help_messages.json" "$work/"
for file in text_api.lmx session.md; do
    if [ -f "$3/$file" ]; then cp "$3/$file" "$work/"; fi
done
cd "$work"
for var in $(env | sed -n 's/^\(LMX_MCP_[A-Za-z0-9_]*\)=.*/\1/p'); do unset "$var"; done
"$app" >startup &
pid=$!
n=0
while [ ! -f startup ] || [ "$(wc -l <startup)" -lt 3 ]; do
    n=$((n+1))
    [ "$n" -le 300 ] && kill -0 "$pid" 2>/dev/null || { echo 'Commander help did not start' >&2; exit 1; }
    sleep .1
done
"$driver"
n=0
while kill -0 "$pid" 2>/dev/null; do
    n=$((n+1))
    [ "$n" -le 50 ] || { echo 'Commander help did not stop' >&2; exit 1; }
    sleep .1
done
wait "$pid"
pid=
echo 'Commander help OK'
