#!/bin/sh
# Run the unpacked kit with private profiles. From the repository root.
set -eu
[ "$#" -ge 2 ] || { echo 'sh check.sh TOOL KIT [files|documents|keyboard|remote ...]' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
kit=$(cd "$2" && pwd -P)
tool=$(realpath "$1")
shift 2
[ "$#" -gt 0 ] || set -- files documents keyboard
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
trap 'exit 1' HUP INT TERM
out=$(cd "$out" && pwd -P)
lib=lmx-dev/libraries
p=$lib/check/pty
t=docs/com.mtk.map/lmx_commander/native/tests
sh "$p/build.sh" "$tool" "$out/check" 'KitCheck.start\run()' \
    "$here/kit_check.lm2" "$here/screens.lm2" "$here/../pair/meeting.lm2" \
    "$here/../checks/session.lm2" "$here/../checks/machine.lm2" \
    "$t/panels.lm2" "$t/live/editor.lm2" "$t/live/invite.lm2" "$p/sdl.lm2" \
    "$lib/check/mcp/mcp_probe.lm2" "$lib/process/live/live.lm2" \
    "$p/terminal_set.lm2" "$p/loopback.lm2" "$p/transcript.lm2"
# The release carries the native self-check. Its test adapter lives in the repository.
adapter=$kit/mcp/agent.py
if [ -x "$kit/check/lmx" ]; then adapter=$here/../mcp/agent.py; fi
export CHECK_PAIR="$kit/lmx" CHECK_CLIENT="$kit/client/lmx" CHECK_ADAPTER="$adapter" CHECK_WINDOW="$kit/window"
i=0
for name in "$@"; do
    case "$name" in
        files|remote) ;;
        documents|keyboard) CHECK_PYTHON=$(command -v "${PYTHON:-python3}"); export CHECK_PYTHON ;;
        *) echo "Unknown kit test: $name" >&2; exit 2 ;;
    esac
    echo "Mix kit $name"
    i=$((i + 1))
    mkdir "$out/$i"
    CHECK_WORK="$out/$i" "$out/check/product/lmx" <"$here/$name.jsonl"
done
