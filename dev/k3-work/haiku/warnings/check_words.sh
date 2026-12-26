#!/bin/sh
# check_words.sh OUTDIR: the words of the two warnings in the tool's output of their cases (OUTDIR is the acceptance's output folder).
# W1 is printed by the Array-length door (kernel/walk.lm2, state_array_lengths_to_int\warned); W2 by the admission (admission/apply.py).
# Prints one line per check: ok, or missing. Exit 0 when every check that has a case folder passes.
set -u
O=$1
rc=0
f1="$O/array_dynamic_fits/tool.out"
if [ -f "$f1" ]; then
  if grep -q "warning: an Array whose length is known only when the program runs goes into a place of" "$f1" && grep -q ": target in " "$f1"; then echo "W1 ok"; else echo "W1 missing (the words or the place target)"; rc=1; fi
fi
f2="$O/adm_var_warn/tool.out"
if [ -f "$f2" ]; then
  if grep -q "warning: a number that is no literal comes to a pointer place and is taken as an address" "$f2" && grep -q ": p in run" "$f2"; then echo "W2 ok"; else echo "W2 missing (the words or the place p)"; rc=1; fi
fi
exit $rc
