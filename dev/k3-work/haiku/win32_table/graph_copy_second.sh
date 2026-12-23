#!/bin/bash
# graph_copy_second.sh (haiku, 23 December 2026, for opus): the second build of the case graph_copy_bytes (the table's two:graph_copy_run.lm2:GraphCopyRun\run:0),
# as tools/lmx_dev/acceptance_by_tool_wsl.sh makes it on Linux: the second file is copied beside what the first program wrote (the folder built/),
# prepared with the kernel of the j156 tree, translated by the tool of the j156 run, built by the pinned win32 TinyCC, and its program text copied
# beside the .exe. The .exe is run on Windows afterwards (the runner's way, the root as the working folder, no test variables, as the Linux driver).
# Usage: graph_copy_second.sh <case folder on the Windows side as WSL path (contains built/ from the first program)>
set -u
CASE=$1
SRC=/tmp/k3-tree-opus-j156/lmx-dev/kernel-3
TOOL=/tmp/k3-coder-fast-j156/generations/b/3/lmx
PREP=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
W32=/home/mtk/.local/opt/lmx-tcc-win32
W=$CASE/second
mkdir -p "$W/product" || exit 2
[ -x "$TOOL" ] || { echo "no tool: $TOOL"; exit 2; }
[ -f "$CASE/built/graph_built.lm2" ] || { echo "the first program wrote no graph_built.lm2 in $CASE/built"; exit 2; }
cp "$SRC/tests/graph_copy_run.lm2" "$CASE/built/" || exit 2
sh "$PREP" "$SRC" "$W/sources" "$CASE/built/graph_copy_run.lm2" 'GraphCopyRun\run' > "$W/prepare.out" 2>&1 || { echo "second prepare refused: $(head -n 1 "$W/prepare.out" | cut -c1-200)"; exit 2; }
( cd "$W/product" && timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
t=$?
echo "second translate exit $t, lmx.c $(test -f "$W/product/lmx.c" && echo yes || echo no)"
[ "$t" = 0 ] && [ -f "$W/product/lmx.c" ] || { echo "second translate last line: $(grep -v '^[[:space:]]*$' "$W/tool.out" "$W/tool.err" | tail -n 1 | cut -c1-200)"; exit 2; }
( cd "$W/product" && "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -o "$W/lmx.exe" lmx.c ) > "$W/build.out" 2>&1
b=$?
echo "second win32 build exit $b: $(grep -v '^[[:space:]]*$' "$W/build.out" | tail -n 1 | cut -c1-200)"
[ "$b" = 0 ] || exit 2
cp "$W/product/lmx.lmx" "$W/lmx.lmx" && echo "second text copied beside the exe"
