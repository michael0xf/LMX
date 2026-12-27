#!/bin/sh
# From the checkout root, run two private owner/client sessions on POSIX.
set -eu
[ "$#" = 3 ] || [ "$#" = 4 ] || { echo 'sh check_network.sh TOOL TREE CLIENT [terminal|programs]' >&2; exit 2; }
case ${4:-both} in
    both) tests="terminal programs" ;;
    programs|terminal) tests=$4 ;;
    *) exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
lib=lmx-dev/libraries
sh "$lib/check/pty/build.sh" "$1" "$work/check" 'TermCheck.start\run()' \
    "$here/../checks/session.lm2" "$here/check_network.lm2" "$lib/process/live/live.lm2"
for name in $tests; do
    echo "Terminals $name"
    folder=$work/$name
    mkdir -p "$folder/share-tools"
    cp "$(command -v cat)" "$folder/cat"
    cp "$(command -v cat)" "$folder/shared-cat"
    cp "$(command -v wc)" "$folder/wc"
    CHECK_EXE="$(realpath "$2")" CHECK_CLIENT="$(realpath "$3")" CHECK_CAT="$folder/cat" \
        CHECK_WORK="$folder" "$work/check/product/lmx" <"$here/$name.jsonl"
done
