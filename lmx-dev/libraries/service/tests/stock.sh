#!/bin/sh
# The key is the second field, GET has a different prefix and there are two ranges.
set -eu
[ "$#" = 1 ] || { echo "stock.sh OUT" >&2; exit 2; }
bin=$(cd "$1/product" && pwd)/lmx
[ -x "$bin" ] || exit 2
. "$(dirname "$0")/http.sh"
start
request 200 /ready
request 404 /health
request 404 /orders/A17
request 400 /depot/lookup/Z7
request 404 /depot/lookup/B7
request 400 /stock/add -d 'lot=B7&depot=AC&aisle=1&units=0'
request 400 /stock/add -d 'lot=B7&depot=AC&aisle=2&units=71'
request 400 /stock/add -d 'lot=B7&depot=A&aisle=2&units=0'
request 400 /stock/add -d 'lot=B7&depot=A%00B&aisle=2&units=0'
request 400 /stock/add -d 'lot=B7&depot=AC&aisle=2'
request 201 /stock/add -d 'lot=B7&depot=AC&aisle=2&units=0'
tr -d '\r' <headers | grep -iqx 'Location: /depot/lookup/B7'
expected='{"units":0,"lot":"B7","depot":"AC","aisle":2}'
[ "$(cat response)" = "$expected" ]
request 409 /stock/add -d 'units=70&lot=B7&depot=AA&aisle=9'
request 201 /stock/add -d 'units=70&lot=ABC123&depot=AA&aisle=9'
request 200 /depot/lookup/B7
[ "$(cat response)" = "$expected" ]
stop
[ -s stock.db ] && [ ! -e orders.sqlite ] || exit 1
if command -v sqlite3 >/dev/null 2>&1; then
    sqlite3 -batch -init /dev/null stock.db "UPDATE stock SET depot='AB'||char(0)||'C' WHERE lot='B7'"
    start
    request 503 /depot/lookup/B7
    request 200 /depot/lookup/ABC123
    [ "$(cat response)" = '{"units":70,"lot":"ABC123","depot":"AA","aisle":9}' ]
    stop
fi
echo "PASS: independent stock application, ranges and custom routes"
