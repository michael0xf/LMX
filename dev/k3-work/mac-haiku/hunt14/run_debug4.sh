#!/bin/sh
# run_debug4.sh (mac-haiku, 26 December 2026): the instrumented kernel build/mac-haiku/a705f (instrument_walk3.py) built by the generations with
# the clang of the a705c generations; this time its product keeps its C and text beside it (the last run deleted the C, and the tool then gave
# exit 10 in every renaming). Then the renamings of the minimal program on that tool (input_step_variants.py): the name the note prints says
# whether the walk looks for the input or the step.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/a705c-gen/b/3/lmx build/mac-haiku/a705f build/mac-haiku/a705f-gen4 > build/mac-haiku/a705f-gen4.log 2>&1
echo "generations exit $?"
tail -n 2 build/mac-haiku/a705f-gen4.log
if [ -f build/mac-haiku/a705f-gen4/b/3/lmx ] && [ -f build/mac-haiku/a705f-gen4/b/3/lmx.c ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/input_step_variants.py build/mac-haiku/a705f-gen4/b/3/lmx
else
  echo "no product of the instrumented tool with its C: the renamings are not run"
fi
rm -rf build/mac-haiku/a705f-gen4/a build/mac-haiku/a705f-gen4/b/4
echo "instrumented renamings job done"
