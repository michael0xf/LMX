#!/bin/sh
# Linux, full Commander 229. No Tool or precompiled worker required.
set -eu
[ "$#" = 1 ] || { echo "usage: sh check.sh COMMANDER" >&2; exit 2; }
commander=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
child=
cleanup() {
    if [ -n "$child" ]; then kill "$child" 2>/dev/null || :; wait "$child" || :; fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
unset LMX_COMMANDER_SOCKET
cd "$work"
cp "$here"/launch.lmx "$here"/target.lmx .
run() {
    LMX_COMMANDER_PIPE="$PWD/channel" timeout 60 "$commander" --run launch.lmx >out 2>err &
    child=$!
    while [ ! -p channel/reply ] && kill -0 "$child" 2>/dev/null; do sleep .05; done
    if [ -p channel/reply ]; then
        timeout 10 sh -c 'printf "message:\n    op: \"describe\"\n\n" >channel/request && cat channel/reply >reply'
    fi
    rc=0
    wait "$child" || rc=$?
    child=
    cat out err
    test "$rc" = "$1"
    test ! -e channel
    grep -Fxq '    status: "ok"' reply
    grep -Fxq '    service: "LMX Commander"' reply
    grep -Fxq 'target started' out
    rm reply
}
run 80
grep -Fxq '80' out
# A failed R0 stops only its own Thread. The owner can still answer
# describe. Code 8 means that the probe did not receive a method reply.
sed 's/State\\total := .*/State\\total := Missing\\method()/' "$here/target.lmx" >target.lmx
run 8
grep -Fq 'a Thread stops: its main algorithm did not come to its end:' err
grep -Fq 'a call of what is not one method of the program' err
echo 'PASS IDE local API, file Thread, reply and refusal'
