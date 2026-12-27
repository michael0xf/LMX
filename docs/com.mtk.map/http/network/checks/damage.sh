#!/bin/sh
# The fault injector belongs to the optional test-disk owner only.
set -eu
[ "$#" = 3 ] || [ "$#" = 2 ] || { echo 'damage.sh TOOL TREE [TEST_DISK_TREE]' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
absolute() { echo "$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")"; }
CHECK_EXE=$(absolute "$2")
CHECK_FIXTURE=$(cat "$here/recovery.json")
export CHECK_EXE CHECK_FIXTURE
unset CHECK_COMPACT CHECK_DISK
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=lmx-dev/libraries/check
sh "$lib/pty/build.sh" "$1" "$work/build" 'MixRecovery.start\run()' \
    "$here/mix_session.lm2" "$lib/pty/loopback.lm2" "$here/relay.lm2" "$here/damage.lm2" \
    "$here/proof.lm2" "$lib/fixtures.lm2" "$lib/choices.lm2" "$lib/../process/live/live.lm2" "$lib/../door/json/values.lm2"
exercise() {
    mkdir "$work/$1"
    echo "Mix recovery $1"
    CHECK_WORK="$work/$1" CHECK_CASE="$1" "$work/build/product/lmx"
}
exercise committed
exercise external
exercise pages
if [ "$#" = 3 ]; then
    CHECK_DISK=$(absolute "$3")
    export CHECK_DISK
    for target in journal marker snapshot; do exercise "$target"; done
else
    echo 'SKIP ENOSPC, supply the test-disk owner as the last argument'
fi
