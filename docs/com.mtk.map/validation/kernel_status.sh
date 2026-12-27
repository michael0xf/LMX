#!/bin/sh
# Linux. Translate one synthetic call at a time. Never run its result.
set -eu
usage() {
    echo 'kernel_status.sh TOOL [--jobs N] [--without-io] [--match PATTERN]' >&2
    exit 2
}
[ "$#" -ge 1 ] || usage
MAP_TOOL=$(realpath "$1")
shift
MAP_JOBS=1
MAP_MATCH=
MAP_SKIP=
while [ "$#" -gt 0 ]; do
    case "$1" in
        --jobs) [ "$#" -ge 2 ] || usage; MAP_JOBS=$2; shift ;;
        --jobs=*) MAP_JOBS=${1#*=} ;;
        --without-io) MAP_SKIP=io ;;
        --match) [ "$#" -ge 2 ] || usage; MAP_MATCH=$2; shift ;;
        --match=*) MAP_MATCH=${1#*=} ;;
        *) usage ;;
    esac
    shift
done
case "$MAP_JOBS" in ''|*[!0-9]*) usage ;; esac
[ "$MAP_JOBS" -gt 0 ] || usage
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sh lmx-dev/libraries/check/build.sh "$MAP_TOOL" "$work/status" 'KernelStatus.start\run()' \
    "$here/host.lm2" "$here/kernel_status.lm2" >&2
export MAP_TOOL MAP_MATCH MAP_SKIP MAP_JOBS
MAP_WORK=$work "$work/status/product/lmx"
