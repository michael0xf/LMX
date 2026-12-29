#!/bin/sh
# lit225c.sh (haiku, 27 December 2026): the literal mend over the 225 release, as Opus asked: the base is lmx-dev/kernel-3 of commit 677f60eed (the
# release's flat kernel; src/ and seed/ of 677f60eed are 223's, and the release's src/ and seed/ are in 1fcb5aa30, a second commit).
#   1. the checkout: lmx-dev/kernel-3, tools, lmx-dev/libraries and third_party of 677f60eed, with the mend on the flat walk.lm2 (anchors unique),
#      the commit in .k3-work (a checkout without git, as generations_wsl.sh expects);
#   2. the generations: tools/lmx_dev/generations_wsl.sh, the same script that fast_check_wsl.sh calls, with generation 1 = the 225 tool
#      (/home/mtk/k3-tool, COMMIT 677f60eed): products 2 and 3 must agree byte for byte (the fixed point), product 1 is compared with them;
#   3. the rows of ROWS.tsv on both roads with product 2's binary (after), and with the 225 tool (before).
# Everything is under /tmp/k3-lit225c (WSL). Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
BASE=677f60eed
REPO=/mnt/c/Nyasha_Planet/LMX
L=/tmp/k3-lit225c
T=$L/tree
G=$L/gens
TOOL225=/home/mtk/k3-tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
rm -rf "$L"; mkdir -p "$T" "$L/shims" || exit 2
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > "$L/shims/cc" && chmod +x "$L/shims/cc" || exit 2
CC=$L/shims/cc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
export CC ATOMIC
[ -x "$TOOL225" ] || { echo "the 225 tool is not there: $TOOL225"; exit 2; }
echo "225 tool: $(sha256sum "$TOOL225" | cut -c1-12) $(cat /home/mtk/k3-tool/COMMIT 2>/dev/null)"

# 1. the checkout
cd "$REPO" || exit 2
git -c safe.directory='*' archive "$BASE" lmx-dev/kernel-3 lmx-dev/libraries third_party tools | tar -x -C "$T" || { echo "archive failed"; exit 2; }
echo "$BASE" > "$T/.k3-work"
python3 -I -B "$REPO/dev/k3-work/haiku/lit226/apply_literal226.py" "$T" > "$L/mend.out" 2>&1; mrc=$?
echo "1 mend exit $mrc: $(tr '\n' ' ' < "$L/mend.out" | cut -c1-160)"
[ "$mrc" = 0 ] || { echo "1 the literal patch does not apply over 677f60eed: stop"; exit 3; }
python3 -I -B "$REPO/dev/k3-work/haiku/lit226/apply_literal226.py" "$T" > "$L/mend2.out" 2>&1; echo "1 second run: $(tr '\n' ' ' < "$L/mend2.out" | cut -c1-100)"
git -C "$REPO" show "$BASE:lmx-dev/kernel-3/kernel/walk.lm2" > "$L/walk-base.lm2" || exit 2
echo "1 walk.lm2 lines changed by the mend: $(diff "$L/walk-base.lm2" "$T/lmx-dev/kernel-3/kernel/walk.lm2" | grep -c '^[<>]')"

# 2. the generations (generation 1 = the 225 tool)
cd "$T" || exit 2
LMX_GENERATIONS_FROM_BINARY="$TOOL225" LMX_GENERATIONS_BOUND=1800 sh "$REPO/tools/lmx_dev/generations_wsl.sh" "$T" "$G" > "$L/generations.log" 2>&1; grc=$?
echo "2 generations exit $grc (0 = the fixed point holds; 1 = it does not; 2 = a step did not end as it should)"
tail -n 8 "$L/generations.log" | cut -c1-220
echo "2 verdict file: $(tail -n 3 "$G/verdict.txt" 2>/dev/null | tr '\n' ' ' | cut -c1-300)"
P2=$G/b/3/lmx
if [ ! -x "$P2" ]; then echo "2 no product 2 binary at $P2: the rows cannot run"; exit 6; fi
echo "2 product 2 binary: $(sha256sum "$P2" | cut -c1-12), text beside it: $(ls "$G/b/3" | tr '\n' ' ' | cut -c1-120)"

# 3. the rows on both roads: product 2 (after), the 225 tool (before)
cd "$REPO" || exit 2
TOOL=$P2 python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv > "$L/rows-mended.log" 2>&1
echo "3 mended rows: $(tail -n 1 "$L/rows-mended.log")"
TOOL=$TOOL225 python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv > "$L/rows-225.log" 2>&1
echo "3 225 rows (before): $(tail -n 1 "$L/rows-225.log")"
echo "--- mended:"
grep ' | ' "$L/rows-mended.log" | cut -c1-220
echo "--- 225:"
grep ' | ' "$L/rows-225.log" | cut -c1-220
echo "done $(date '+%H:%M:%S')"
