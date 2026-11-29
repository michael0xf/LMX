#!/bin/bash
# coder: the byte visits of the scanners of the common P0 for one source read by a Graph tool in three ways (the
# follow-up of the slice P0/MIX A2: the resumable step of the prefix): whole (`p0 FILE`), every line a cut (`p0 FILE
# parts lines`) and every byte a cut (`p0 FILE parts bytes`). The counted functions are those of gdb_visits2.py: the
# scan of the layout line and its step of the prefix among them. A parts run reads the file whole first: what the
# reading in parts visited is the difference. The run is under gdb (slow: every call of a counted function stops once),
# in OUT (the tool writes its launch log into its working directory).
#   bash fu_visits.sh GRAPH SRC OUT OFFSETS_TXT
GDB=/c/Qt/Tools/mingw1310_64/bin/gdb.exe
T=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
G=$1; SRC=$2; O=$3
mkdir -p $O
export _NO_DEBUG_HEAP=1
# The offsets of the fields of the P0 records in the tool given (no debug information): the file written by
# a2_offsets.c compiled against the header of THAT candidate's build (fu_offsets.sh writes it); the fourth argument.
export A2_OFFSETS=${4:-}
[ -n "$A2_OFFSETS" ] && [ -f "$A2_OFFSETS" ] || { echo "FU-VISITS-REFUSED: the fourth argument must be the offsets file of this candidate (fu_offsets.sh)"; exit 5; }
for how in whole lines bytes; do
  WORDS=""
  [ "$how" != "whole" ] && WORDS="parts $how"
  ( cd $O && $GDB -batch -x $T/visits2.txt --args $G 0 entry 0 -- p0 $SRC $WORDS > $O/visits-$how.log 2>&1; echo "gdb exit $?" )
  grep -a -E "^VISITS|PARTS |STOP|CONTINUE|Traceback|Error" $O/visits-$how.log | cut -c1-200
done
