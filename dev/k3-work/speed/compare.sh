#!/bin/sh
# compare.sh (speed, 23 December 2026), in WSL:  sh compare.sh RUN OLD_TOOL_FOLDER NEW_TOOL_FOLDER
# Calls before and after on ONE input: the tree of tree.sh RUN, translated by a counting build of each of two tools
# (a tool folder holds lmx.c and lmx.lmx). The two products must be the same bytes.
set -u
RUN=${1:?}
OLD=${2:?}
NEW=${3:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
K=$W/tree/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
for side in old new; do
    if [ $side = old ]; then T=$OLD; else T=$NEW; fi
    D=$W/count-$side
    mkdir -p "$D/out" || exit 2
    PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/../helper/sampler/instrument_counts.py" "$T/lmx.c" "$D/cnt_i.c" > /dev/null || exit 2
    "$TCC" -B"$LIB" -pthread -o "$D/cnt" "$D/cnt_i.c" "$ATOMIC" 2> /dev/null || exit 2
    cp "$T/lmx.c" "$D/cnt.c" && cp "$T/lmx.lmx" "$D/cnt.lmx" || exit 2
    CT_OUT="$D/counts.txt" "$D/cnt" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$D/out" > "$D/run.txt" 2>&1
    echo "$side: exit $?  $(head -n 1 "$D/counts.txt")  product $(sha256sum "$D/out/lmx.c" | cut -c1-16)"
done
for f in Graph_cell_asked_fill Names_name_index_address_find Records_value_type_of Printer_arena_name_word_equals \
         Modifiers_arena_name_to_int_modifier Printer_arena_place_field Walk_arena_left_to_ref_ref_below \
         Walk_arena_rooted_slots_to_size_t_put Walk_state_name_to_ref_lmx_aliased; do
    a=$(grep -E " l_${f}_[0-9a-f]{16}$" "$W/count-old/counts.txt" | cut -d' ' -f1)
    b=$(grep -E " l_${f}_[0-9a-f]{16}$" "$W/count-new/counts.txt" | cut -d' ' -f1)
    echo "$f ${a:--} -> ${b:--}"
done
