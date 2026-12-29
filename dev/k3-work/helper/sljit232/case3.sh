#!/bin/sh
# case3.sh (helper, 29 December 2026; sonnet's order, third version): seven census cases on the clean base refs/opus/232g (tar in ARCHIVE, k0), then on the
# base with parts 1..i applied in order (k1..k6). The three wrong cases (t_post_actual_fails, t_l1_text, t_walk_random_gen) and the four timeouts
# (t_endturn_deep, t_keep_bare, t_post_main_fails, t_root_turns_three). Each tree gets run_whole.py over the full corpus (as the census did), and only
# the seven rows are run, with the tool of its own generation check: k0 is fast_check h232base (one existing row, so that the gcc tool is built), part i
# is /tmp/k3-coder-fast-s232p<i>. REUSE_BASE=1 keeps the base check of an earlier run (its tool). Products are kept (LMX_KEEP=1). While each acceptance
# runs, the state of the product processes is sampled every 20 s into $OUT/ps-k<i>.txt (CPU and state). For a crash (exit 139) gdb's backtrace, if gdb
# is there. Summary: $OUT/summary.txt. Through room_wsl.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
S=$REPO/dev/k3-work/sonnet
W=/tmp/k3-helper-case3
OUT=/tmp/k3-coder-helper-case3
CORPUS=$W/corpus
CASES="t_post_actual_fails t_l1_text t_walk_random_gen t_endturn_deep t_keep_bare t_post_main_fails t_root_turns_three"
: "${ARCHIVE:?set ARCHIVE to the tar of git archive refs/opus/232g}"
REUSE_BASE=${REUSE_BASE:-0}
rm -rf "$W" "$OUT"
[ "$REUSE_BASE" = 1 ] || rm -rf /tmp/k3-coder-fast-h232base
mkdir -p "$W" "$OUT" "$CORPUS" || exit 2
while read -r n; do
    mkdir -p "$CORPUS/$n" && : > "$CORPUS/$n/aug.lm2" || exit 2
done < "$S/census/corpus-names.txt"
mkdir -p "$W/T0" && tar -x -f "$ARCHIVE" -C "$W/T0" || exit 2
ln -s /tmp/k3-tree-sonnet-232/third_party "$W/T0/third_party" || exit 2
echo "base: generations and one existing row (fast_check h232base sljit_int), reuse=$REUSE_BASE" > "$OUT/log.txt"
if [ "$REUSE_BASE" != 1 ]; then
    bash "$REPO/tools/lmx_dev/fast_check_wsl.sh" h232base "$W/T0" - sljit_int > "$OUT/start-base.txt" 2>&1
    waited=0
    while ! grep -q 'FAST-DONE' /tmp/k3-coder-fast-h232base/log 2>/dev/null; do
        sleep 60
        waited=$((waited + 1))
        [ "$waited" -gt 900 ] && { echo "base check TIMEOUT" >> "$OUT/log.txt"; break; }
    done
fi
grep -E 'GENERATIONS|FAST-DONE' /tmp/k3-coder-fast-h232base/log 2>/dev/null | tail -n 3 >> "$OUT/log.txt"
PARTS="apply_state apply_depths apply_values apply_inputs apply_fnptr_local apply_jumps"
i=0
prev=T0
for part in $PARTS; do
    i=$((i + 1))
    cp -a "$W/$prev" "$W/T$i" || exit 2
    python3 -I "$S/$part.py" "$W/T$i" > "$OUT/apply$i.out" 2>&1
    echo "part $i $part: exit $?" >> "$OUT/log.txt"
    prev=T$i
done
for k in 0 1 2 3 4 5 6; do
    tree=$W/T$k
    if [ "$k" = 0 ]; then tool=/tmp/k3-coder-fast-h232base/generations/tool-gcc/lmx; else tool=/tmp/k3-coder-fast-s232p$k/generations/tool-gcc/lmx; fi
    if [ ! -x "$tool" ]; then echo "k$k: no tool at $tool" >> "$OUT/log.txt"; continue; fi
    python3 -I "$S/census/run_whole.py" "$tree" "$CORPUS" > "$OUT/harness$k.out" 2>&1
    echo "k$k: run_whole exit $?" >> "$OUT/log.txt"
    awk -F'\t' -v c="$CASES" 'BEGIN { n = split(c, a, " "); for (j = 1; j <= n; j++) want[a[j]] = 1 } ($1 in want)' "$tree/run_whole.tsv" > "$tree/rows7.tsv"
    echo "k$k: rows of the seven cases: $(wc -l < "$tree/rows7.tsv")" >> "$OUT/log.txt"
    ( while :; do ps -eo pid,pcpu,etimes,stat,args | grep 'product/lmx' | grep -v grep >> "$OUT/ps-k$k.txt"; sleep 20; done ) &
    SAMP=$!
    cd "$tree" || exit 2
    LMX_CASE_CLOSURE="$tree/run_whole_closure.sh" LMX_CASE_WAY=short LMX_KEEP=1 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$tree" "$tool" "$OUT/k$k" --jobs 1 --table "$tree/rows7.tsv" $CASES > "$OUT/acc$k.out" 2>&1
    echo "k$k: acceptance exit $?" >> "$OUT/log.txt"
    kill "$SAMP" 2>/dev/null
    if command -v gdb > /dev/null 2>&1; then
        for c in $CASES; do
            if awk -F'\t' -v c="$c" '$1 == c && $2 ~ /exit 139/ { found = 1 } END { exit found ? 0 : 1 }' "$OUT/k$k/results.tsv" 2>/dev/null; then
                (cd "$tree" && timeout 300 gdb -batch -ex run -ex bt --args "$OUT/k$k/$c/product/lmx" > "$OUT/k$k/$c/gdb.txt" 2>&1)
            fi
        done
    fi
done
{
    echo "== summary (k0 = clean base; k<i> = base + parts 1..i)"
    for k in 0 1 2 3 4 5 6; do
        echo "-- k$k"
        for c in $CASES; do
            echo "$c: $(awk -F'\t' -v c="$c" '$1 == c { print $2; exit }' "$OUT/k$k/results.tsv" 2>/dev/null)"
            tail -n 3 "$OUT/k$k/$c/run.out" 2>/dev/null | sed 's/^/    run.out: /'
        done
    done
} > "$OUT/summary.txt"
echo "== case3 done" >> "$OUT/log.txt"
cat "$OUT/summary.txt"
