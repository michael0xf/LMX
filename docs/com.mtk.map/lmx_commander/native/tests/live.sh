#!/bin/sh
# One real owner per case. All editors in the case share its lifetime.
set -eu
[ "$#" -ge 3 ] || { echo 'Usage: sh tests/live.sh TOOL COMMANDER TREE [--sdl] [CASE ...]' >&2; exit 2; }
tool=$(realpath "$1")
commander=$(realpath "$2")
tree=$(realpath "$3")
shift 3
unset CHECK_SDL
if [ "$#" -gt 0 ] && [ "$1" = --sdl ]; then export CHECK_SDL=1; shift; fi
base=$(dirname "$tree")
if [ "$(basename "$base")" = product ]; then base=$(dirname "$base"); fi
client=$tree
if [ "$(basename "$base")" = tree ] && [ -x "$base/../client/lmx" ]; then
    client=$base/../client/lmx
fi
here=$(cd "$(dirname "$0")" && pwd -P)
cd "$here/../../../../.."
lib=lmx-dev/libraries
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' INT TERM HUP
sh "$lib/check/pty/build.sh" "$tool" "$out/driver" 'LiveChecks.start\run()' \
    "$lib/check/choices.lm2" "$lib/check/pty/terminal_set.lm2" "$lib/check/pty/sdl.lm2" \
    "$lib/process/live/live.lm2" "$lib/door/json/values.lm2" \
    "$lib/check/pty/loopback.lm2" docs/com.mtk.map/http/network/checks/relay.lm2 \
    docs/com.mtk.map/http/network/checks/mix_session.lm2 "$here/panels.lm2" "$here/live/"*.lm2
export CHECK_EXE="$tree" CHECK_CLIENT="$client" CHECK_COMMANDER="$commander"
export CHECK_ROUNDS=${CHECK_ROUNDS:-12} CHECK_SEED=${CHECK_SEED:-221}
[ "$#" -gt 0 ] || set -- live
i=0
for name in "$@"; do
    case "$name" in ''|*[!a-z_]*) echo "Invalid scenario name $name" >&2; exit 2;; esac
    i=$((i+1))
    mkdir "$out/$i"
    CHECK_WORK="$out/$i" CHECK_CASE="$name" "$out/driver/product/lmx" < "$here/live/$name.jsonl"
done
