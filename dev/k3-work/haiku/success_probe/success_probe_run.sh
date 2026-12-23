#!/bin/bash
# success_probe_run.sh (haiku, 23 December 2026, for fifth): the success probe translated by the generation-3 tool of the root-turns tree (its own C and
# text beside it, so the translation is whole), prepared as the acceptance prepares a case; built by the pinned TinyCC for Linux with the acceptance's
# flags; run; and the interpreter text of the same program through the interpreter check. Prints the first lines of the translator (the walk notice
# shows when it is a walk), the refusal or the built program with its exit, and the interpreter's answer.
# Usage: success_probe_run.sh <tree (WSL path, the root-turns tree)> <tool folder (WSL path, with lmx and lmx.lmx and lmx.c beside it)> <tag>
set -u
TREE=$1
TOOLDIR=$2
T=$3
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/success_probe
KERNEL=$TREE/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-success-$T
mkdir -p "$W/prog/sources" "$W/prog/product" || exit 2
sh "$TREE/tools/lmx_dev/prepare_case.sh" "$KERNEL" "$W/prog/sources" "$HERE/success_user.lm2" 'SuccessProbe\run' > "$W/prog/prepare.out" 2>&1 || { echo "PREPARE refused: $(head -n 2 "$W/prog/prepare.out")"; exit 2; }
( cd "$W/prog/product" && timeout 900 "$TOOLDIR/lmx" "$W/prog/sources/recipe.lm2" "$W/prog/sources" "$W/prog/sources/program.lm2" "$W/prog/product" ) > "$W/prog/tool.out" 2> "$W/prog/tool.err"
t=$?
echo "PROGRAM by the tool (generation 3 of the root-turns tree): exit $t"
grep -v '^[[:space:]]*$' "$W/prog/tool.out" "$W/prog/tool.err" | head -n 6 | cut -c1-220
if [ "$t" = 0 ] && [ -f "$W/prog/product/lmx.c" ]; then
    ( cd "$W/prog/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$W/prog/compile.out" 2>&1 && { cp "$W/prog/product/lmx.lmx" "$W/prog/product/lmx.lmx" 2>/dev/null; ( cd "$W/prog/product" && timeout 60 ./lmx > run.out 2> run.err ); echo "PROGRAM built and run: exit $?; stdout: $(tail -n 2 "$W/prog/product/run.out" | tr '\n' '|' | cut -c1-160); stderr: $(tail -n 2 "$W/prog/product/run.err" | tr '\n' '|' | cut -c1-160)"; } || echo "PROGRAM not built: $(grep -m1 -v '^[[:space:]]*$' "$W/prog/compile.out" | cut -c1-200)"
fi
# the interpreter text: the test file of the check beside a copy of interpreter_check.lm2 from HEAD, in its own folder
mkdir -p "$W/interp/sources" "$W/interp/product" || exit 2
cp "$HERE/success_interp.lm2" "$W/interp/" && git -C /mnt/c/Nyasha_Planet/LMX show HEAD:lmx-dev/kernel-3/tests/interpreter_check.lm2 > "$W/interp/interpreter_check.lm2"
sh "$TREE/tools/lmx_dev/prepare_case.sh" "$KERNEL" "$W/interp/sources" "$W/interp/success_interp.lm2" 'SuccessInterp\run' > "$W/interp/prepare.out" 2>&1 || { echo "INTERP PREPARE refused: $(head -n 2 "$W/interp/prepare.out")"; exit 0; }
( cd "$W/interp/product" && timeout 900 "$TOOLDIR/lmx" "$W/interp/sources/recipe.lm2" "$W/interp/sources" "$W/interp/sources/program.lm2" "$W/interp/product" ) > "$W/interp/tool.out" 2> "$W/interp/tool.err"
i=$?
echo "INTERP text: the test translated by the tool: exit $i"
grep -v '^[[:space:]]*$' "$W/interp/tool.out" "$W/interp/tool.err" | head -n 4 | cut -c1-220
if [ "$i" = 0 ] && [ -f "$W/interp/product/lmx.c" ]; then
    ( cd "$W/interp/product" && $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o lmx lmx.c "$AT" ) > "$W/interp/compile.out" 2>&1 && { ( cd "$W/interp/product" && timeout 120 ./lmx > run.out 2> run.err ); echo "INTERP run: exit $?"; grep -v '^[[:space:]]*$' "$W/interp/product/run.out" | cut -c1-200 | tail -n 12; }
fi
echo "SUCCESS-PROBE-END $T"
