#!/bin/sh
# lldb_x5b.sh (mac-haiku, 27 December 2026): the refusing join program P1-X5 on the debug build of the plain 225 tool (dbg225/lmx, with its
# lmx.lmx beside it), stopped at the block-form rule of the L1 reader: the backtrace, and the variables of the four frames above the rule
# (the L1 text the reader holds and its position). Folder: build/mac-haiku/lldb-x5/ (kept until read). Run from the repository root:
#   sh dev/k3-work/mac-haiku/array-result225/lldb_x5b.sh
set -u
R=$(pwd)
F=$R/build/mac-haiku/lldb-x5
mkdir -p "$F/examples" "$F/product" || exit 2
cp dev/k3-work/mac-haiku/array-result225/P1-X5_separator_default.lm2 "$F/case.lm2" || exit 2
test -s "$F/recipe.lm2" || { echo "no recipe in $F" >&2; exit 2; }
/usr/bin/lldb -b \
  -o "breakpoint set -n l_L1EmitStmt_rule_block_form_7115642fbe505c19" \
  -o "process launch --working-dir $F -- $F/recipe.lm2 $F $F/case.lm2 $F/product" \
  -o "bt 30" \
  -o "frame select 1" \
  -o "frame variable" \
  -o "frame select 2" \
  -o "frame variable" \
  -o "frame select 3" \
  -o "frame variable" \
  -o "frame select 4" \
  -o "frame variable" \
  -o "quit" \
  build/mac-haiku/dbg225/lmx
echo "lldb exit $?"
