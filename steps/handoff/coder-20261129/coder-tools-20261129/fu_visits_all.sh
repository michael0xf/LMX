#!/bin/bash
# coder: the byte visits of the scanners of the common P0 under gdb for the fixtures of the follow-up of the slice
# P0/MIX A2 (fu_visits.sh does one fixture in three ways: whole, by lines, by bytes). First the offsets of the fields
# of the P0 records as the build of THAT candidate wrote them. The runs are slow (one stop per call of a counted
# function) and light for the memory; no build, no machine lock.
#   bash fu_visits_all.sh STAGE TAG OUT_DIR
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
S=$1; TAG=$2; O=$3
G=$S/$TAG-graph02/graph_trans-prod.exe
[ -x "$G" ] || { echo "FU-VISITS-REFUSED: no Graph tool $G"; exit 5; }
[ -e "$O" ] && { echo "FU-VISITS-REFUSED: the directory of receipts exists $O"; exit 5; }
bash "$T/fu_offsets.sh" "$S" "$O" || exit 6
date '+%H:%M:%S visits start' >> "$O/times.out"
FIXTURES="resume_long_prefix resume_long_depth resume_split_depth resume_empty_line resume_empty_line_crlf resume_fence_crlf resume_chunk_crlf invalid_paren_bounded_level_return parts_constructs parts_mix_pending parts_disabled_long"
for f in $FIXTURES; do
    SRC=$R/tests/parser/current/$f.lmx
    # The refused fixture of the observation of A2 is an imported one.
    [ "$f" = invalid_paren_bounded_level_return ] && SRC=$R/tests/parser/imported/01-old-worked/tests/$f.lmx
    [ -f "$SRC" ] || { echo "FU-VISITS-REFUSED: no fixture $SRC"; exit 5; }
    date "+%H:%M:%S $f start ($(wc -c < "$SRC") bytes)" >> "$O/times.out"
    echo "== $f ($(wc -c < "$SRC") bytes)"
    bash "$T/fu_visits.sh" "$G" "$SRC" "$O/$f" "$O/offsets.txt" 2>&1 | grep -a -E 'VISITS (lm_p0_prefix_scan_step|lm_p0_scan_layout_prefix|lm_p0_layout_scan_run|lm_p0_find_physical_line_end|lm_p0_parse_fields_until_with_layout)|VISITS answers|gdb exit|REFUSED|Traceback|EVENT ERROR|MISSING' | cut -c1-200
    date "+%H:%M:%S $f end" >> "$O/times.out"
done
date '+%H:%M:%S visits end' >> "$O/times.out"
echo "FU-VISITS-DONE"
