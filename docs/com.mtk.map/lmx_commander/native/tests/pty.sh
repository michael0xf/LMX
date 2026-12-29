#!/bin/sh
# One test driver, a fresh terminal and folder for every case.
set -eu
[ "$#" -ge 3 ] || { echo "Usage: sh tests/pty.sh TOOL COMMANDER CASE..." >&2; exit 2; }
tool=$(realpath "$1")
export CHECK_EXE=$(realpath "$2")
shift 2
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../../../.."
out=$(mktemp -d)
run=
trap 'rm -rf "$out"; if [ -n "$run" ]; then rm -rf "$run"; fi' EXIT
trap 'exit 1' INT TERM HUP
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
sh lmx-dev/libraries/check/pty/build.sh "$tool" "$out/driver" 'TerminalChecks.start\run()' \
    "$here/checks.lm2" "$here/api.lm2" "$here/panels.lm2" "$here/screens.lm2" \
    "$here/collection.lm2" "$here/actions.lm2" "$here/recovery.lm2" \
    "$here/viewer.lm2" "$here/trail.lm2" "$here/roots.lm2" "$here/nested.lm2" \
    "$here/notes.lm2" "$here/records.lm2" "$here/archive.lm2" \
    "$here/names.lm2" "$here/long_prompt.lm2" \
    "$here/terminals.lm2" "$here/editor.lm2" "$here/find.lm2" "$here/theme.lm2" "$here/apps.lm2" "$here/db_panels.lm2" \
    "$here/table_panels.lm2" "$here/qr_panels.lm2" "$here/rename_panels.lm2" "$here/pdf_panels.lm2" "$here/audio_panels.lm2" "$here/gps_panels.lm2" "$here/extras.lm2" \
    "$here/chat.lm2" "$here/chat_protocol.lm2" lmx-dev/libraries/check/pty/loopback.lm2 \
    "$here/terminal.lm2" "$here/terminal_edges.lm2" "$here/../typo.lm2" "$here/typo_check.lm2" "$here/source_pty.lm2" "$here/ide.lm2"
failed=
for test in "$@"; do
    echo "PTY $test (LMX)"
    run=$(mktemp -d /tmp/lmx.XXXXXXXX)
    exe=$CHECK_EXE
    if [ "$test" = apps ] && [ -n "${CHECK_SILENT:-}" ]; then exe=$CHECK_SILENT; fi
    data=/dev/null
    if [ "$test" = api ]; then data="$here/api.jsonl"; fi
    CHECK_EXE="$exe" CHECK_WORK="$run" CHECK_CASE="$test" "$out/driver/product/lmx" < "$data" || {
        rc=$?
        echo "FAIL PTY $test (exit $rc)" >&2
        failed="$failed $test"
    }
    rm -rf "$run"
    run=
done
if [ -n "$failed" ]; then
    if [ -n "${CHECK_FAILURES:-}" ]; then
        echo "PTY$failed" >> "$CHECK_FAILURES"
    else
        echo "Failed PTY cases:$failed" >&2
    fi
    exit 1
fi
