#!/bin/sh
# tools/lm3/build.sh TOOL OUT (helper, 25 December 2026): builds the LM3 runner tools/lm3/lm3.lm2 into the product OUT with the kernel tool TOOL.
# TOOL is the kernel tool binary, a WSL path (for example /home/mtk/k3-tool/lmx). The kernel sources are those of the commit written in COMMIT beside the
# tool (the commit the tool was built from); they are exported to a temporary folder, which is removed when this script ends, so no export is kept.
# Packages: crypto from this repository (lmx-dev/libraries/crypto) and json (pkg/json beside this file: cJSON). The compiler is TinyCC only. Run it in
# WSL, through tools/lmx_dev/room_wsl.sh, so that the build waits for free memory: MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- sh -c 'export ROOM_WHO=...;
# bash <repo>/tools/lmx_dev/room_wsl.sh sh <repo>/tools/lm3/build.sh TOOL OUT'. The product reads its script from standard input (see README.md).
TOOL=${1:?usage: build.sh TOOL OUT}
OUT=${2:?usage: build.sh TOOL OUT}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../.." && pwd)
TOOLS=$REPO/tools/lmx_dev
TCC=${TCC:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc}
TCC_LIBDIR=${TCC_LIBDIR:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0}
export LMX_LIBRARIES="${LMX_LIBRARIES:-$REPO/third_party/lmx_c99_compact/vendor}"
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
for part in "$TOOL.c" "$TOOL.lmx"; do
    [ -r "$part" ] || { echo "short build needs the kernel tool's companion file: $part" >&2; exit 2; }
done
COMMIT=$(cat "$(dirname "$TOOL")/COMMIT") || { echo "no COMMIT beside the tool" >&2; exit 2; }
FULL=$(git -c "safe.directory=*" -C "$REPO" rev-parse --verify "$COMMIT^{commit}") || { echo "no commit $COMMIT in the repository" >&2; exit 2; }
T=$(mktemp -d /tmp/lm3-build.XXXXXX) || exit 2
trap 'rm -rf "$T"' EXIT
git -c "safe.directory=*" -C "$REPO" archive "$FULL" -- lmx-dev/kernel-3 lmx-dev/libraries/door/json/values.lm2 | tar -x -C "$T" || exit 2
K3=$T/lmx-dev/kernel-3
[ -d "$K3/kernel" ] && [ -d "$K3/tests" ] || { echo "no kernel-3 in commit $FULL" >&2; exit 2; }
mkdir -p "$T/pkg/crypto" "$T/pkg/json" "$T/case/product" || exit 2
cp -r "$REPO/lmx-dev/libraries/crypto/." "$T/pkg/crypto/" || exit 2
cp "$K3/../libraries/door/json/values.lm2" "$HERE/pkg/json/json.sources" "$HERE/pkg/json/json.defines" "$T/pkg/json/" || exit 2
cp "$HERE/lm3.lm2" "$K3/tests/lm3.lm2" || exit 2
echo "== kernel commit $FULL, tool $TOOL"

printf '%s\n' "== prepare_case.sh, entry lm3\\start\\run, packages crypto json"
# A whole-unit build treats the runner as kernel code and emits an empty C-door table.
LMX_CASE_WAY=short LMX_PACKAGES="$T/pkg" LMX_CASE_PACKAGES="crypto json" sh "$TOOLS/prepare_case.sh" "$K3" "$T/case/sources" "$K3/tests/lm3.lm2" 'lm3\start\run' 2> "$T/prepare.err" || { echo "prepare failed:" >&2; cat "$T/prepare.err" >&2; exit 3; }

echo "== tool, four arguments"
( cd "$T/case" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$T/case/sources/recipe.lm2" "$T/case/sources" "$T/case/sources/program.lm2" "$T/case/product" > "$T/case/tool.out" 2> "$T/case/tool.err" )
trc=$?
echo "tool exit $trc"
if [ "$trc" != 0 ] || [ ! -f "$T/case/product/lmx.c" ]; then echo "the tool refused:" >&2; head -n 20 "$T/case/tool.out" >&2; exit 4; fi

echo "== flags (target_row.sh, packages.sh) and TinyCC"
export TCC TCC_LIBDIR ATOMIC
HERE=$TOOLS
export HERE
. "$TOOLS/packages.sh" || exit 2
. "$TOOLS/target_row.sh" || exit 2
lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
packages_apply "$T/case/sources.packages"
( ulimit -v $((1212 * 1024)) && exec timeout 600 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$T/case/product/lmx" "$T/case/product/lmx.c" $LMX_CSOURCES $LIBS > "$T/case/compile.out" 2>&1 )
crc=$?
echo "tcc exit $crc"
if [ "$crc" != 0 ] || [ ! -x "$T/case/product/lmx" ]; then echo "TinyCC refused:" >&2; head -n 20 "$T/case/compile.out" >&2; exit 5; fi
# the product reads the text of its program beside it, under its own name with the ending .lmx (the tool wrote it as lmx.lmx): both are copied
cp "$T/case/product/lmx" "$OUT" || exit 6
cp "$T/case/product/lmx.lmx" "$OUT.lmx" || exit 6
echo "BUILT: $OUT (kernel commit $FULL)"
