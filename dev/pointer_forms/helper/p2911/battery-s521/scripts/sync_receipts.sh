#!/usr/bin/env bash
# battery-s521 -- mirror the text receipts into the Windows receipts dir (helper, 5 Dec 2026).
# Text only: the parser-suite case dir, the item3 row dirs (dumps) and the item4 program logs stay
# in /home/mtk/bats521/ (WSL) and are referenced, not copied.
set -u
R=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/battery-s521
W=/home/mtk/bats521
mkdir -p "$R/item1" "$R/item2" "$R/item3" "$R/item4" "$R/item5"
# item 1
for f in binaries.sha256 failed-names.txt item1-runs.log suite-s521tool-s521graph.log suite-s521.err; do
  cp -a "$W/item1/$f" "$R/item1/$f" 2>/dev/null
done
cp -a "$W/item1/suite/report.tsv" "$R/item1/report.tsv"
# item 2
for f in binaries.sha256 p0_same.log item2-runs.log; do
  cp -a "$W/item2/$f" "$R/item2/$f" 2>/dev/null
done
# item 3
for f in binaries.sha256 required-rows.tsv summary.tsv item3-runs.log; do
  cp -a "$W/item3/$f" "$R/item3/$f" 2>/dev/null
done
mkdir -p "$R/item3/verdicts"
for v in "$W"/item3/rows/*.verdict; do cp -a "$v" "$R/item3/verdicts/"; done
grep -h "^GRAPH-CHECK" "$W"/item3/rows/*.log 2>/dev/null | sort > "$R/item3/graph-check-lines.txt"
# item 4
for f in graph.sha256 set-verify.txt RESULTS.md summary.tsv item4-runs.log; do
  cp -a "$W/item4/$f" "$R/item4/$f" 2>/dev/null
done
# item 5
for f in graph.sha256 unit-verify.txt summary.tsv item5-runs.log; do
  cp -a "$W/item5/runs/$f" "$R/item5/$f" 2>/dev/null
done
mkdir -p "$R/item5/probes"
for f in probe_a probe_b-pos probe_b-named probe_c probe_c-s17 probe_e; do
  cp -a "$W/item5/$f.err" "$R/item5/probes/$f.err" 2>/dev/null
done
for f in probe_a.lm2 probe_b.lm2 probe_c.lm2 probe_e.lm2; do
  cp -a "$W/item5/$f" "$R/item5/probes/$f" 2>/dev/null
done
ls -R "$R" | head -40
