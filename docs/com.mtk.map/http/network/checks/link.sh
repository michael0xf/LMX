#!/bin/sh
# Finite, fresh-journal network runs. The separate soak test owns --seconds and --aged.
set -eu
usage() { echo 'link.sh TOOL TREE [--steps 8..100000] [--seed UINT32]' >&2; exit 2; }
[ "$#" -ge 2 ] || usage
tool=$1
CHECK_EXE=$(realpath "$2")
shift 2
CHECK_CLIENT=$CHECK_EXE
base=$(dirname "$CHECK_EXE")
if [ "$(basename "$base")" = product ]; then base=$(dirname "$base"); fi
if [ "$(basename "$base")" = tree ] && [ -x "$base/../client/lmx" ]; then
    CHECK_CLIENT=$(realpath "$base/../client/lmx")
fi
CHECK_SEED=35
CHECK_STEPS=1000
while [ "$#" -gt 0 ]; do
    [ "$#" -ge 2 ] || usage
    case "$1" in
        --seed) CHECK_SEED=$2 ;;
        --steps) CHECK_STEPS=$2 ;;
        *) usage ;;
    esac
    shift 2
done
case "$CHECK_SEED" in ''|*[!0-9]*) usage ;; esac
case "$CHECK_STEPS" in ''|*[!0-9]*) usage ;; esac
[ "$CHECK_SEED" -le 4294967295 ] && [ "$CHECK_STEPS" -ge 8 ] && [ "$CHECK_STEPS" -le 100000 ] || usage
here=$(cd "$(dirname "$0")" && pwd)
CHECK_FIXTURE=$(cat "$here/link.json")
unset CHECK_COMPACT
export CHECK_EXE CHECK_CLIENT CHECK_SEED CHECK_STEPS CHECK_FIXTURE
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=lmx-dev/libraries
sh "$lib/check/pty/build.sh" "$tool" "$work/build" 'MixLink.start\run()' \
    "$here/mix_session.lm2" "$lib/check/pty/loopback.lm2" "$here/relay.lm2" \
    "$here/link.lm2" "$here/proof.lm2" "$lib/check/fixtures.lm2" "$lib/check/choices.lm2" \
    "$lib/process/live/live.lm2" "$lib/door/json/values.lm2"
mkdir "$work/run"
CHECK_WORK="$work/run" "$work/build/product/lmx"
