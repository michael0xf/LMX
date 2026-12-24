#!/bin/bash
# forms_run.sh (haiku, 24 December 2026): the three writings of cast (round, without parentheses, block with each field on its line), each through
# the tool of today's main (product 2 of befda36a8) and TinyCC, with the program's value as the check (the method returns the cast of 7.0).
# The two writings of for (short and block) are the sum programs of astra_run.sh (value 15 each).
set -u
CK=/tmp/k3-haiku-tree-befda36a8
TOOL=/tmp/k3-haiku-gen-befda36a8/b/3/lmx
A=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/astra-24dec
W=/tmp/k3-haiku-astra-24dec/forms
mkdir -p "$W" || exit 2
for f in cast_paren cast_noparen cast_block; do
  echo "== $f"
  bash "$A/run_case.sh" "$CK" "$TOOL" "$W/$f" plain "$A/forms/$f.lm2"
done
echo "FORMS-END $(date +%H:%M:%S)"
