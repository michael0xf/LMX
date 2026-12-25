#!/bin/sh
# calls-mac.sh (mac-haiku, 25 December 2026): calls.sh of speed for this Mac, built the way mac_generations.sh builds a
# tool (TinyCC of this Mac, -pthread -D_GNU_SOURCE, and the shim when the C has no macOS branch). It counts the calls of
# the kernel's methods in one translation of KERNEL3 by the tool of TOOL_FOLDER (folder 3 of a generation: lmx.c, lmx.lmx).
# For a comparison the KERNEL3 is the same folder for both tools.
#
#   sh calls-mac.sh TOOL_FOLDER KERNEL3 SHIM COUNTS_OUT [INSTRUMENT_PY]
#
# COUNTS_OUT gets the counts file (first line: distinct cells; then `<calls> <name>` per method). The last line prints the
# total calls and the calls of Records\change_parent (its C name is l_Records_change_parent_...).
set -u
T=${1:?TOOL_FOLDER}
K=${2:?KERNEL3}
SHIM=${3:?SHIM}
OUTC=${4:?COUNTS_OUT}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
INSTR=${5:-$REPO/dev/k3-work/helper/sampler/instrument_counts.py}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
[ -f "$T/lmx.c" ] && [ -f "$K/recipe.lm2" ] && [ -f "$K/tool-program.lm2" ] && [ -x "$TCC" ] && [ -f "$INSTR" ] || { echo "missing input" >&2; exit 2; }
W=$(mktemp -d "${TMPDIR:-/tmp}/calls-mac.XXXXXX") || exit 2
trap 'rm -rf "$W"' EXIT
/usr/bin/env python3 -B "$INSTR" "$T/lmx.c" "$W/c.c" > "$W/instrument.log" 2>&1 || { echo "instrument failed" >&2; tail -n 3 "$W/instrument.log" >&2; exit 2; }
if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$W/c.c"; then
    "$TCC" -pthread -D_GNU_SOURCE -o "$W/c" "$W/c.c" || { echo "not built" >&2; exit 2; }
else
    "$TCC" -pthread -D_GNU_SOURCE -include "$SHIM" -o "$W/c" "$W/c.c" || { echo "not built" >&2; exit 2; }
fi
mkdir "$W/out" || exit 2
( cd "$W/out" && CT_OUT="$W/counts" "$W/c" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/out" > run.out 2> run.err )
code=$?
[ "$code" = 0 ] || { echo "the translation failed: exit $code" >&2; tail -n 3 "$W/out/run.err" >&2; exit 2; }
[ -s "$W/counts" ] || { echo "no counts written" >&2; exit 2; }
cp "$W/counts" "$OUTC" || exit 2
awk 'NR > 1 { all += $1; if ($2 ~ /^l_Records_change_parent/) cp += $1 } END { printf "calls %d change_parent %d\n", all, cp }' "$OUTC"
