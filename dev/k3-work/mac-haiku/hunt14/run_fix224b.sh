#!/bin/sh
# run_fix224b.sh (mac-haiku, 27 December 2026): the patched kernel (build/mac-haiku/a705p) translated by the first product of the patch
# (a705p-gen/lmx, which is not self-consistent alone: "the C beside the program was written by another kernel"), built into product 2;
# then the whole answer for the shortest program and one path, and the checks table, on product 2.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/hunt14/one_generation.py build/mac-haiku/a705p-gen/lmx build/mac-haiku/a705p build/mac-haiku/a705p-gen2 > build/mac-haiku/a705p-gen2.log 2>&1
echo "product 2 exit $?"
if [ -f build/mac-haiku/a705p-gen2/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/show_output.py build/mac-haiku/a705p-gen2/lmx shortest
  python3 -B dev/k3-work/mac-haiku/hunt14/show_output.py build/mac-haiku/a705p-gen2/lmx FxProfileRange_range
  python3 -B dev/k3-work/mac-haiku/hunt14/fix_check.py build/mac-haiku/a705p-gen2/lmx fix224b
fi
rm -rf build/mac-haiku/a705p-gen2/a build/mac-haiku/a705p-gen2/b
echo "fix224b job done"
