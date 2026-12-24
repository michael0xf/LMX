#!/bin/bash
# run_one.sh (haiku, 24 December 2026): one program of dev/k3-work/haiku/iterate, translated by the shared translator
# /home/mtk/k3-tool/lmx (COMMIT c3282ae20), compiled by TinyCC and run once. The kernel is the kernel of c3282ae20 from haiku's
# archive timing/src-c3282ae20 (checked against the commit). The recipe and the one root line are written the way mkprog
# (timing/job2.sh) writes them: components: kernel, packages: test, and the root line NAME.run(): with packages, the program
# names the package's Structure by a dot (as Loop.measure\run() in job2.sh and AcceptanceRun.launched\run(...) in build_wrapper.sh).
# The first control attempt wrote NAME\run(); the translator refused it with "the name is not declared PieceCall" (exit 11).
# Usage, through the WSL room queue, one program per call:
#   ROOM_WHO=haiku-iterate bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/iterate/run_one.sh <id> [<program file>]
# <id> names the program (gap1-a ... gap4-b, or control-piece_call); the program file defaults to <id>.lm2 beside this script.
# Printed: the first lines of the translator's output and one line RESULT <id> translator_exit=<n> compile=<n|-> program_exit=<n|->.
# The small raw outputs go to logs/<id>-<time>/ beside this script; the translated C stays in /tmp/k3-haiku-iterate/ in WSL.
set -u
ID=${1:?the id of the program}
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/iterate
SRC=${2:-$HERE/$ID.lm2}
KERNEL=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/timing/src-c3282ae20/lmx-dev/kernel-3/kernel
# TOOLSET=seed selects the copy built from the seed of c3282ae20 (build_seed_tool.sh); the default is the shared tool.
# The path is written here, not in the command line: the Git Bash side rewrites a /tmp path given there.
if [ "${TOOLSET:-standing}" = seed ]; then TOOL=/tmp/k3-haiku-iterate/seedtool-c3282ae20/lmx; else TOOL=/home/mtk/k3-tool/lmx; fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
STAMP=$(date +%H%M%S)
D=/tmp/k3-haiku-iterate/$ID-$STAMP
L=$HERE/logs/$ID-$STAMP
[ -f "$SRC" ] || { echo "no program file: $SRC"; exit 2; }
[ "$(cat "$(dirname "$TOOL")/COMMIT" 2> /dev/null)" = c3282ae20 ] || { echo "the translator in $(dirname "$TOOL") is not c3282ae20"; exit 2; }
NAME=$(grep -m1 -E '^[A-Z][A-Za-z0-9_]*:' "$SRC" | tr -d ':\r')
[ -n "$NAME" ] || { echo "no top-level structure name in $SRC"; exit 2; }
mkdir -p "$D/sources/kernel" "$D/sources/test" "$D/product" "$L" || exit 2
cp "$KERNEL"/*.lm2 "$D/sources/kernel/" || exit 2
cp "$SRC" "$D/sources/test/$ID.lm2" || exit 2
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$D/sources/recipe.lm2" || exit 2
printf '%s.run()\n' "$NAME" > "$D/sources/program.lm2" || exit 2
# the translation waits while the load of the machine is 14 or more
while [ "$(cut -d. -f1 /proc/loadavg)" -ge 14 ]; do sleep 10; done
( cd "$D/product" && ulimit -v 1241088 && exec timeout 900 "$TOOL" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/program.lm2" "$D/product" ) > "$D/tool.out" 2> "$D/tool.err"
TR=$?
CC=-
PE=-
if [ "$TR" = 0 ] && [ -f "$D/product/lmx.c" ]; then
    "$TCC" -B"$LIB" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o "$D/product/prog" "$D/product/lmx.c" "$AT" -lm > "$D/cc.out" 2>&1
    CC=$?
    if [ "$CC" = 0 ]; then
        # the binary reads its program text beside it under its own name with the ending .lmx (as build_wrapper.sh does)
        cp "$D/product/lmx.lmx" "$D/product/prog.lmx" 2> /dev/null
        ( cd "$D/product" && exec timeout 60 ./prog ) > "$D/run.out" 2> "$D/run.err"
        PE=$?
    fi
fi
cp "$D/tool.out" "$D/tool.err" "$D/sources/program.lm2" "$L/" 2> /dev/null
[ -f "$D/cc.out" ] && cp "$D/cc.out" "$L/"
[ -f "$D/run.out" ] && cp "$D/run.out" "$D/run.err" "$L/"
echo "--- translator stdout (first lines):"
head -n 6 "$D/tool.out" | cut -c1-300
echo "--- translator stderr (first lines):"
head -n 6 "$D/tool.err" | cut -c1-300
[ "$CC" = - ] || { echo "--- compile output (first lines):"; head -n 4 "$D/cc.out" | cut -c1-300; }
echo "RESULT $ID translator_exit=$TR compile=$CC program_exit=$PE logs=$L"
