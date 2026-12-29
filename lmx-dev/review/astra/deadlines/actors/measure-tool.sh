#!/usr/bin/env bash
# Linux. The tool's adjacent stored C remains untouched.
set -euo pipefail
tool=$(realpath "${1:?usage: measure-tool.sh TOOL}")
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here"/../../../../.. && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp "$tool".{c,lmx} "$work/"
python3 "$here/measure.py" "$tool.c" "$work/clock.c"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build" ""
${CC:-gcc} $CFLAGS -I"$root/third_party/sljit/sljit_src" -o "$work/lmx" "$work/clock.c" $LIBS
export LMX_ACTOR_LOG="$work/metrics"
bash "$here/checks.sh" "$work/lmx" measure
cat "$LMX_ACTOR_LOG"
