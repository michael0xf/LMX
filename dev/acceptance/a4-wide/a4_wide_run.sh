#!/bin/bash
# The wide checks of the set coder-p0a402 (the slice P0/MIX A4) after its publication 59867c678, rerun after the build2
# cleanup of 2026-11-29 removed the infrastructure of coder's sequence (opus; Codex LMX-A4-WIDE-RECOVERY-20261129-02,
# -SOURCES-IN-DEV-20261129-04, -DEV-INPUT-PATHS-20261129-05). Derived from coder's a4_wide.sh `run`: the stages pinned
# at 12:27 by `a4_wide.sh prepare` (stage-p0a4-02-wide, stage-p0a4-02-pure) are not changed here; the receipts go to a
# fresh accept-r1/; the sequence is dev/acceptance/a4-wide/seq05.sh (coder's, with the paths of the removed tools
# replaced, every RC kept). The bases are the Git inputs of dev/acceptance/a4-wide/ (Codex 4789472f5): the verdicts
# of the graph set baseline-a2/graph-verdicts.tsv (written out as one .verdict file a row for the informational
# comparison of graph_set.sh), the full list baseline-a2/full-*.txt|tsv (read by the closing check), the smoke list
# service-smoke.tsv. The closing check a4_witness_wide.py --check refuses on any failed step, whatever seq05.sh
# answered.
#   bash a4_wide_run.sh
set -u
R=C:/Nyasha_Planet/LMX
T=$R/dev/acceptance/a4-wide
B=$R/build2/coder-grammar-20261127
W=$B/stage-p0a4-02-wide
P=$B/stage-p0a4-02-pure
A=$B/p0mix-a4/a4-02/accept-r1
BASELINE=$T/baseline-a2/graph-verdicts.tsv
SMOKE=$T/service-smoke.tsv
BASE=$A/baseline-graph-rows
GUARD_SHA=e0cd3c74db34b1d75fa6ac812d772bb475036c5e64b0cc211a2398944a0f4253
SMOKE_SHA=ffcc9ba23313c60d292e03562dc00ed49f1773ad468804202604e6a016f304d2
refuse() { echo "A4-WIDE-REFUSED: $1"; exit 5; }
[ -d "$W/src" ] || refuse "no wide stage $W"
[ -d "$P/src" ] || refuse "no pure stage $P"
[ -e "$A" ] && refuse "the output folder exists $A"
[ -f "$BASELINE" ] || refuse "no base verdicts $BASELINE"
[ "$(sha256sum $R/dev/acceptance/guarded_build.ps1 | cut -c1-64)" = "$GUARD_SHA" ] || refuse "the guard is not the restored one"
[ -f $R/dev/acceptance/pe_mask_cmp.py ] || refuse "no pe_mask_cmp.py"
[ "$(sha256sum $SMOKE | cut -c1-64)" = "$SMOKE_SHA" ] || refuse "the smoke list of dev is not the pinned one"
cmp -s "$SMOKE" "$P/tests/service-smoke.tsv" || refuse "the smoke list of the pure stage differs from dev's"
rows=$(awk 'FNR > 1' $T/graph-full-1.tsv $T/graph-full-2.tsv $T/graph-full-3.tsv $T/graph-full-4.tsv | wc -l | tr -d ' ')
[ "$rows" = "665" ] || refuse "the graph rows: $rows, not 665"
mkdir -p "$A" "$BASE"
awk -F '\t' -v dir="$BASE" 'NR > 1 && NF >= 2 { print $2 > (dir "/" $1 ".verdict"); close(dir "/" $1 ".verdict") }' "$BASELINE"
made=$(ls "$BASE" | wc -l | tr -d ' ')
[ "$made" = "665" ] || refuse "the base verdicts written out: $made, not 665"
{
    date '+SP %H:%M:%S A4 wide rerun start'
    bash "$T/seq05.sh" "$W" coder-p0a402 "$A" "$BASE" "$P" "$SMOKE"
    echo "SEQ05-EXIT $?"
    date '+SP %H:%M:%S A4 wide rerun end'
} > "$A/seq05.out" 2>&1
python -I "$T/a4_witness_wide.py" "$R" --check > "$A/check.out" 2>&1
RC=$?
cat "$A/check.out"
echo "A4-WIDE-RUN check exit $RC"
exit $RC
