#!/bin/sh
# after-clean-job.sh (helper, 27 December 2026): ONE room job, started after the clean-tree check (its room ticket's process is gone). First B1–B3 (opus's
# item 3: the rows with no borrowed file, by the tool of 226, on copies of the joint tree, the joint tree only read), then the three-case census
# (sonnet's check; census.sh on the joint tree, which is after the merge: it is not refused), then two level-1 dumps (CENSUS_L1) from the census's
# copy, for the hand-written unit of the call-index task (opus, through sonnet). Outputs in /tmp/k3-coder-… only.
set -u
echo "=== B1–B3"
sh /mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad/b-rows.sh > /tmp/k3-coder-b226.out 2>&1
echo "b-rows rc=$?"
grep -v '^#' /tmp/k3-coder-b226.out | tail -n 30 | cut -c1-200
echo "=== census: three cases (t_array_assign right, t_doc_examples right, t_double_control refused by the emitter)"
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/census/census.sh /home/mtk/k3-tool/lmx /tmp/k3-tree-opus-j226 /tmp/k3-coder-census-check2 t_array_assign t_doc_examples t_double_control > /tmp/k3-coder-census-check2.out 2>&1
echo "census check rc=$?"
tail -n 12 /tmp/k3-coder-census-check2.out | cut -c1-200
echo "=== level-1 dumps: t_array_assign (var[] with [n]) and t_base, from the census copy (CENSUS_L1 writes the text of answer\\l1)"
D=/tmp/k3-coder-l1
rm -rf "$D"
mkdir -p "$D" || exit 2
CT2=/tmp/k3-coder-census-check2/tree
if [ -d "$CT2/tools/lmx_dev" ]; then
    for n in t_array_assign t_base; do
        (cd "$CT2" && CENSUS_L1="$D/$n.l1" LMX_KEEP=0 LMX_CASE_WAY=short timeout 1800 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$CT2" /home/mtk/k3-tool/lmx "$D/out-$n" --jobs 1 --table "$CT2/run_whole.tsv" "$n") > "$D/$n.log" 2>&1
        echo "$n dump rc=$? bytes=$(wc -c < "$D/$n.l1" 2>/dev/null || echo 0)"
    done
else
    echo "no census copy: no dumps"
fi
echo "=== done"
