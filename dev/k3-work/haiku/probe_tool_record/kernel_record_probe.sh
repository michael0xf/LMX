#!/bin/bash
# kernel_record_probe.sh (haiku, 23 December 2026, for fifth, slice 3 probe 2): a scratch copy of main's lmx-dev/kernel-3 (in WSL, not committed;
# main is not touched) with the change of kernel_record_edit.py in kernel/tool.lm2 (variant A: the place inside Tool under immutable:; variant B:
# the place in a block of its own, outside immutable:). Two generations: the j156 tool translates the changed kernel into the generation-2 tool;
# the generation-2 tool translates the changed kernel again into the generation-3 tool; the generation-3 tool then translates hello_probe.lm2, and
# the line printed by the tool's launch method is the answer. Each refusal is reported with its first line and its exit.
# Usage: kernel_record_probe.sh <A|B> <out folder (WSL path, not there yet)>
set -u
V=$1
OUT=$2
MAIN=/mnt/c/Nyasha_Planet/LMX/lmx-dev/kernel-3
J156=/tmp/k3-coder-fast-j156/generations/b/3/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
PREP=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh
HERE=$(cd "$(dirname "$0")" && pwd)
HELLO=$HERE/hello_probe.lm2
TCCFLAGS="-B$TL -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
[ -e "$OUT" ] && { echo "out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/kernel" || exit 2
# the scratch copy is main's committed kernel (git archive of HEAD), not the working tree, which may hold other agents' unsaved edits
git -C /mnt/c/Nyasha_Planet/LMX archive HEAD lmx-dev/kernel-3 | tar -x -C "$OUT/kernel" --strip-components=2 || exit 2
test -f "$OUT/kernel/kernel/tool.lm2" || { echo "no kernel/tool.lm2 in the archive"; exit 2; }
python3 "$HERE/kernel_record_edit.py" "$OUT/kernel/kernel/tool.lm2" "$V" || { echo "variant $V: the edit was refused"; exit 2; }
K=$OUT/kernel
# generation 2: the j156 tool translates the changed kernel
mkdir -p "$OUT/gen2" || exit 2
( cd "$OUT/gen2" && timeout 1200 "$J156" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$OUT/gen2" ) > "$OUT/gen2.out" 2> "$OUT/gen2.err"
g2=$?
echo "variant $V, generation 2 (the j156 tool translates the changed kernel): exit $g2, lmx.c $(test -f "$OUT/gen2/lmx.c" && echo yes || echo no)"
if [ "$g2" != 0 ] || [ ! -f "$OUT/gen2/lmx.c" ]; then
    echo "  REFUSED, first line: $(cat "$OUT/gen2.out" "$OUT/gen2.err" | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-240)"
    echo "PROBE-2-END $V"
    exit 0
fi
$TCC $TCCFLAGS -o "$OUT/gen2/lmx" "$OUT/gen2/lmx.c" "$AT" > "$OUT/gen2.build" 2>&1 || { echo "  generation 2 tool not built: $(grep -m1 -v '^[[:space:]]*$' "$OUT/gen2.build" | cut -c1-200)"; echo "PROBE-2-END $V"; exit 0; }
cp "$OUT/gen2/lmx.lmx" "$OUT/gen2/lmx.lmx.text" 2>/dev/null
# the generation-2 tool translates the changed kernel again (its launch method prints the probe line first)
mkdir -p "$OUT/gen3" || exit 2
( cd "$OUT/gen3" && timeout 1200 "$OUT/gen2/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$OUT/gen3" ) > "$OUT/gen3.out" 2> "$OUT/gen3.err"
g3=$?
echo "variant $V, generation 3 (the generation-2 tool translates the changed kernel): exit $g3, lmx.c $(test -f "$OUT/gen3/lmx.c" && echo yes || echo no)"
echo "  printed by the tool: $(grep -h 'tool record probe' "$OUT/gen3.out" "$OUT/gen3.err" 2>/dev/null | head -n 1 | cut -c1-160)"
if [ "$g3" != 0 ] || [ ! -f "$OUT/gen3/lmx.c" ]; then
    echo "  REFUSED, first line: $(cat "$OUT/gen3.out" "$OUT/gen3.err" | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-240)"
    echo "PROBE-2-END $V"
    exit 0
fi
if cmp -s "$OUT/gen2/lmx.c" "$OUT/gen3/lmx.c"; then echo "  generation 2 and generation 3 C are equal"; else echo "  generation 2 and generation 3 C differ"; fi
$TCC $TCCFLAGS -o "$OUT/gen3/lmx" "$OUT/gen3/lmx.c" "$AT" > "$OUT/gen3.build" 2>&1 || { echo "  generation 3 tool not built: $(grep -m1 -v '^[[:space:]]*$' "$OUT/gen3.build" | cut -c1-200)"; echo "PROBE-2-END $V"; exit 0; }
# the generation-3 tool runs on the hello probe: the case is prepared as the acceptance does, then translated by the tool
mkdir -p "$OUT/hello/sources" "$OUT/hello/product" || exit 2
sh "$PREP" "$K" "$OUT/hello/sources" "$HELLO" 'HelloProbe\run' > "$OUT/hello/prepare.out" 2>&1 || { echo "  hello prepare refused"; echo "PROBE-2-END $V"; exit 0; }
( cd "$OUT/hello/product" && timeout 900 "$OUT/gen3/lmx" "$OUT/hello/sources/recipe.lm2" "$OUT/hello/sources" "$OUT/hello/sources/program.lm2" "$OUT/hello/product" ) > "$OUT/hello/tool.out" 2> "$OUT/hello/tool.err"
h=$?
echo "variant $V, hello translated by the generation-3 tool: exit $h"
echo "  printed by the tool on hello: $(grep -h 'tool record probe' "$OUT/hello/tool.out" "$OUT/hello/tool.err" 2>/dev/null | head -n 1 | cut -c1-160)"
echo "  hello first line: $(cat "$OUT/hello/tool.out" "$OUT/hello/tool.err" | grep -v '^[[:space:]]*$' | head -n 1 | cut -c1-200)"
echo "PROBE-2-END $V"
