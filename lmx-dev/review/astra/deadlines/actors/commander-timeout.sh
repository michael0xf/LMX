#!/bin/sh
# Linux, full Commander. Exercise the debug child and its private NcApi FIFO.
set -eu
[ "$#" = 1 ] || { echo "usage: sh commander-timeout.sh COMMANDER" >&2; exit 2; }
app=$(realpath "$1")
work=$(mktemp -d /tmp/lmx-ide-XXXXXX)
pid=
cleanup() {
    if [ -n "$pid" ]; then kill "$pid" 2>/dev/null || :; wait "$pid" || :; fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
cd "$work"
fail() { cat err out response 2>/dev/null || :; echo "FAIL $*" >&2; exit 1; }
request() {
    action=$1
    shift
    {
        printf 'message:\n    op: "debug"\n    action: "%s"\n' "$action"
        for field do printf '    %s\n' "$field"; done
        printf '\n'
    } >message
    for attempt in $(seq 1 200); do
        timeout 10 sh -c 'cat message >api/request && cat api/reply >response' || fail "$action transport"
        if grep -Fxq '    status: "ok"' response; then return 0; fi
        grep -Fxq '    status: "pending"' response || fail "$action"
        printf 'message:\n    op: "debug"\n    action: "current"\n\n' >message
        sleep .02
    done
    fail "$action timeout"
}
has() { grep -Fq "$1" response || fail "$1"; }
cat >source <<'LMX'
Worker:
    return: int
    calc:
        x :int 0
        while: 1
            x := 1
        return: x
return: Worker\calc()
LMX
count=$(wc -c <source)
id=$(basename "$work" | cut -c9-)
timeout 45 "$app" --run "-d$count:p$id" <source >out 2>err &
pid=$!
while [ ! -p api/reply ]; do kill -0 "$pid" 2>/dev/null || fail "no plain channel"; sleep .05; done
request current
has 'stand: 1'
# Stopping to inspect the code is not a missing worker reply.
sleep 11
request current
has 'stand: 1'
started=$(date +%s)
request continue
has 'outcome: running'
rc=0
wait "$pid" || rc=$?
pid=
elapsed=$(( $(date +%s) - started ))
[ "$elapsed" -ge 9 ] || fail "deadline too soon ($elapsed s)"
[ "$rc" = 2 ] && grep -Fq 'IDE: debug target exceeded its reply deadline' err || fail "expected exit 2, got $rc"
echo "PASS stand for 11 s, then debugger timeout after $elapsed s"
