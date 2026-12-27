#!/bin/sh
# Only a disposable loopback owner with a seeded "Shared note".
set -eu
[ "$#" -eq 7 ] || { echo 'shared.sh COMMANDER CLIENT OWNER_KEYS READER_KEYS IP PORT SUBJECT' >&2; exit 2; }
case "$5" in 127.*) ;; *) exit 2 ;; esac
case "$7" in [2-5]) ;; *) exit 2 ;; esac
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export CHECK_EXE=$(realpath "$1") CHECK_CLIENT=$(realpath "$2")
export CHECK_OWNER=$(realpath "$3") CHECK_READER=$(realpath "$4")
export CHECK_IP=$5 CHECK_PORT=$6 CHECK_SUBJECT=$7 CHECK_WORK=$work
if [ -z "${CHECK_SHARED_DRIVER:-}" ]; then
    tool=$(realpath "$TOOL")
    cd "$here/../../../../.."
    pty=lmx-dev/libraries/check/pty
    sh "$pty/build.sh" "$tool" "$work/check" 'SharedPanels.start\run()' \
        "$pty/terminal_set.lm2" "$here/panels.lm2" "$here/shared.lm2" >&2
    CHECK_SHARED_DRIVER=$work/check/product/lmx
fi
"$CHECK_SHARED_DRIVER" < "$here/shared.jsonl"
