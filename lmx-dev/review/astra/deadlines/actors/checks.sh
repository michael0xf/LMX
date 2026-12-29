#!/usr/bin/env bash
# Linux. Run with a tool built from the combined input and checks patches.
set -euo pipefail
ulimit -s 65536
tool=$(realpath "${1:?usage: checks.sh TOOL [short|long|measure|components TREE]}")
mode=${2:-short}
case "$mode" in
    short|long|measure) ;;
    components) tree=$(realpath "${3:?components needs the prepared kernel tree}") ;;
    *) exit 2 ;;
esac
root=$(cd "$(dirname "$0")"/../../../../.. && pwd)
original="$root/lmx-dev/kernel-3/tests/refused_test_zero.lm2"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir src src/test
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >src/recipe.lm2
if [[ "$mode" == components ]]; then
    cp -r "$tree/lmx-dev/kernel-3/kernel" src/
    sed -i '/^recipe:$/a\    components: kernel' src/recipe.lm2
fi
printf 'TestZero.run()\n' >src/program.lm2
run() {
    local limit=$1 expected=$2 pattern=$3
    local rc=0 output="$PWD/build$limit" bound=360 guard step
    if [[ "$mode" == short ]]; then bound=90; fi
    mkdir -p "$output"
    if [[ "$limit" == hang ]]; then
        guard='1'
        step='counter := 1'
    elif [[ "$limit" == pass ]]; then
        guard='counter < 20'
        step='counter += 1'
    else
        guard="counter < $limit"
        step='counter += 1'
    fi
    sed "s/            return: x > 0/            counter :int 0\n            while: $guard\n                $step\n&/" "$original" >src/test/refused_test_zero.lm2
    if [[ "$limit" == pass ]]; then sed -i 's/value :int 0/value :int 1/' src/test/refused_test_zero.lm2; fi
    if [[ -n ${LMX_ACTOR_LOG:-} ]]; then printf 'n=%s\n' "$limit" >>"$LMX_ACTOR_LOG"; fi
    timeout "$bound" "$tool" "$PWD/src/recipe.lm2" "$PWD/src" "$PWD/src/program.lm2" "$output" >log 2>&1 || rc=$?
    if [[ $rc != "$expected" ]] || ! grep -Fq "$pattern" log; then
        cat log >&2
        echo "expected $expected and '$pattern', got $rc" >&2
        exit 1
    fi
    case "$mode" in
        short) grep -Eq 'tool: text: [1-9][0-9]* bytes taken as stored' log || { cat log; exit 1; } ;;
        long) grep -q 'tool: text: 0 bytes taken as stored' log || { cat log; exit 1; } ;;
    esac
    echo "PASS $mode: $limit -> $rc"
}
if [[ "$mode" == measure ]]; then
    for i in 0 100000 200000 200000; do run "$i" 16 'positive returned 0'; done
else
    run 200000 16 'positive returned 0'
    if [[ "$mode" == short ]]; then run pass 0 'tool: text:'; fi
    if [[ "$mode" == components ]]; then
        run hang 3 'the checks of the build gave no reply'
    else
        run hang 3 'the checks of the build exceeded their deadline'
    fi
fi
