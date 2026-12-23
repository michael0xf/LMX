#!/bin/bash
# rt_setup.sh (haiku, 23 December 2026, for fifth's slice 2): a tree of main with fifth's root-turns kernel files (kernel/stub.lm2 and kernel/unit.lm2
# of dev/k3-work/fifth/root-turns/) laid over its kernel, the three tests of this folder laid over tests/ (the two endturn tests replaced, the
# turns program added), the acceptance table of main with the three rows of acceptance_rows.tsv (rows of the same name replaced), and a tool folder
# for generation 1: the binary and its text of the j156 run's generation 3, WITHOUT its C beside them (a tool with its C beside takes the kernel's C
# where the kernel is its own, and walks where it is not).
# Usage: rt_setup.sh <tag>   (makes /tmp/k3-rt-<tag>/tree and /tmp/k3-rt-<tag>/tool; the tag is also the name of the fast check)
set -u
T=$1
H=/mnt/c/Nyasha_Planet/LMX
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/root_turns
TREE=/tmp/k3-rt-$T/tree
TOOL=/tmp/k3-rt-$T/tool
[ -e "/tmp/k3-rt-$T" ] && { echo "exists: /tmp/k3-rt-$T"; exit 2; }
mkdir -p "$TREE/lmx-dev/kernel-3" "$TREE/tools" "$TOOL" || exit 2
git -C "$H" archive HEAD lmx-dev/kernel-3 | tar -x -C "$TREE/lmx-dev/kernel-3" --strip-components=2 || exit 2
git -C "$H" archive HEAD tools/lmx_dev | tar -x -C "$TREE" || exit 2
git -C "$H" show HEAD:dev/k3-work/fifth/root-turns/kernel/stub.lm2 > "$TREE/lmx-dev/kernel-3/kernel/stub.lm2" || exit 2
git -C "$H" show HEAD:dev/k3-work/fifth/root-turns/kernel/unit.lm2 > "$TREE/lmx-dev/kernel-3/kernel/unit.lm2" || exit 2
cp "$R/endturn_deep.lm2" "$R/endturn_past_catch.lm2" "$R/root_turns_three.lm2" "$TREE/lmx-dev/kernel-3/tests/" || exit 2
# the table: main's rows, the rows of this folder replacing rows of the same name, the new row appended
awk -F'\t' 'NR==FNR { if ($1 != "") { new[$1] = $0; order[++n] = $1 }; next }
     { if (($1 in new)) { if (!($1 in done)) { print new[$1]; done[$1] = 1 }; next }; print }
     END { for (i = 1; i <= n; i++) if (!(order[i] in done)) { print new[order[i]] } }' \
    "$R/acceptance_rows.tsv" "$H/tools/lmx_dev/acceptance_cases.tsv" > "$TREE/tools/lmx_dev/acceptance_cases.tsv" || exit 2
cp /tmp/k3-coder-fast-j156/generations/b/3/lmx "$TOOL/lmx" && cp /tmp/k3-coder-fast-j156/generations/b/3/lmx.lmx "$TOOL/lmx.lmx" || exit 2
echo "tree: kernel files $(ls "$TREE/lmx-dev/kernel-3/kernel" | wc -l), tests $(ls "$TREE/lmx-dev/kernel-3/tests" | grep -c '\.lm2$')"
echo "table rows: $(grep -vc '^#' "$TREE/tools/lmx_dev/acceptance_cases.tsv")"
echo "tool folder: $(ls "$TOOL" | tr '\n' ' ')"
echo "RT-SETUP-END $T"
