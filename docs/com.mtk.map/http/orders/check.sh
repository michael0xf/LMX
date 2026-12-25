#!/bin/sh
# Test the built application against its own, disposable database.
set -eu
[ "$#" = 1 ] || { echo "check.sh OUT" >&2; exit 2; }
bin=$(cd "$1/product" && pwd)/lmx
[ -x "$bin" ] || exit 2
if [ -f "$1/build.sqlite" ] && command -v sqlite3 >/dev/null 2>&1; then
    mapped=$(sqlite3 -batch -readonly -init /dev/null "$1/build.sqlite" <"$(dirname "$0")/mapping.sql")
    insert=$(sed -n 's/.*"\(INSERT INTO orders[^"]*\)".*/\1/p' "$1/src/modules/orders.lm2")
    if [ -z "$mapped" ] || [ "$mapped" != "$insert" ]; then
        echo "OrderStore: catalogue signature and INSERT disagree" >&2
        exit 1
    fi
    echo "PASS: catalogue matches INSERT"
fi
work=$(mktemp -d)
pid=
cleanup() {
    if [ -n "$pid" ]; then
        kill "$pid" 2>/dev/null || :
        wait "$pid" 2>/dev/null || :
    fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
cd "$work"
start() {
    : >port
    "$bin" >port &
    pid=$!
    n=0
    while [ ! -s port ]; do
        kill -0 "$pid" && [ "$n" -lt 100 ] || { echo "no listener" >&2; exit 1; }
        sleep 0.1
        n=$((n + 1))
    done
    base="http://127.0.0.1:$(head -1 port | tr -d '\r')"
}
request() {
    code=$1 path=$2
    shift 2
    status=$(curl -sS --noproxy '*' --max-time 10 -w '%{http_code}' -D headers -o response "$@" "$base$path")
    printf '%s %s %s\n' "$status" "$path" "$(cat response)"
    [ "$status" = "$code" ] || exit 1
}
stop() {
    request 200 /finish -X POST
    wait "$pid"
    pid=
}
expected='{"id":"A17","sku":"BOOK","qty":2}'
start
request 200 /health
[ "$(cat response)" = ok ]
request 404 /orders/A17
request 415 /orders -H 'Content-Type: text/plain' -d 'id=A17&sku=BOOK&qty=2'
request 400 /orders -d 'id=A17&sku=BOOK&qty=0'
request 400 /orders -d 'id=A17&sku=BOOK&qty=10000'
request 400 /orders -d 'id=A17&sku=BOOK&qty=2a'
request 400 /orders -d 'id=A17&sku=%22&qty=2'
request 400 /orders -d 'id=A17&qty=2'
request 400 /orders -d 'id=A17%00&sku=BOOK&qty=2'
request 400 /orders/A17/other
request 400 /orders -d 'id=012345678901234567890123456789012&sku=BOOK&qty=2'
request 201 /orders -d 'id=A17&sku=BOOK&qty=2'
tr -d '\r' <headers | grep -iqx 'Location: /orders/A17'
tr -d '\r' <headers | grep -iqx 'Content-Type: application/json'
[ "$(cat response)" = "$expected" ]
request 409 /orders -d 'id=A17&sku=OTHER&qty=7'
request 200 /orders/A17
[ "$(cat response)" = "$expected" ]
request 201 /orders -d 'id=B-2&sku=BOOK_2&qty=9999'
request 201 /orders -d 'id=01234567890123456789012345678901&sku=ABC&qty=1'
request 405 /orders/A17 -X DELETE
stop
start
request 200 /orders/A17
[ "$(cat response)" = "$expected" ]
request 200 /orders/B-2
[ "$(cat response)" = '{"id":"B-2","sku":"BOOK_2","qty":9999}' ]
stop
echo "PASS: orders, conflicts, validation and restart"
