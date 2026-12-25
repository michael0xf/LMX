#!/bin/sh
# calls.sh (speed, 23 December 2026), in WSL:  sh calls.sh TOOL_FOLDER KERNEL3
# TOOL_FOLDER holds lmx.c and lmx.lmx (the generations' b/3, or /home/mtk/k3-tool); KERNEL3 is the kernel-3 folder it translates.
# Prints the number of calls of the kernel's methods in one translation of that kernel by that tool: it does not depend on the load.
set -u
T=${1:?}
K=${2:?}
HERE=$(cd "$(dirname "$0")/../speed" && pwd)
W=$(mktemp -d /tmp/k3-calls.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
SHIM=$HERE/../mac/mac_shim.h
export PYTHONDONTWRITEBYTECODE=1
python3 "$HERE/../examples/instrument_counts_mac.py" "$T/lmx.c" "$W/c.c" > /dev/null || exit 2
"$TCC" -D_GNU_SOURCE -pthread -include "$SHIM" -o "$W/c" "$W/c.c" 2> /dev/null || "$TCC" -D_GNU_SOURCE -pthread -o "$W/c" "$W/c.c" || exit 2
cp "$T/lmx.lmx" "$W/c.lmx" && mkdir "$W/out" || exit 2
ulimit -s 65520
CT_OUT="$W/counts" "$W/c" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/out" > "$W/log" 2>&1 || { echo "the translation failed:" >&2; tail -3 "$W/log" >&2; exit 2; }
[ -z "${KEEP:-}" ] || cp "$W/counts" "$KEEP"
awk 'NR > 1 { all += $1; if ($2 ~ /^l_Records_value_type_of_/) t += $1 } END { printf "calls %d value_type_of %d\n", all, t }' "$W/counts"
