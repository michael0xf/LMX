#!/bin/sh
# bisect_pair.sh (haiku, 28 December 2026): the pair test on the gen6 tool over the FULL clean checkout of be5e0b91d (its kernel
# files are compiled with the test: the acceptance builds the program from the kernel of the tree). The kernel files of the gen6
# tree are laid over it group by group; each group is restored to be5e0b91d's file before the next one. It finds which files
# turn the pair test red (opus's bisect, 28 December). Outputs under /tmp/k3-coder-haiku-bis/<name>/out.
set -u
BE=/tmp/k3-haiku-be5e/tree
G=/tmp/k3-haiku-gen6/tree
W=/tmp/k3-haiku-bisect/tree
TOOL=/home/mtk/k3-tool/lmx
K=lmx-dev/kernel-3/kernel
ALL="arrays exchange interpreter layout message printer reader scan thread_mail turn walk"
NEW="control interpreter_debug"
test -x "$TOOL" || { echo "no 230 tool $TOOL"; exit 2; }
test -d "$BE/$K" || { echo "no full be5e tree"; exit 2; }
test -d "$G/$K" || { echo "no gen6 tree"; exit 2; }
rm -rf /tmp/k3-haiku-bisect
mkdir -p "$W" || exit 2
tar cf - -C "$BE" . | tar xf - -C "$W" || { echo "copy of the full be5e tree failed"; exit 2; }
restore() {
    for f in $ALL; do cp "$BE/$K/$f.lm2" "$W/$K/$f.lm2" || exit 2; done
    rm -f "$W/$K/control.lm2" "$W/$K/interpreter_debug.lm2"
}
run() {
    name=$1
    shift
    restore
    for f in "$@"; do cp "$G/$K/$f.lm2" "$W/$K/$f.lm2" || { echo "no $f in gen6"; exit 2; }; done
    base=/tmp/k3-coder-haiku-bis/$name
    rm -rf "$base"
    mkdir -p "$base" || exit 2
    (cd "$W" && bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$W" "$TOOL" "$base/out" --jobs 1 --list pair > "$base/log" 2>&1)
    echo "== $name [$*]: $(cut -f2 "$base/out/results.tsv" 2>/dev/null | cut -c1-120)"
    grep "^Pair refused check" "$base/out/pair/run.out" 2>/dev/null | cut -c1-140 | sed 's/^/     /'
}
run none
run all $ALL $NEW
run reader reader
run scan scan
run printer printer
run rsp reader scan printer
run others arrays exchange interpreter layout message thread_mail turn walk control interpreter_debug
echo "bisect done $(date '+%H:%M:%S')"
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
