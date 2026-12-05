#!/usr/bin/env bash
# battery-str11 item 4 -- the Z3 controls, interp route only (helper, 5 Dec 2026).
# Direct calls, no lock, no build.  GRAPH 0 entry 0 -- run SRC 1
set -u
S=/opt/apps/LMX/build2/opus-lw/stage-linux-str11
GRAPH=$S/opus-linux-str11-graph02/graph_trans-prod.exe
CASES=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/strings2-cases
OUT=/home/mtk/bat11/item4
mkdir -p "$OUT/runs"
LIST="str3_block_len str3_char_admit str3_char_admit_raw str3_char_len str3_char_ops str3_elem_raw str3_eq_quoted str3_eq_raw str3_int_len str3_len_raw str3_place_len str3_quoted_len str3c_backslash_raw str3c_char_stays str3c_cr_breaks str3c_crlf_ends str3c_empty_body str3c_fence4 str3c_first_crlf str3c_other_kind str3c_single_series"
echo "$LIST" | tr " " "\n" > "$OUT/control-list.txt"
for N in $LIST; do
  d=$OUT/runs/$N
  mkdir -p "$d"
  "$GRAPH" 0 entry 0 -- run "$CASES/$N.lm3" 1 > "$d/interp.log" 2> "$d/interp.err"
  echo "$N interp exit $?" | tee "$OUT/runs/$N.interp.rc.txt"
done
