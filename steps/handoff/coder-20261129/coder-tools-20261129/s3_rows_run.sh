#!/bin/bash
# coder: run the S3 row list (s3-rows.tsv: the new rows and the replaced rows of the slice) through rows_set.py on a
# built set, under the machine lock.
#   bash s3_rows_run.sh STAGE TAG OUT_DIR LIST
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
S=$1; TAG=$2; A=$3; L=$4
mkdir -p $A
lock() { while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done; echo "lock taken $(date '+%H:%M:%S')"; }
unlock() { rmdir $T/machine.lock.d; }
lock
echo "set: tool $(sha256sum $S/$TAG-tool01/lmxtool-tool.exe | cut -c1-8) frontend $(sha256sum $S/$TAG-feh01/l2trans.exe | cut -c1-8) graph $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
echo "start $(date '+%H:%M:%S')"
python -I $TMP/rows_set.py $L $A/rows $S "$S/$TAG-tool01/lmxtool-tool.exe" "$S/$TAG-feh01/l2trans.exe" $S/$TAG-rt02 $S/$TAG-graph02/graph_trans-prod.exe $S/tests/graph > $A/rows.out 2>&1
RC=$?
unlock
echo "rows_set exit $RC | $(tail -n 1 $A/rows.out | cut -c1-120) | end $(date '+%H:%M:%S')"
echo "verdicts: $(ls $A/rows/*.verdict 2>/dev/null | wc -l); rows with exit 0: $(grep -l '^exit 0' $A/rows/*.verdict 2>/dev/null | wc -l)"
grep -L '^exit 0' $A/rows/*.verdict 2>/dev/null | sed 's#.*/##; s#\.verdict##' | tr '\n' ' '
echo
