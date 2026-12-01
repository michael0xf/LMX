#!/bin/bash
# coder: measurement runs (no pin: exit 0, one run, answer not pinned) of probes on one set, in the order given.
# ENTRY (optional): the entry argument of the tool for rows with an entry (`Main`).
#   ENTRY=Main bash probes_run.sh STAGE TAG OUT SRCDIR NAME [NAME ...]
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
S=$1; TAG=$2; O=$3; D=$4; shift 4
for n in "$@"; do
    bash $TMP/row_take.sh $S $TAG $O $n $D 0 1 0 $ENTRY
done
