#!/bin/bash
# Where does the native descriptor self-test stop on a set: a copy of dyn/native_descriptor_storage.lm2 with an
# export that calls its functions in the order of nd_storage_check and prints every answer to stderr; the two new
# functions once more alone after the whole sequence. The row passes; the numbers are read from the run logs.
#   bash d7_nddbg.sh STAGE TAG ACC_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3
L=$A/lists; mkdir -p $L/dyn
cp $R/selfbuild/tests/dyn/native_descriptor_storage.lm2 $L/dyn/nd_dbg.lm2
cat $TMP_REPORT >> $L/dyn/nd_dbg.lm2 2>/dev/null
{
    printf 'fn: nd_report () int\n'
    printf '    int: a nd_copy()\n    int: b nd_weak_key()\n    int: c nd_table_growth()\n    int: d nd_failed_copy()\n    int: e nd_selected_merge()\n'
    printf '    int: f nd_qualified_preflight()\n    int: g nd_qualified_alias()\n    int: h nd_changed_leaf()\n'
    printf '    int: z nd_storage_check()\n'
    printf '    c.fprintf(c.stderr, "NDREPORT copy=%%d weak_key=%%d growth=%%d failed_copy=%%d selected_merge=%%d qualified_preflight=%%d qualified_alias=%%d changed_leaf=%%d storage_check=%%d\\n", a, b, c, d, e, f, g, h, z)\n'
    printf '    return: 0\n'
} >> $L/dyn/nd_dbg.lm2
printf 'machine\tdyn/nd_dbg.lm2\t0\tn\tnd_report\n' > $L/nd_dbg.tsv
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
(cd $S && "$S/$TAG-tool01/lmxtool-tool.exe" 0 entry 0 -- suite $L/nd_dbg.tsv $R $S $B $S/$TAG-feh01/l2trans.exe $S/$TAG-rt02/driver.o $A/run $S/$TAG-rt02/driver-observe.o > $A/run.log 2>&1)
rmdir $T/machine.lock.d
echo "[$TAG] exit $? | $(grep -a -E '^SUITE' $A/run.log | cut -c1-70)"
for r in 0 1; do echo "   root$r: $(grep -a -h 'NDREPORT' $A/run/nd_dbg-native/run-root$r.log | cut -c1-260)"; done
grep -a -E '^FAIL ' $A/run.log | grep -v "\[exit\]" | cut -c1-160
