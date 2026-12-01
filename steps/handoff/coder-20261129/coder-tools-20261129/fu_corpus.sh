#!/bin/bash
# coder: every source file under the five roots of the corpus read whole and in parts by one Graph tool (the tool's own
# comparison, a2_corpus.py: lines, offsets, each -- the cut classes of the review), root after root, with the times.
# The receipt of the resumable prefix step (the follow-up of the slice P0/MIX A2) at the scale of the corpus.
# Light producers (no build): the machine lock is not taken.
#   bash fu_corpus.sh GRAPH OUT_DIR
set -u
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
G=$1; O=$2
[ -x "$G" ] || { echo "FU-CORPUS-REFUSED: no Graph tool $G"; exit 5; }
[ -e "$O" ] && { echo "FU-CORPUS-REFUSED: the directory of receipts exists $O"; exit 5; }
mkdir -p "$O"
cd "$O"
date '+%H:%M:%S start' | tee -a times.out
for pair in tools:selfbuild/tools src:selfbuild/src parser:tests/parser tests:selfbuild/tests docs:docs; do
    name=${pair%%:*}
    rel=${pair#*:}
    date "+%H:%M:%S $name start" >> times.out
    python -I "$T/a2_corpus.py" "$G" "$O/$name.tsv" "$R/$rel" > "$O/$name.out" 2>&1 < /dev/null
    echo "CORPUS-EXIT $?" >> "$O/$name.out"
    date "+%H:%M:%S $name end" >> times.out
    grep -a -E '^A2-CORPUS|^CORPUS-EXIT' "$O/$name.out" | cut -c1-240
done
date '+%H:%M:%S all roots end' >> times.out
echo "FU-CORPUS-DONE"
