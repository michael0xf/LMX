#!/bin/sh
# Linux. Tests create their own files and run the application in a PTY.
set -eu
. "$(dirname "$0")/build_options.sh"
case $# in
    1|2) ;;
    *) echo 'usage: sh check.sh [--no-graphics] [--no-audio] TOOL [NEW_FRAME_DIRECTORY]' >&2; exit 2 ;;
esac
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
unset PYTHONOPTIMIZE LMX_TEST_AUDIO
if [ "$#" = 2 ]; then
    mkdir -- "$2"
    frames=$(realpath "$2")
    set -- "$frames"
else
    set --
fi
cd "$here/../../../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
${CC:-cc} -D_GNU_SOURCE -std=c99 "$here/tests/roots_posix.c" -o "$work/roots-posix"
failures=$work/failures
run_check() {
    label=$1
    shift
    "$@" || {
        echo "FAIL $label (exit $?)" >&2
        echo "$label" >> "$failures"
    }
}
run_check roots-posix "$work/roots-posix"
sh "$here/build.sh" "$tool" "$work/normal"
silent=
if [ "${LMX_NO_AUDIO:-0}" != 1 ]; then
    LMX_TEST_AUDIO=1 sh "$here/build.sh" "$tool" "$work/silent"
    silent=$work/silent/lmx_commander
fi
script_case='scripts ide'
if [ "${LMX_START:-full}" = compact ]; then script_case=; fi
CHECK_FAILURES="$work/pty-failures" CHECK_SILENT="$silent" CHECK_FRAMES="${1:-}" \
    sh "$here/tests/pty.sh" "$tool" "$work/normal/lmx_commander" \
    screens collection actions recovery viewer trail roots nested notes records archive names long_prompt \
    terminal terminals terminal_edges typo source_pty api editor find theme apps db_panels table_panels qr_panels rename_panels pdf_panels audio_panels gps_panels extras chat chat_stream chat_protocol chat_history chat_binding chat_preview $script_case || {
    if [ -s "$work/pty-failures" ]; then
        cat "$work/pty-failures" >> "$failures"
    else
        echo "PTY driver" >> "$failures"
    fi
}
if [ -n "$script_case" ]; then
    run_check ide-input sh "$here/tests/ide-input.sh" "$work/normal/lmx_commander"
    run_check ide-thread sh "$here/tests/ide-thread/check.sh" "$work/normal/lmx_commander"
fi
for test in paths window source operations marks text sessions tools; do
    echo "L2 $test"
    run_check "L2 $test" sh "$here/tests/$test.sh" "$tool"
done
if [ -s "$failures" ]; then
    echo 'Failed Commander checks:' >&2
    cat "$failures" >&2
    exit 1
fi
echo 'PASS LMX Commander'
