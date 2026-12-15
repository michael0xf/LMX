#!/bin/bash
# coder: the last lines (the model of the reading) of the prepared graph prints of the slice P0/MIX A4 against the counts
# of the PUBLISHED reader: the Graph tool of the base set coder-p0a2f02 reads the same fixture in parts by its mode
# `p0 FILE parts HOW` and prints `PARTS parts N need-more M readings R equal E moves V`. The reading in parts of the
# mode of A4 goes through the same reader (lm_graph_p0_parts_read), so `parts` and `need-more` of a reading must agree
# with the model; a disagreement is a question to the rule, never a correction of the print by the run.
# The run is in the receipt directory (the tool writes its launch log into its working directory).
#   bash a4_model_check.sh
R=C:/Nyasha_Planet/LMX; B=$R/build2/coder-grammar-20261127; A=$B/p0mix-a4; P=$A/prepared/tests/parser/current
O=$A/probe/model-check
G=$B/stage-p0a2-fu-02/coder-p0a2f02-graph02/graph_trans-prod.exe
[ -x "$G" ] || { echo "A4-MODEL-REFUSED: no Graph tool $G"; exit 5; }
mkdir -p $O
cd $O || exit 5
for src in graph_mix_nested.lmx graph_nested_l2.lm2 graph_nested_square_call.lmx graph_square_lines.lmx graph_refused_unclosed.lmx; do
    size=$(wc -c < "$P/$src")
    crs=$(tr -cd '\r' < "$P/$src" | wc -c)
    lfs=$(tr -cd '\n' < "$P/$src" | wc -c)
    echo "== $src: $size bytes, $lfs LF, $crs CR"
    for pair in "lines:lines" "bytes:bytes" "chunk:chunk" "each:offsets:14,28:each-offsets"; do
        how=${pair%:*}
        tag=${pair##*:}
        model="(no print prepared for this way)"
        if [ -e "$P/$src.graph-$tag.out" ]; then model=$(tail -n 1 "$P/$src.graph-$tag.out"); fi
        "$G" 0 entry 0 -- p0 "$P/$src" parts "$how" > run.tmp 2>&1
        rc=$?
        got=$(grep -a -E '^PARTS ' run.tmp | tail -n 1)
        if [ -z "$got" ]; then got=$(grep -a -i -E 'refused|cannot|usage|error' run.tmp | tail -n 1 | cut -c1-150); fi
        printf '   %-22s exit %s | reader: %s\n' "$how" "$rc" "${got:-no PARTS line}"
        printf '   %-22s model of the print: %s\n' "" "$model"
    done
done
echo "A4-MODEL-CHECK-END"
