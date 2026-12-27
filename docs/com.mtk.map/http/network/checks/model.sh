#!/bin/sh
# One build, one or two independent owners. Keep each full trace until cmp.
set -eu
usage() { echo 'model.sh TOOL TREE [--steps 1..1200] [--seed UINT32] [--restart] [--replay]' >&2; exit 2; }
[ "$#" -ge 2 ] || usage
tool=$(realpath "$1")
CHECK_EXE=$(realpath "$2")
shift 2
CHECK_SEED=751
CHECK_STEPS=360
unset CHECK_RESTART
replay=0
while [ "$#" -gt 0 ]; do
    case "$1" in
        --seed) [ "$#" -gt 1 ] || usage; CHECK_SEED=$2; shift ;;
        --steps) [ "$#" -gt 1 ] || usage; CHECK_STEPS=$2; shift ;;
        --restart) export CHECK_RESTART=1 ;;
        --replay) replay=1 ;;
        *) usage ;;
    esac
    shift
done
case "$CHECK_SEED" in ''|*[!0-9]*) usage ;; esac
case "$CHECK_STEPS" in ''|*[!0-9]*) usage ;; esac
[ "$CHECK_SEED" -le 4294967295 ] && [ "$CHECK_STEPS" -gt "${CHECK_RESTART:-0}" ] && [ "$CHECK_STEPS" -le 1200 ] || usage
export CHECK_SEED CHECK_STEPS CHECK_EXE
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=lmx-dev/libraries/check
sh "$lib/build.sh" "$tool" "$work/build" 'MixModel.start\run()' \
    "$here/mix_session.lm2" "$here/model.lm2" "$lib/choices.lm2"
run_model() {
    mkdir "$work/$1"
    CHECK_WORK="$work/$1" "$work/build/product/lmx" >"$work/$1.trace"
}
echo "Mix model seed=$CHECK_SEED steps=$CHECK_STEPS"
run_model first
if [ "$replay" = 1 ]; then
    run_model second
    cmp "$work/first.trace" "$work/second.trace"
    echo 'PASS identical replay'
fi
