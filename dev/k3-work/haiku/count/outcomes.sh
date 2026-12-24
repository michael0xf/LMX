#!/bin/bash
# outcomes.sh RUNS_DIR NAMES_FILE — the outcome of every case of the interpreted count, in the order of NAMES_FILE (index from 0).
# RUNS_DIR holds the process outputs of run_cases.py (runs-shared/process-*.out); each case has one RESULT line (or NOT-RUN).
# Columns: index, case, kind (value, refused, flow, not-run, hang), and the detail (state, sign, magnitude; or the exact words).
# Example (haiku, 24 December 2026): bash outcomes.sh /tmp/k3-haiku-count/runs-shared names.txt > outcomes.tsv
RUNS=$1; NAMES=$2
awk 'NR==FNR { order[NR-1]=$0; n=NR; next }
     /^RESULT / { c=$2; kind=$3; detail=$0; sub(/^RESULT [^ ]+ [^ ]+ ?/, "", detail); out[c]=kind "\t" detail; next }
     /^NOT-RUN / { c=$2; detail=$0; sub(/^NOT-RUN [^ ]+ ?/, "", detail); out[c]="not-run\t" detail; next }
     END { for (i=0; i<n; i++) { c=order[i]; if (c in out) print i "\t" c "\t" out[c]; else print i "\t" c "\thang\tno end in 20 s" } }' \
  "$NAMES" <(cat "$RUNS"/*.out 2>/dev/null)
