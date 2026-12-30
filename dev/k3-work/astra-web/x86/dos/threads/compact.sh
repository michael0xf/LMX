#!/bin/sh
# Test actual kernel thread and mail methods before loading the full graph.
set -eu
[ "$#" = 1 ] || { echo 'usage: compact.sh HOST_TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
tests=$here/../../../../../../lmx-dev/kernel-3/tests
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
ulimit -s 65536
mkdir "$out/checks" "$out/product"
cp "$tests/thread_stack.lm2" "$tests/running_message.lm2" "$out/checks/"
{
    printf '%s\n' 'recipe:' '    start: compact' '    packages: checks' '    product: "lmx.c"'
    cat "$here/../../targets.lm2"
    printf '%s\n' '    checks:'
} >"$out/recipe.lm2"
cat >"$out/main.lm2" <<'LMX'
if: ThreadStackCheck.run() != 0
    return: 1
if: RunningMessageCheck.run() != 0
    return: 2
return: 0
LMX
"$1" "$out/recipe.lm2" "$out" "$out/main.lm2" "$out/product"
sh "$here/../build.sh" "$out/product" "$out/dos"
MEM=${MEM:-32} TIMEOUT=${TIMEOUT:-180} sh "$here/boot.sh" lmx "$out/dos/tool/lmx.exe" "$out/dos/tool/lmx.lmx"
echo 'LMX compact: main and worker stacks, message reference and join PASS'
