#!/bin/sh
# Run from the repository root, using one fresh build directory per check.
set -eu
usage() {
    echo 'run_host.sh TOOL NEW_DIRECTORY {static_check|check_coverage|p0_host_oracle} [--report FILE]' >&2
    exit 2
}
[ "$#" -ge 3 ] || usage
tool=$1
out=$2
check=$3
shift 3
case "$check" in
    static_check) entry='StaticCheck.start\run()' ;;
    check_coverage) entry='MapCoverage.start\run()' ;;
    p0_host_oracle) entry='P0Host.start\run()' ;;
    *) usage ;;
esac
unset MAP_REPORT
if [ "$#" -ne 0 ]; then
    [ "$#" -eq 2 ] && [ "$1" = --report ] && [ -n "$2" ] || usage
    case "$2" in
        /*) MAP_REPORT=$2 ;;
        *) MAP_REPORT=$PWD/$2 ;;
    esac
    export MAP_REPORT
fi
here=$(cd "$(dirname "$0")" && pwd)
set --
if [ "$check" = static_check ]; then
    set -- "$here/static_sources.lm2" "$here/rewrite.lm2"
fi
sh lmx-dev/libraries/check/build.sh "$tool" "$out" "$entry" "$here/host.lm2" "$here/$check.lm2" "$@" >&2
exe=$(cd "$out/product" && pwd)/lmx
cd "$here"
exec "$exe"
