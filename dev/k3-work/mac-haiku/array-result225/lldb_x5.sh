#!/bin/sh
# lldb_x5.sh (mac-haiku, 27 December 2026): run the debug build of the plain 225 tool (build/mac-haiku/dbg225/lmx, from dbg_build.sh) on the
# refusing join program P1-X5 (the library's join with `separator :[]char ""` and the callee's `@[]char`, the probe reaches the caller's join),
# with a breakpoint on the block-form rule; print the backtrace of the first refusal. Folder: build/mac-haiku/lldb-x5/ (kept until read).
# Run from the repository root:  sh dev/k3-work/mac-haiku/array-result225/lldb_x5.sh
set -u
R=$(pwd)
F=$R/build/mac-haiku/lldb-x5
mkdir -p "$F/examples" "$F/product" || exit 2
cp dev/k3-work/mac-haiku/array-result225/P1-X5_separator_default.lm2 "$F/case.lm2" || exit 2
python3 -B -c "import sys; sys.path.insert(0, 'docs/spec/patterns/LMX_Fn_Receivers/tools'); import kernel_status as ks; open('$F/recipe.lm2', 'w', encoding='utf-8').write(ks.RECIPE)" || exit 2
/usr/bin/lldb -b \
  -o "breakpoint set -n l_L1EmitStmt_rule_block_form_7115642fbe505c19" \
  -o "process launch --working-dir $F -- $F/recipe.lm2 $F $F/case.lm2 $F/product" \
  -o "bt 30" \
  -o "quit" \
  build/mac-haiku/dbg225/lmx
echo "lldb exit $?"
