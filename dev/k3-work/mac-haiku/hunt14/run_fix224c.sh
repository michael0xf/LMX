#!/bin/sh
# run_fix224c.sh (mac-haiku, 27 December 2026): the corrected advance patch (the signature of a call through a path, walk.lm2:23264, and the two
# word-parts) over the clean 224 kernel; ONE generation from product 2 (self-consistent: a705p-gen2), then the checks on product 3.
set -u
eval "$(grep '^CCW=' dev/k3-work/mac-haiku/forms224/f5/gen_a705c.sh)"
rm -rf build/mac-haiku/a705p2 && cp -R build/mac-haiku/a705c build/mac-haiku/a705p2
python3 -B dev/k3-work/mac-haiku/hunt14/apply_advance_fix.py build/mac-haiku/a705p2/kernel || { echo "the patch did not apply"; exit 1; }
env CC="$CCW" python3 -B dev/k3-work/mac-haiku/hunt14/one_generation.py build/mac-haiku/a705p-gen2/lmx build/mac-haiku/a705p2 build/mac-haiku/a705p-gen3 > build/mac-haiku/a705p-gen3.log 2>&1
echo "product 3 exit $?"
if [ -f build/mac-haiku/a705p-gen3/lmx ]; then
  python3 -B dev/k3-work/mac-haiku/hunt14/show_output.py build/mac-haiku/a705p-gen3/lmx shortest
  python3 -B dev/k3-work/mac-haiku/hunt14/show_output.py build/mac-haiku/a705p-gen3/lmx FxProfileRange_range
  python3 -B dev/k3-work/mac-haiku/hunt14/fix_check.py build/mac-haiku/a705p-gen3/lmx fix224c
fi
rm -rf build/mac-haiku/a705p-gen3/a build/mac-haiku/a705p-gen3/b
echo "fix224c job done"
