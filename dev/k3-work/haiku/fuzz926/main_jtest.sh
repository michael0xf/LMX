#!/bin/sh
# main_jtest.sh (haiku, 27 December 2026): the road j of the fuzz over main, as Opus asked: (1) the translator of the shared checkout's HEAD
# (main, with the sljit emitter of e81e46423) by the project's generations (generation 1 = the 225 tool /home/mtk/k3-tool; products 2 and 3
# must be equal); (2) the fuzz tools (gen, reduce, jit) built over that product-2 translator by fuzz/build.sh; (3) seeds 930..949 with
# FUZZ_AVOID=192 through run.sh; the sum line says how many calls of j were compared. Everything is under /tmp/k3-j (WSL).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
J=/tmp/k3-j
T=$J/tree
G=$J/gens
FZ=$REPO/dev/k3-work/cloud-fable-1/fuzz
rm -rf "$J"; mkdir -p "$T" || exit 2
cd "$REPO" || exit 2
HEADC=$(git -c safe.directory='*' rev-parse HEAD) || exit 2
git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries third_party tools seed | tar -x -C "$T" || { echo "archive failed"; exit 2; }
echo "$HEADC" > "$T/.k3-work"
echo "1 main HEAD $(echo "$HEADC" | cut -c1-9); sljit emitter in the tree: $(grep -c 'sljit' "$T/lmx-dev/kernel-3/tests/sljit_emit.lm2") lines with sljit"

# (1) the translator of main by the generations
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx LMX_GENERATIONS_BOUND=1800 sh "$REPO/tools/lmx_dev/generations_wsl.sh" "$T" "$G" > "$J/generations.log" 2>&1; grc=$?
echo "1 generations exit $grc: $(grep -c 'GENERATIONS EQUAL' "$J/generations.log") equal line(s)"
P2=$G/b/3/lmx
[ -x "$P2" ] || { echo "1 no product 2 translator at $P2"; exit 3; }
echo "1 product 2 translator: $(sha256sum "$P2" | cut -c1-12)"

# (2) the fuzz tools over product 2
CC=$J/shims/cc
mkdir -p "$J/shims" || exit 2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
printf '#!/bin/sh\nexec %s/usr/bin/tcc -B%s/usr/lib/x86_64-linux-gnu/tcc "$@"\n' "$TCC" "$TCC" > "$CC" && chmod +x "$CC" || exit 2
export CC ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
B=$J/fuzz
mkdir -p "$B" || exit 2
TOOL=$P2 FUZZ_REPO=$REPO sh "$FZ/build.sh" "$B" > "$J/build.log" 2>&1; brc=$?
echo "2 fuzz build exit $brc: $(ls "$B" 2>/dev/null | tr '\n' ' ')"
[ "$brc" = 0 ] || { tail -n 5 "$J/build.log" | cut -c1-200; exit 4; }

# (3) seeds 930..949, the rule on, avoid 192, every road
cd "$FZ" || exit 2
TOOL=$P2 FUZZ_REPO=$REPO FUZZ_BUILD=$B FUZZ_AVOID=192 JOBS=2 sh "$FZ/run.sh" 20 930 2 "$J/run" > "$J/run.log" 2>&1; rrc=$?
echo "3 run.sh exit $rrc (0 = none differs)"
tail -n 14 "$J/run.log" | cut -c1-260
echo "3 j verdict counts: $(cat "$J"/run/*/verdict 2>/dev/null | awk '{print $2}' | sort | uniq -c | tr -s ' ' | tr '\n' ' ')"
echo "main_jtest done $(date '+%H:%M:%S')"
