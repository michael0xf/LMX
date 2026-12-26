#!/bin/sh
# Linux. Tests create their own files and run the application in a PTY.
set -eu
case $# in
    1|2) ;;
    *) echo 'usage: sh check.sh TOOL [NEW_FRAME_DIRECTORY]' >&2; exit 2 ;;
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
sh "$here/build.sh" "$tool" "$work/normal"
for test in terminal terminals terminal_edges screens source editor collection actions recovery api trail nested notes find records archive theme names; do
    echo "PTY $test"
    python3 -B "$here/tests/$test.py" "$work/normal/lmx_commander" "$@"
done
CHECK_FRAMES="${1:-}" sh "$here/tests/pty.sh" "$tool" "$work/normal/lmx_commander" viewer
LMX_TEST_AUDIO=1 sh "$here/build.sh" "$tool" "$work/silent"
python3 -B "$here/tests/apps.py" "$work/silent/lmx_commander" "$@"
for test in paths window source operations marks text sessions tools; do
    echo "L2 $test"
    sh "$here/tests/$test.sh" "$tool"
done
echo 'PASS LMX Commander'
