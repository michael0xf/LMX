#!/bin/bash
# coder: the offsets of the fields of the P0 records as the build of one candidate wrote them (a production tool has no
# debug information): the helper is compiled against the C header of that candidate's stage and run; offsets.txt is
# the file the gdb scripts read (A2_OFFSETS). Two helpers: a2_offsets.c for a header before the follow-up of A2,
# fu_offsets.c for the header that holds the fields of the resumable prefix step.
#   bash fu_offsets.sh STAGE OUT_DIR
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
GCC=/c/Qt/Tools/mingw1310_64/bin/gcc.exe
S=$1; O=$2
H=$S/headers/l1src/p0.lm1.h
[ -f "$H" ] || { echo "FU-OFFSETS-REFUSED: no header $H"; exit 5; }
SRC=$T/a2_offsets.c
if grep -q 'prefix_offset' "$H"; then SRC=$T/fu_offsets.c; fi
mkdir -p "$O"
"$GCC" -I "$S/headers/l1src" -I "$S/headers/l2src" -o "$O/a2_offsets.exe" "$SRC" || { echo "FU-OFFSETS-REFUSED: the compile of $(basename $SRC)"; exit 6; }
"$O/a2_offsets.exe" > "$O/offsets.txt"
echo "offsets written: $O/offsets.txt by $(basename $SRC) ($(wc -l < "$O/offsets.txt") lines)"
grep -E 'LmP0LayoutScan\.(prefix_|scan_index)|sizeof' "$O/offsets.txt"
