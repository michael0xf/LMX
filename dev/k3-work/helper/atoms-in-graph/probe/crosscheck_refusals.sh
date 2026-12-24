#!/bin/sh
# Cross-check of the refusals of the Reader in the run of atoms_in_graph (development evidence, not part of the case):
# the parser set: every case that the reference expects as REFUSED (its code) is a case the run refuses with that code, and no other;
# the pair sources: the list of tests/pair-refused.lm2 (the author's list of the refusals of the pair sources) against the run.
REF=/tmp/k3-helper-atoms/tree/lmx-dev/kernel-3/tests/parser-set-reference.txt
PAIRLIST=/tmp/k3-helper-atoms/tree/lmx-dev/kernel-3/tests/pair-refused.lm2
RUN=/tmp/k3-coder-helper-atoms/run1/atoms_in_graph/run.out
OUT=/tmp/k3-coder-helper-atoms/crosscheck
mkdir -p "$OUT"
# the reference: record number and code of every case whose expected text is a refusal
awk '/^== /{rec=$2} /lmxREFUSED /{s=$0; sub(/.*lmxREFUSED /, "", s); split(s, a, " "); print rec, a[1]}' "$REF" | sort > "$OUT/reference_refused.txt"
# the run: record number and code of every parser case the Reader refuses
awk '/^parser case/ && /refused by the Reader, code/ {for (i = 1; i <= NF; i++) if ($i == "code") c = $(i + 1); sub(/:$/, "", c); print $3, c}' "$RUN" | sort > "$OUT/run_refused.txt"
echo "parser set: refusals in the reference: $(wc -l < "$OUT/reference_refused.txt"); refusals in the run: $(wc -l < "$OUT/run_refused.txt")"
echo "parser set: differences between the reference and the run (record and code), empty means none:"
diff "$OUT/reference_refused.txt" "$OUT/run_refused.txt" && echo "  none"
# the pair sources: the list (number, code) against the run
awk '/^ *\("[0-9]+" "[0-9]+"/ {gsub(/[()"]/, ""); print $1, $2}' "$PAIRLIST" | sort > "$OUT/pair_list.txt"
awk '/^pair source/ && /refused by the Reader, code/ {for (i = 1; i <= NF; i++) if ($i == "code") c = $(i + 1); sub(/:$/, "", c); print $3, c}' "$RUN" | sort > "$OUT/pair_run.txt"
echo "pair sources: rows of the list: $(wc -l < "$OUT/pair_list.txt"); refusals in the run: $(wc -l < "$OUT/pair_run.txt")"
echo "pair sources: differences between the list and the run (number and code), empty means none:"
diff "$OUT/pair_list.txt" "$OUT/pair_run.txt" && echo "  none"
