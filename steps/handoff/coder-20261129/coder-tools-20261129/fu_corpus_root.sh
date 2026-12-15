#!/bin/bash
# coder: one more root of the corpus read whole and in parts by the candidate's Graph tool, into the directory of an
# existing sweep (the same receipts and the same line of times as fu_corpus.sh writes).
#   bash fu_corpus_root.sh GRAPH OUT_DIR NAME REL_ROOT
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
R=C:/Nyasha_Planet/LMX
G=$1; O=$2; name=$3; rel=$4
[ -x "$G" ] || { echo "FU-CORPUS-REFUSED: no Graph tool $G"; exit 5; }
[ -d "$O" ] || { echo "FU-CORPUS-REFUSED: no directory of receipts $O"; exit 5; }
[ -e "$O/$name.out" ] && { echo "FU-CORPUS-REFUSED: the receipts of the root exist $O/$name.out"; exit 5; }
cd "$O"
date "+%H:%M:%S $name start" >> times.out
python -I "$T/a2_corpus.py" "$G" "$O/$name.tsv" "$R/$rel" > "$O/$name.out" 2>&1 < /dev/null
echo "CORPUS-EXIT $?" >> "$O/$name.out"
date "+%H:%M:%S $name end" >> times.out
grep -a -E '^A2-CORPUS|^CORPUS-EXIT' "$O/$name.out" | cut -c1-240
