#!/usr/bin/env bash
# Plain tests on every host. Linux adds a short quarantine audit when the guard is available.
set -euo pipefail
[[ $# = 1 ]] || { echo "usage: bash $0 TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
cd "$(git -C "$here" rev-parse --show-toplevel)"
export CPATH="$PWD/third_party/sljit/sljit_src${CPATH:+:$CPATH}"
mail="$here/../mail"
gc="$here/../collection/turns"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -s 65536
guard=
source_guard=dev/k3-work/helper/guard/guard.c
if [[ $(uname -s) != Linux ]]; then
    echo "SKIP quarantine: the guard requires Linux/glibc"
elif [[ ! -f $source_guard ]]; then
    echo "SKIP quarantine: $source_guard is unavailable"
else
    guard="$tmp/guard.so"
    gcc -O2 -fPIC -shared "$source_guard" -o "$guard"
fi
for x in lifetime return endturn native-exit copies; do
    bash "$mail/check-actor.sh" "$tool" "$x" | tee "$tmp/$x.log"
    grep -Eq "^$x PASS \(exit [0-9]+\)$" "$tmp/$x.log" || {
        echo "Missing actor verdict for $x" >&2
        exit 1
    }
done
for x in gate-close handoff stress idle; do bash "$mail/stress.sh" "$tool" "$x"; done
bash "$mail/timers/check.sh" "$tool"
LMX_GUARD="$guard" bash "$gc/check-turns.sh" "$tool"
bash "$gc/check-release.sh" "$tool"
