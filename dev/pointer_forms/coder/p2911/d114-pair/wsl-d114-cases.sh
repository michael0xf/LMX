#!/bin/bash
# coder, 5 Dec 2026. The D-114 probe pair on a stage's interpreter: the kernel's answer, the wrapper's place, Observed\entered.
# The probes are copied to the clone's build2 first (the logs never land in the repository).
#   bash wsl-d114-cases.sh LABEL        (inside WSL)
set -u
L=${1:-linux-s5-25}
P=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/coder/p2911/d114-pair
W=/opt/apps/LMX/build2/coder-probes/d114-pair-$L
G=/opt/apps/LMX/build2/opus-lw/stage-$L/opus-$L-graph02/graph_trans-prod.exe
rm -rf "$W"
mkdir -p "$W" || exit 2
cp "$P"/*.lm2 "$P/rows.tsv" "$W/" || exit 3
cd "$W" || exit 2
while IFS=$'\t' read -r name entry expected rec fld; do
  [ -f "$name.lm2" ] || continue
  "$G" 0 entry 0 -- run "$name.lm2" 1 "$entry" > "$name.log" 2>&1
  rc=$?
  ans=$(grep -E 'graph: (run|build) answered' "$name.log" | head -n 1 | tr -d '\r')
  val=$(awk -v r="$rec:" -v f="$fld" '/^GRAPH-AFTER-BEGIN/{a=1} a && p && $1=="end:"{p=0} a && p && $2==f{print $2, $3; exit} a && $1==r{p=1}' "$name.log" | tr -d '\r')
  ent=$(awk '/^GRAPH-AFTER-BEGIN/{a=1} a && /int: entered/{print $3; exit}' "$name.log" | tr -d '\r')
  echo "$L $name | rc=$rc ${ans:-ok} | $val | entered=$ent"
done < rows.tsv
