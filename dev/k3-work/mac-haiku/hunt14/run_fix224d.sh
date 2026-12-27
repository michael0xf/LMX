#!/bin/sh
# run_fix224d.sh (mac-haiku, 27 December 2026): the fixed point check of the corrected patch: product 4 is the patched kernel translated by product 3;
# its C is compared with product 3's C byte for byte. Then the same checks on product 4.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/hunt14/one_generation.py build/mac-haiku/a705p-gen3/lmx build/mac-haiku/a705p2 build/mac-haiku/a705p-gen4 > build/mac-haiku/a705p-gen4.log 2>&1
echo "product 4 exit $?"
if cmp -s build/mac-haiku/a705p-gen3/lmx.c build/mac-haiku/a705p-gen4/lmx.c; then echo "FIXED POINT: product 3 and product 4 have the same C"; else echo "NOT A FIXED POINT: the C of products 3 and 4 differ"; fi
if [ -f build/mac-haiku/a705p-gen4/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/show_output.py build/mac-haiku/a705p-gen4/lmx shortest
  python3 -B dev/k3-work/mac-haiku/hunt14/fix_check.py build/mac-haiku/a705p-gen4/lmx fix224d
fi
echo "fix224d job done"
