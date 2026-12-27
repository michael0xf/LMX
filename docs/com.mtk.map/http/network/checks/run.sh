#!/bin/sh
# From the repository root. Build once; each test gets its own process and data.
set -eu
[ "$#" -ge 3 ] || { echo 'checks/run.sh TOOL NEW_DIRECTORY TREE [CASE ...]' >&2; exit 2; }
tool=$1
out=$2
case "$out" in /*) ;; *) out=$PWD/$out ;; esac
tree=$(cd "$(dirname "$3")" && pwd -P)/$(basename "$3")
shift 3
base=$(dirname "$tree")
if [ "$(basename "$base")" = product ]; then base=$(dirname "$base"); fi
client=$tree
if [ "$(basename "$base")" = tree ] && [ -x "$base/../client/lmx" ]; then
    client=$base/../client/lmx
fi
here=$(cd "$(dirname "$0")" && pwd)
sh lmx-dev/libraries/check/build.sh "$tool" "$out" "$(cat "$here/program.lm2")" \
    "$here/mix.lm2" "$here/mix_session.lm2" "$here/machine.lm2" "$here/session.lm2"
[ "$#" -gt 0 ] || set -- presence undo roles proposals text agent documents revoke mounted text_pages history history_pages compact cursors upload pages rights transfer search adjacent search_archive receipts receipts_full receipt_bytes restart restart_compact images transfer_restart reflow
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
export CHECK_EXE="$tree" CHECK_CLIENT="$client" CHECK_RUNNER="$out/product/lmx"
case ${CHECK_READERS:-0} in 0|1|2|3|4) ;; *) echo "CHECK_READERS must be 0..4" >&2; exit 2;; esac
n=0
for name in "$@"; do
    case "$name" in ''|*[!a-z0-9_]*) echo "Invalid case name $name" >&2; exit 2;; esac
    unset CHECK_COMPACT CHECK_UPLOAD_RESTART CHECK_UPLOAD_VAULT
    intervals=default
    case "$name" in
        transfer_restart) intervals="standalone vault"; export CHECK_UPLOAD_RESTART=1 ;;
        documents) intervals="1000 3" ;;
        revoke) intervals="0 4" ;;
        text_pages) intervals="default 5" ;;
    esac
    for interval in $intervals; do
        n=$((n + 1))
        echo "Mix $name (compact $interval)"
        mkdir "$work/$n"
        case "$interval" in
            vault) export CHECK_UPLOAD_VAULT=1 ;;
            standalone|default) ;;
            *) export CHECK_COMPACT=$interval ;;
        esac
        CHECK_WORK="$work/$n" "$out/product/lmx" < "$here/$name.jsonl"
    done
done
