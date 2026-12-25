#!/bin/sh
# From the repository root. Exercise the compiled generator in isolation.
set -eu
[ "$#" = 1 ] || { echo "usage: reject.sh GENERATOR" >&2; exit 2; }
gen=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
[ -x "$gen" ] || exit 2
sample=$PWD/docs/com.mtk.map/http/orders/service.lmx
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"

# Rejected descriptions must leave no partial program behind.
check() {
    rm -f program.lm2
    status=0
    "$gen" >module.lm2 2>error || status=$?
    if [ "$1" = accept ]; then
        if [ "$status" = 0 ] && [ -s module.lm2 ] && [ -s program.lm2 ]; then return; fi
    elif [ "$status" = 1 ] && [ -s error ] && [ ! -s module.lm2 ] && [ ! -e program.lm2 ]; then
        return
    fi
    echo "$2: expected $1, status $status" >&2
    cat error >&2
    exit 1
}
reject() {
    sed "$2" "$sample" >service.lmx
    check reject "$1"
}

# The sixteenth field must be present in both the record and its insertion.
expand() {
    awk -v count="$1" '/^    rules:/ {
    for (i=4; i<=count; i++)
        printf "        field:\n            name: \"extra%d\"\n            rule: \"code\"\n", i
} { print }' "$sample" >service.lmx
}
expand 16
check accept sixteen
grep -q '^    extra16 :@char' module.lm2
grep -q 'extra16) VALUES(.*?16)' module.lm2
expand 17
check reject seventeen

{ printf '# warehouse\n'; sed 's/port: 0/port: 3 + 4 # folded by the LMX reader/' "$sample"; printf '\n\n'; } >service.lmx
check accept comments
grep -Fq 'http.application\listen(7 ' module.lm2
{ cat "$sample"; printf '\n***\nunterminated\n'; } >service.lmx
check reject unclosed-comment
: >service.lmx
check reject empty
reject empty-name 's/name: "id"/name: ""/'
reject unclosed-string 's/"sku"/"sku/'
reject two-strings 's/"sku"/"sku" "extra"/'
reject nested 's/"sku"/(part: "sku")/'
reject unknown 's/port: 0/listen: 0/'
reject duplicate '/port: 0/p'
reject address 's/127\.0\.0\.1/0.0.0.0/'
reject port 's/port: 0/port: 65536/'
reject call 's/port: 0/port: nextPort()/'
reject filename 's|orders.sqlite|../orders.sqlite|'
reject sql-name 's/table: "orders"/table: "select"/'
reject repeated-name 's/name: "sku"/name: "ID"/'
reject binding 's/name: "sku"/name: "stmt"/'
reject range 's/max: 9999/max: 0/'
reject numeric-key 's/key: "id"/key: "qty"/'
reject alphabet 's/ABC/%BC/'
reject collision 's|/health|/orders/A17|'
reject placeholder 's/{id}/{sku}/'
reject finish 's|/health|/finish|'
echo "PASS: service fields, constants, diagnostics and rejected descriptions"
