#!/bin/sh
# From the checkout root. A separate private tree for each network test.
set -eu
[ "$#" -ge 3 ] || { echo 'routes.sh TOOL TREE CASE... (relay, dual, slow, roaming)' >&2; exit 2; }
tool=$1
tree=$(cd "$(dirname "$2")" && pwd -P)/$(basename "$2")
shift 2
here=$(cd "$(dirname "$0")" && pwd)
lib=lmx-dev/libraries
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$lib/check/pty/build.sh" "$tool" "$work/check" 'Routes.start\run()' \
    "$here/session.lm2" "$lib/check/pty/loopback.lm2" "$lib/process/live/live.lm2" \
    "$here/routes.lm2" "$here/roaming.lm2" "$here/slow.lm2" "$here/routing.lm2"
for name in "$@"; do
    export CHECK_EXE="$tree" CHECK_CLIENT="$tree" CHECK_CASE="$name"
    data=$name
    case "$name" in
        relay|dual)
            base=$(cd "$(dirname "$tree")/../.." && pwd)
            if [ -x "$base/client/lmx" ]; then CHECK_CLIENT="$base/client/lmx"; fi
            export CHECK_ORDERS="$base/business/orders/product/lmx" CHECK_STOCK="$base/business/stock/product/lmx"
            data=routing ;;
        slow|roaming) ;;
        *) echo "Unknown network test $name" >&2; exit 2 ;;
    esac
    echo "Network $name"
    CHECK_WORK="$(mktemp -d "$work/session.XXXXXX")" "$work/check/product/lmx" <"$here/$data.jsonl"
done
